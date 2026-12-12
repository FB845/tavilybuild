# Agent guide

Team repo for **Slow Zone** (Claude x Tavily Build Day): a student e-bike safety signal for Orange County school districts. **Read [`docs/BRIEF.md`](docs/BRIEF.md) first**, then [`docs/DATA.md`](docs/DATA.md) before reading or writing anything in `data/`.

## Project rules

- **Privacy is a feature, not a TODO.** Never store or display names, faces, photos, license plates or home addresses of anyone, students especially, even when a news article prints them. Map places, not people. Sticker numbers appear only in district-only views.
- **Label made-up data.** Every generated or demo record carries `"simulated": true`, and the UI shows it.
- **Cite web facts.** Every record that came from the web keeps `sources` with a URL.
- **Stick to the shared formats** in `docs/DATA.md`. If you need a new field, add it there in the same commit.
- **Keep it small and hackable.** One script = one clear job. This is a one-day build.

## Building

- **Python + uv.** Run `uv sync` once, then `uv run <command>` from the repo root. Secrets live in `.env` (see `.env.example`): never commit or print them.
- **Claude + Tavily core:** `core/agent.py`.
  - `ask(question)`: tool loop with `tavily_search` and `tavily_extract`.
  - `structured(prompt, schema)`: Claude fills a JSON schema and returns a dict.
  - `load_env()`: loads `.env` and checks the keys.
- **Run modules from the repo root:** `uv run python -m core.agent "..."`, `uv run python -m pipelines.policy_tracker`.
- **Pipelines and the demo app:** specs in `pipelines/README.md` and `web/README.md`.
- **Model:** default to Claude, `claude-sonnet-5-5` (or `claude-opus-5-5`).
- **Tavily SDK:** read `.agents/skills/tavily-sdk/SKILL.md` (and its `references/`) before writing code that calls `tavily-python`. For long pages, pass `query` + `chunks_per_source` to `extract`.
- **Network note:** data.ca.gov (state crash data) may be unreachable from cloud sandboxes. Run `pipelines/crashes.py` on a laptop.

## Web access for your coding agent

Use Tavily whenever a task needs live information:

- **Recent or changing information** (news, policies, anything past your training data): search.
- **Documentation and code examples:** search, then read the page.
- **A specific URL:** extract it instead of guessing its contents.

How to reach Tavily, in order of preference:

1. Tavily MCP tools (`tavily_search`, `tavily_extract`, `tavily_map`, `tavily_crawl`, `tavily_research`) if your tool list has them. The server is configured in `.mcp.json`.
2. The `tvly` CLI, as described in the skills under `.agents/skills/` (install with `npx @tavily/cli init`).

The skills: `tavily-search` (start here), `tavily-list` (deduplicated tables, used by the policy tracker), `tavily-monitor` (recurring checks), `tavily-entity`, `tavily-research`, `tavily-sdk`.
