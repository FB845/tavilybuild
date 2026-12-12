"""Claude + Tavily core for the team.

Adapted from tavily-hackathon-starter `quickstart/claude.py` (MIT, see licenses/).
Changes from the starter:
- The last turn keeps the tools defined and sets tool_choice "none". The starter dropped
  the tools there, which the API rejects once the history holds tool calls.
- `tavily_extract` takes an optional `query` and then returns only the relevant chunks,
  so long pages (council minutes, city code) don't flood the context.
- A failing tool call goes back to Claude as an error result instead of ending the run.
- Warns when an answer was cut off by max_tokens.
- Runs parallel tool calls at the same time.
Adds `structured()`: Claude fills a JSON schema and you get a dict back (for pipelines).

Run from the repo root:
    uv run python -m core.agent "Which OC school districts require an e-bike permit?"
    uv run python -m core.agent --compare "What did Newport-Mesa decide about e-bikes?"
    uv run python -m core.agent --no-web "..."
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any

import anthropic
import tavily.errors
from anthropic import Anthropic
from dotenv import find_dotenv, load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.markup import escape
from rich.panel import Panel
from tavily import TavilyClient

DEFAULT_MODEL = "claude-sonnet-5-5"  # or "claude-opus-5-5"
MAX_TOKENS = 8192
MAX_PAGE_CHARS = 15_000  # cap on each extracted page when no query is given

TOOLS = [
    {
        "name": "tavily_search",
        "description": (
            "Search the live web for current facts, news, docs, or URLs. "
            "Supports recency and domain filters."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Focused search-engine query (keep it short).",
                },
                "time_range": {
                    "type": "string",
                    "enum": ["day", "week", "month", "year"],
                    "description": "Optional recency filter for recent events or news.",
                },
                "include_domains": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of domains to restrict the search to.",
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "tavily_extract",
        "description": (
            "Read the content of one or more specific URLs. Pass `query` to get only the "
            "passages relevant to it (best for long pages such as minutes, policies or PDFs); "
            "leave it out to read the whole page."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "urls": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "URLs to read (max 20).",
                },
                "query": {
                    "type": "string",
                    "description": "Optional: what you are looking for on these pages.",
                },
            },
            "required": ["urls"],
        },
    },
]

log = Console(stderr=True)  # progress and tool calls (keeps stdout clean for pipelines)
out = Console()


def check_env(require_tavily: bool = True) -> None:
    needed = ["ANTHROPIC_API_KEY"] + (["TAVILY_API_KEY"] if require_tavily else [])
    missing = [key for key in needed if not os.getenv(key)]
    if missing:
        log.print(
            Panel(
                f"Missing env var(s): [bold red]{', '.join(missing)}[/]\n\n"
                "Copy [cyan].env.example[/] to [cyan].env[/] and add your keys:\n"
                "• ANTHROPIC_API_KEY → https://console.anthropic.com/\n"
                "• TAVILY_API_KEY → https://app.tavily.com/",
                title="Setup required",
                border_style="red",
            )
        )
        sys.exit(1)


def load_env(require_tavily: bool = True) -> None:
    """Load .env from the repo root and stop with a clear message if keys are missing."""
    load_dotenv(find_dotenv())
    check_env(require_tavily=require_tavily)


def _truncate(value, max_chars: int = 60):
    if isinstance(value, str):
        text = " ".join(value.split())
        return text if len(text) <= max_chars else text[: max_chars - 1] + "…"
    if isinstance(value, dict):
        return {k: _truncate(v, max_chars) for k, v in value.items() if v not in (None, [], "")}
    if isinstance(value, list):
        return [_truncate(v, max_chars) for v in value]
    return value


def _cap_pages(result: dict) -> dict:
    """Trim very long extracted pages so one page can't eat the context window."""
    for item in result.get("results", []) or []:
        raw = item.get("raw_content")
        if isinstance(raw, str) and len(raw) > MAX_PAGE_CHARS:
            item["raw_content"] = (
                raw[:MAX_PAGE_CHARS]
                + f"\n\n[…cut at {MAX_PAGE_CHARS} characters; call tavily_extract with a query to find a specific part]"
            )
    return result


def run_tool(tv: TavilyClient, name: str, args: dict) -> dict:
    """Run one Tavily tool. Raises on API errors; run_tools() turns those into error results."""
    if name == "tavily_search":
        kwargs: dict[str, Any] = {
            "query": args["query"],
            "search_depth": "advanced",
            "max_results": 5,
        }
        if args.get("time_range"):
            kwargs["time_range"] = args["time_range"]
        if args.get("include_domains"):
            kwargs["include_domains"] = args["include_domains"]
        return tv.search(**kwargs)
    if name == "tavily_extract":
        urls = args["urls"]
        urls = [urls] if isinstance(urls, str) else urls
        if args.get("query"):
            return tv.extract(urls=urls, query=args["query"], chunks_per_source=3)
        return _cap_pages(tv.extract(urls=urls))
    raise ValueError(f"Unknown tool: {name}")


def _print_tool_result(name: str, result) -> None:
    data = result.get("results", result) if isinstance(result, dict) else result
    line = json.dumps(_truncate(data), ensure_ascii=False)
    log.print(f"[dim]← {name} {escape(line)}[/dim]", no_wrap=True, overflow="ellipsis")


