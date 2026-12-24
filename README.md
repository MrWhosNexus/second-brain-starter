# Second brain starter

A nearly empty second brain for AI coding agents, plus the working rules that turn "prompt and watch" into "plan, approve, let it run".

It is a folder of markdown files, a small read-only web server that lets your agents search it, and a setup for Claude Code. It works with any model Claude Code can run on, GLM included.

**Setting it up? Open [HANDOFF.md](HANDOFF.md).**

## The idea

Two things make agents need babysitting: they forget everything between sessions, and they start building before anyone agreed what "done" means.

1. **Memory.** The agent reads each source once and keeps what it learned as linked pages. The next session reads those pages instead of asking you again. This is Andrej Karpathy's [LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
2. **Planning.** Every task starts with it. Before building, the agent reads the brain, interviews you, and writes a spec and a plan with a proof for every task. You approve once. Then it builds and checks on its own.

```
 you ──ask──▶ agent ──reads──▶ brain (wiki, rules)
                │
                ├─ interview ─▶ spec ─▶ plan ─▶ YOU APPROVE
                │
                └─ build task ─▶ proof ─▶ next task ─▶ ... ─▶ saves what it learned to the brain
```

The planning rules are the author's own way of working, built on top of that pattern. They are not Karpathy's text.

## What is in here

| Path | What it is |
|---|---|
| `CLAUDE.md`, `AGENTS.md` | The map of the brain: layout, page format, how to ingest, query and check |
| `raw/` | Your sources. Agents read them and never change them |
| `wiki/` | The pages your agents write. Only two starter pages about GLM, with index and log ready |
| `rules/` | The standing rules. Start with [planning.md](rules/planning.md) |
| `templates/` | Empty spec and plan |
| `server/brain_server.py` | The web server (MCP). Needs only Python |
| `harness/` | Rules file, agents, skills and hooks for Claude Code |
| `install.py` | Puts `harness/` into `~/.claude` without overwriting your setup |
| `tests/` | `python3 -m unittest discover -s tests` |

## Daily use

| You want to | Say |
|---|---|
| Build something | `/plan-first add login to my app` |
| Make a 3D picture or video | `/plan-first` with the first prompt in [glm-3d-workflow](wiki/concepts/glm-3d-workflow.md) |
| Continue a plan | "Read docs/plans/<file>.md and continue from the first unticked task" |
| Add knowledge | Put a file in `raw/`, then "Ingest the new source in raw/" |
| Ask the brain | "What does my second brain say about ...?" |
| Save a decision | `/wiki-auto-save` |
| Check the brain's health | "Run wiki-self-heal, audit only" (once you have five or more pages) |

[Obsidian](https://obsidian.md) can open the folder if you want to browse it with links and a graph.

## The server

It listens on your own computer only: `http://127.0.0.1:8765/mcp`. It can read and never write. **It has no login**, so do not put it on a public address. To reach it from a second computer, use [Tailscale](https://tailscale.com); see HANDOFF.md.

| Tool | Does |
|---|---|
| `get_index` | the catalog of all pages |
| `search_brain` | text search, `scope: all` includes `raw/` and `rules/` |
| `read_page` | one page by name or path |
| `list_pages` | all page paths |
| `recent_log` | the latest log entries |

## Third-party parts

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
