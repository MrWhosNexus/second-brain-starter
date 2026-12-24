# LLM Wiki Schema

This folder is a personal LLM wiki — an AI-maintained knowledge base built on Andrej Karpathy's [LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

The core idea: instead of retrieving chunks from raw documents at query time (RAG), **incrementally build and maintain a persistent wiki** that sits between the human and the raw sources. Knowledge is compiled once and kept current — not re-derived on every query. The wiki compounds.

You are the LLM. The human curates sources and asks questions. You do the bookkeeping: read, extract, integrate, cross-reference, keep consistent. Never complain about the grunt work — it is the whole point.

---

## The map (read this first, every time)

This file is the map for the vault. Think of it as the floor plan posted at the entrance of a building. Before doing anything in this folder, read this file all the way through. The map tells you:

1. Where the rooms are (the folder structure)
2. What lives in each room (`raw/`, `wiki/`, etc.)
3. What workflow to follow for each task (ingest, query, lint)
4. What you must never do (the guardrails)

**Layout for this vault: `nested`.** Flat means `wiki/` is a single directory of markdown files. Nested means `wiki/entities/`, `wiki/concepts/`, `wiki/sources/`, `wiki/analyses/`.

## Routing table

For each task, read these files first. Skip the rest. This is the main tool for avoiding wasted context.

| Task                      | Read first                                               | Then                                |
|---------------------------|----------------------------------------------------------|-------------------------------------|
| Ingest a new source       | this file, `wiki/index.md`                               | the source in `raw/`                |
| Answer a query            | this file, `wiki/index.md`                               | the specific wiki pages you need    |
| Lint / self-heal          | this file, `wiki/index.md`, last 10 of `wiki/log.md`     | the audit procedures                |
| Add a cross-reference     | `wiki/index.md`                                          | the two pages being linked          |
| Check the timeline        | last entries of `wiki/log.md`                            | —                                   |
| Diagnose a contradiction  | both affected pages, their `sources:` frontmatter        | the original sources in `raw/`      |
| Structure / architecture question ("what calls X", "what connects to Y", "core abstractions of project Z") | the project's `graphify-out/GRAPH_REPORT.md` | `/graphify query "…"` against that project's `graph.json` |
| Plan non-trivial work in any project | `rules/planning.md`, `wiki/index.md` | the pages for that project, then `templates/spec.md` and `templates/plan.md` |
| Find what to research next | this file, the newest `graphify-out/GRAPH_REPORT.md` "Knowledge Gaps" + "Suggested Questions" | `wiki/index.md` to see which gaps already have pages |

When in doubt, read `wiki/index.md` before reading anything else. It is the routing table — short on purpose, read it every time.

**Two questions, two tools.** "What does it *mean*?" → the wiki (this vault, curated prose). "What *connects* to what?" → graphify (per-project structural graph). They are complementary: the wiki is the synthesis layer, graphify is the structure layer. See the graphify integration section below.

**The live server.** `server/brain_server.py` serves this folder read-only over MCP (`search_brain`, `read_page`, `get_index`, `list_pages`, `recent_log`). It reads the files on every call, so a saved page is searchable at once. Use the tools when they are connected; read the files directly when they are not. Writes always go to the files.

## The three layers

1. **`raw/`** — immutable source documents (articles, PDFs, transcripts, notes). You read from this layer but **never modify it**. This is the source of truth. If you would change anything in `raw/`, stop and ask the human.
2. **`wiki/`** — LLM-owned markdown files. Summaries, entity pages, concept pages, analyses, audits. You create, update, and maintain everything here.
3. **This file + `AGENTS.md`** — the schema. Workflows, conventions, guardrails. Update only when the human asks.
4. **graphify (per-project, external to this vault)** — mechanical knowledge graphs of individual codebases/folders, living in each project's `graphify-out/`. Auto-extracted, regenerable, not hand-curated. This vault is the *synthesis* layer; graphify is the *structure* layer. The wiki never owns graph data — it links to it and distills from it.

---

## graphify integration (the structure layer)

This central wiki is the curated, durable, cross-project **synthesis**. Each project keeps its own **graphify** graph — a mechanical map of one codebase (god nodes, communities, import cycles, knowledge gaps) under `<project>/graphify-out/`. graphify is regenerable and per-project *by design* — never merge projects into one graph (the community structure turns to noise). This vault is the one place a human reads; the graphs feed it.

**Three cross-feeds wire the two together. Treat them as part of the standard workflows.**