def run_tools(tv: TavilyClient, tool_uses: list, *, verbose: bool = True) -> list[dict]:
    """Run all tool calls from one turn at the same time; return tool_result blocks in order."""

    def one(block) -> dict:
        if verbose:
            args_str = json.dumps(block.input, ensure_ascii=False)
            log.print(f"[cyan]→ {block.name}[/cyan] [dim]{escape(args_str)}[/dim]")
        try:
            result = run_tool(tv, block.name, block.input)
            if verbose:
                _print_tool_result(block.name, result)
            return {"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(result)}
        except (tavily.errors.InvalidAPIKeyError, tavily.errors.MissingAPIKeyError, tavily.errors.UsageLimitExceededError):
            raise  # key/credit problems: stop and tell the person
        except Exception as exc:  # anything else: let Claude see it and try another way
            if verbose:
                log.print(f"[red]← {block.name} failed: {escape(str(exc))}[/red]")
            return {
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": f"Tool error: {exc}",
                "is_error": True,
            }

    with ThreadPoolExecutor(max_workers=min(8, len(tool_uses))) as pool:
        return list(pool.map(one, tool_uses))


def default_system() -> str:
    return (
        f"Today is {time.strftime('%Y-%m-%d')}. You are a helpful assistant. "
        "Answer the question directly. Cite a source URL for every fact you look up."
    )


def ask(
    question: str,
    *,
    with_web: bool = True,
    model: str = DEFAULT_MODEL,
    system: str | None = None,
    max_turns: int = 8,
    verbose: bool = True,
) -> str:
    """Tool-calling loop with Claude, with or without Tavily. Returns the final answer text."""
    client = Anthropic()
    tv = TavilyClient() if with_web else None
    messages: list = [{"role": "user", "content": question}]

    started = time.time()
    tool_calls = 0
    answer = ""

    for turn in range(max_turns):
        kwargs: dict[str, Any] = {}
        if with_web:
            kwargs["tools"] = TOOLS
            if turn == max_turns - 1:
                kwargs["tool_choice"] = {"type": "none"}  # last turn: answer with what you have
        response = client.messages.create(
            model=model,
            max_tokens=MAX_TOKENS,
            system=system or default_system(),
            messages=messages,
            **kwargs,
        )
        messages.append({"role": "assistant", "content": response.content})

        tool_uses = [block for block in response.content if block.type == "tool_use"]
        if not tool_uses:
            answer = "\n".join(b.text for b in response.content if b.type == "text").strip()
            if response.stop_reason == "max_tokens":
                log.print("[yellow]Warning: the answer hit max_tokens and is cut off.[/yellow]")
            break

        assert tv is not None
        tool_calls += len(tool_uses)
        messages.append({"role": "user", "content": run_tools(tv, tool_uses, verbose=verbose)})

    if verbose:
        title = "With Tavily" if with_web else "Without Tavily"
        out.print(
            Panel(
                Markdown(answer or "_No answer returned._"),
                title=f"{title} · {model}",
                subtitle=f"{tool_calls} tool calls · {time.time() - started:.1f}s",
                border_style="green" if with_web else "yellow",
            )
        )
    return answer


def structured(
    prompt: str,
    schema: dict,
    *,
    name: str = "record",
    description: str = "Return the result in this exact structure.",
    model: str = DEFAULT_MODEL,
    system: str | None = None,
    max_tokens: int = MAX_TOKENS,
) -> dict:
    """Have Claude fill a JSON Schema (type "object") and return it as a dict.

    No web access here: gather the material first (Tavily search/extract) and put it
    in the prompt. Forcing a single tool is the reliable way to get valid JSON back.
    """
    client = Anthropic()
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system or default_system(),
        messages=[{"role": "user", "content": prompt}],
        tools=[{"name": name, "description": description, "input_schema": schema}],
        tool_choice={"type": "tool", "name": name},
    )
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Claude hit max_tokens before finishing the structured result.")
    for block in response.content:
        if block.type == "tool_use" and block.name == name:
            return dict(block.input)
    raise RuntimeError("Claude did not return the structured result.")


def explain(exc: Exception) -> str | None:
    """Turn the common key and credit errors into one plain line. None means: not one we know."""
    if isinstance(exc, anthropic.AuthenticationError):
        return "Claude rejected ANTHROPIC_API_KEY. Copy it again from https://console.anthropic.com/ into .env."
    if isinstance(exc, anthropic.NotFoundError):
        return "Claude does not know that model ID. Try --model claude-sonnet-5-5."
    if isinstance(exc, anthropic.APIStatusError) and "credit balance" in str(exc).lower():
        return "This Claude API account has no credits yet. Use a teammate's key for now and tell your host."
    if isinstance(exc, (tavily.errors.InvalidAPIKeyError, tavily.errors.MissingAPIKeyError)):
        return "Tavily rejected TAVILY_API_KEY. Copy it again from https://app.tavily.com/ into .env."
    if isinstance(exc, tavily.errors.UsageLimitExceededError):
        return "This Tavily key is out of credits. Check your plan at https://app.tavily.com/."
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Claude + Tavily agent (team core).")
    parser.add_argument("question", nargs="?", default="Which Orange County school districts require an e-bike permit to ride to school?")
    parser.add_argument("--no-web", action="store_true", help="Disable Tavily web tools.")
    parser.add_argument("--compare", action="store_true", help="Run without Tavily, then with it.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Anthropic model ID.")
    parser.add_argument("--max-turns", type=int, default=8)
    args = parser.parse_args()

    load_dotenv(find_dotenv())
    check_env(require_tavily=args.compare or not args.no_web)

    log.print(f"[bold]Question:[/] {args.question}\n")
    try:
        if args.compare:
            ask(args.question, with_web=False, model=args.model)
            log.print()
        if args.compare or not args.no_web:
            ask(args.question, with_web=True, model=args.model, max_turns=args.max_turns)
        else:
            ask(args.question, with_web=False, model=args.model)
    except Exception as exc:
        message = explain(exc)
        if message is None:
            raise
        log.print(Panel(message, title="Something to fix", border_style="red"))
        sys.exit(1)


if __name__ == "__main__":
    main()
