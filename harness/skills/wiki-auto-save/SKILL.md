---
name: wiki-auto-save
description: Save a decision or finding to the second brain. Use after a binding decision, an architecture choice, a root cause or another non-trivial finding, and at the end of a work session. Writes the page, the index line and the log entry, then checks all three.
---

# Save to the brain

Skip it when nothing was decided or learned, or the user says not to save. If a page already covers the topic, update that page instead of making a new one.

1. **Pick the place** under `{{BRAIN}}/wiki/`:

   | Folder | For |
   |---|---|
   | `concepts/` | a pattern or rule useful beyond one project |
   | `entities/` | a person, organisation or product |
   | `sources/` | what a source or a project's graph says; the usual place for project decisions |
   | `analyses/` | a comparison or synthesis |
   | `memories/` | one short operational fact or preference (own format, see `{{BRAIN}}/CLAUDE.md`) |

2. **Write the page** in the format from `{{BRAIN}}/CLAUDE.md`. One topic per page. `sources:` is never empty: cite the file, commit, session date or URL. No source, no page.
3. **Index and log.** One line in `wiki/index.md` under the matching heading (memories: in `wiki/memories/MEMORY.md`). One `## [YYYY-MM-DD] <op> | <title>` entry at the end of `wiki/log.md`.
4. **Graph.** If the project's structure changed and it has a graph, run `/graphify <project> --update`. If that fails, say so. Never claim an update that did not run.
5. **Check** that the page exists, the index names it, and the log ends with the entry. Then commit in `{{BRAIN}}`. Push only when the user says so.

Never save passwords, keys or tokens.