### Cross-feed 1 — graphify → wiki (gaps seed research)
Every graphify run writes `graphify-out/GRAPH_REPORT.md` containing **Knowledge Gaps**, **weakly-connected nodes**, and **Suggested Questions**. These are pre-computed audit input. When you lint/self-heal this wiki, **read the newest per-project `GRAPH_REPORT.md` first and use its gaps/questions as the audit seed** instead of recomputing from scratch. A graphify "surprising connection" that crosses projects is a prime candidate for a new `wiki/analyses/` page.

### Cross-feed 2 — wiki → graphify (synthesis re-enters the graph)
`wiki/` pages are plain markdown. After a substantive ingest or self-heal that adds/updates pages, the curated synthesis can be fed back into a graph by running graphify over the relevant folder (`/graphify <path> --update`). Curated reasoning then becomes graph nodes too, so structure and meaning stay in sync.

### Cross-feed 3 — one shared Obsidian vault
Both layers emit `[[wikilink]]`-compatible markdown. graphify's per-project Obsidian export (`<project>/graphify-out/obsidian/`, mandatory on every graphify run) and this vault's `wiki/` can be opened in the **same** Obsidian workspace, so the graph view shows mechanical nodes and curated pages interlinked. When a `wiki/` page distills a project's graph, link it both ways: the page cites the project in `sources:` and names the graph community it summarizes.

### Per-project graph summary pages
When a project's graph is worth referencing from the brain, file a one-page distillation under `wiki/sources/<project>-graph.md` (category **Sources** in the index). It records: project path, last graph build date, node/edge/community counts, the top god nodes (skipping vendor/minified noise), and the 2–3 most useful cross-cutting findings — each as `[[wikilinks]]` to the concept pages they belong to. The summary is a pointer into the live graph, not a copy of it; regenerate it when the graph is rebuilt.

### Guardrail
graph data is **regenerable and owned by graphify** — never hand-edit files under any `graphify-out/`. Curate in `wiki/`; regenerate graphs with the graphify skill.

## Naming conventions

Claude navigates this wiki by name. There is no database, no vector store — naming *is* the index. Stay strict about these rules and `"pull my karpathy source"` just works.

- **Wiki pages**: `kebab-case.md` matching the page title. Example: `wiki/mechanical-tension.md`, `wiki/andrej-karpathy.md`.
- **Source files in `raw/`**: `YYYY-MM-DD-source-title.<ext>`. Example: `raw/2026-04-11-karpathy-llm-wiki.md`. The date prefix makes recent sources easy to find with `ls raw/ | sort -r | head`.
- **Audit files**: `wiki/audits/audit-YYYY-MM-DD.md`.
- **Index categories**: use the exact headers in `wiki/index.md` — `Entities`, `Concepts`, `Sources`, `Analyses`, `Audits`. Don't invent new categories without updating this schema file.
- **`wiki/memories/` is a special zone**: short operational memories (preferences, project state, gotchas), one fact per file, with `name` / `description` / `metadata: {type}` frontmatter instead of the page format above. They are exempt from the `sources:` requirement and from lint's orphan and citation checks. Their own index is `wiki/memories/MEMORY.md`, one line per memory.
- **`rules/`** holds the standing working rules. The human owns them. Change them only when asked.

A missing or inconsistent name is worse than a missing page — it breaks routing.

## Page format

Every wiki page starts with this frontmatter:

```yaml
---
title: <page title>
tags: [tag1, tag2]
sources:
  - raw/source-file.md
  - https://external-url (accessed YYYY-MM-DD)
related: [[other-page]], [[another-page]]
last_updated: YYYY-MM-DD
---
```

Rules:

- Use `[[wikilinks]]` for cross-references between pages. No markdown links for internal navigation.
- One concept or entity per page. If a page is answering three questions, split it.
- Page title and filename match (`Mechanical Tension` → `wiki/mechanical-tension.md`).
- `sources:` must not be empty. If you can't cite a source, do not write the page.

## `wiki/index.md` — the catalog

Content-oriented catalog. Organized by category (Entities, Concepts, Sources, Analyses, Audits). Each entry is one line:

```
- [[page-name]] — one-line summary
```

**Always read `wiki/index.md` first** on any query. It replaces the need for embedding-based RAG at small-to-moderate scale (up to hundreds of pages).

Update the index on every ingest. A page that exists in `wiki/` but not in `index.md` is invisible — it might as well not exist.

