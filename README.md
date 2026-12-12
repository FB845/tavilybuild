# tavilybuild

**Claude x Tavily Build Day** · working title TBD

A privacy-safe picture of where and when student e-bike trouble happens on the way to school in Orange County, so school districts can act before it turns into injuries. Built from crossing guard tallies, staff reports, public records found with Tavily, and state crash data. Then ways to change behavior that don't involve shaming kids. Full plan: [`docs/BRIEF.md`](docs/BRIEF.md).

## Setup (5 minutes)

You need [uv](https://docs.astral.sh/uv/), an Anthropic API key and a Tavily API key. One working key per team is enough to start.

```bash
git clone https://github.com/FB845/tavilybuild
cd tavilybuild
uv sync
cp .env.example .env    # paste ANTHROPIC_API_KEY and TAVILY_API_KEY
uv run python -m core.agent "Which Orange County school districts require an e-bike permit?"
```

You should see Tavily tool calls stream past, then a cited answer.

**Using Claude Code?** Open the repo and it reads `CLAUDE.md` → `AGENTS.md` (the project rules) automatically. For Tavily inside Claude Code: `/plugin install tavily --marketplace tavily-ai/skills`.

## Repo map

| Path | What it is |
|---|---|
| [`docs/BRIEF.md`](docs/BRIEF.md) | The problem, data layers, privacy rules, the Build Day plan, sources |
| [`docs/DATA.md`](docs/DATA.md) | Shared JSON formats for every layer. **Read before touching `data/`.** |
| [`docs/research/`](docs/research/README.md) | Research with sources: datasets, what works, guards and privacy, competitors and funding. **Start with its README.** |
| `data/policies.json`, `data/incidents.json` | Seeded: e-bike policies of all 28 OC districts; 43 public-record incidents |
| [`core/agent.py`](core/agent.py) | Claude + Tavily helpers: `ask()`, `structured()`, `load_env()` |
| [`pipelines/`](pipelines/) | Scripts that build each data layer (specs in its README) |
| [`web/`](web/) | The demo app (spec in its README) |
| `data/` | Output JSON per layer; `data/raw/` is git-ignored |
| `.agents/skills/`, `.mcp.json` | Tavily skills and MCP config for coding agents |

## Who's doing what

| Piece | Owner |
|---|---|
| District policy tracker (`pipelines/policy_tracker.py`) | |
| Public-record incidents (`pipelines/incidents.py`) | |
| State crash data: script ready, run it on a laptop (`pipelines/crashes.py`) | |
| Guard voice tally (`pipelines/guard_tally.py`) | |
| Principal's weekly brief (`pipelines/brief.py`) | |
| Demo app (`web/index.html`) | |
| Pitch and story | |

## Ground rules

- No names, faces, photos, plates or home addresses: map places, not people.
- Anything made up for the demo is labeled `"simulated": true`, in the data and on screen.
- Every web fact keeps its source URL.
- Never commit `.env`.

## Credits

Tavily skills, MCP config and the agent loop in `core/agent.py` are adapted from [tavily-hackathon-starter](https://github.com/lakshyaag-tavily/tavily-hackathon-starter) (MIT; see [`licenses/`](licenses/)).