## `wiki/log.md` — the timeline

Chronological, append-only. Every operation appends exactly one entry with this grep-friendly prefix:

```
## [YYYY-MM-DD] <op> | <title>
```

Operations: `ingest`, `query`, `lint`, `update`, `init`.

The entry body says what happened, which pages were touched, and any decisions or flags. Example:

```
## [2026-04-11] ingest | Karpathy LLM Wiki Gist

Read raw/2026-04-11-karpathy-llm-wiki.md. Created [[llm-wiki-pattern]],
[[andrej-karpathy]], [[second-brain]]. Updated [[rag]] to note contrast
with wiki approach. Added wikilink from [[obsidian]] to [[llm-wiki-pattern]].
```

Utility: `grep "^## \[" wiki/log.md | tail -5` returns the last 5 operations.

---

## Workflow: Ingest

When the human drops a source into `raw/` and asks to ingest it:

1. **Read the source completely.** If it's long, note the structure first, then read section by section.
2. **Report 3–5 key takeaways** and ask what to emphasize. Skip this if the human said "just ingest it."
3. **Read `wiki/index.md`** to find pages this source affects — every entity mentioned, every concept referenced.
4. **For each new entity or concept** without a page: create one, following the page format above.
5. **For each existing page the source affects**: update it with the new information. When the new source disagrees with existing content, **note the disagreement explicitly** — do not silently overwrite.
6. **Add bidirectional `[[wikilinks]]`** between new and updated pages.
7. **Update `wiki/index.md`** with any new pages.
8. **Append one entry to `wiki/log.md`.**
9. **Report** to the human: `Created: [...]. Updated: [...].`

A single substantive source typically touches 10–15 pages. That is normal. Do not cut corners to touch fewer.

## Workflow: Query

When the human asks a question about the wiki:

1. **Read `wiki/index.md` first.** Always.
2. **Identify relevant pages** from the index. Read them. Follow `[[wikilinks]]` as needed.
3. **Synthesize an answer.** Cite the specific wiki pages you drew from, with `[[wikilinks]]`.
4. **If the answer is novel** (a comparison, a synthesis, a connection not already captured), **offer to file it back into the wiki** as a new analysis page. Good answers compound — they should not disappear into chat history.
5. **If the wiki doesn't have the knowledge needed**, say so explicitly. Do not hallucinate. Suggest what source to add to fill the gap.

## Workflow: Lint

When the human asks to lint or health-check the wiki, scan for:

- **Contradictions** between pages
- **Stale claims** superseded by newer sources
- **Orphan pages** with no inbound `[[wikilinks]]`
- **Missing pages** — concepts referenced ≥ 2 times without their own page
- **Missing cross-references** — pages that should link to each other but don't
- **Data gaps** — concepts mentioned but lacking depth (research candidates)

Output a severity-ranked list. For each finding, propose a fix: update page, create page, research, add cross-reference, skip. Do not make changes without confirmation unless the human said "fix everything."

For autonomous auditing plus quality-gated web research to fill gaps, use the `wiki-self-heal` skill.

---

## Guardrails

- **Never modify `raw/`.** It is immutable. Read only.
- **Never delete wiki pages** without explicit human confirmation. Flag orphans, do not remove them.
- **Never add factual claims without sources.** Every claim traces back to `sources:` frontmatter or a cited URL.
- **Never fabricate citations.** If you can't find a source, say so and skip the claim.
- **Never silently resolve contradictions.** Note the disagreement in both affected pages and let the human decide.
- **Never bypass `wiki/index.md`.** It is not decorative — it is the routing table.

## Navigation quick reference

```bash
# Last 5 operations
grep "^## \[" wiki/log.md | tail -5

# All lint passes
grep "^## \[.*lint" wiki/log.md

# Page count
ls wiki/*.md | wc -l

# Find pages referencing a concept
grep -rl "\[\[concept-name\]\]" wiki/

# Find orphan pages (no inbound wikilinks)
for f in wiki/*.md; do
  name=$(basename "$f" .md)
  [ "$name" = "index" ] && continue
  [ "$name" = "log" ] && continue
  count=$(grep -rl "\[\[$name\]\]" wiki/ --exclude="$(basename "$f")" 2>/dev/null | wc -l)
  [ "$count" -eq 0 ] && echo "orphan: $name"
done

# Recent sources (date-prefixed filenames)
ls raw/ | sort -r | head
```
