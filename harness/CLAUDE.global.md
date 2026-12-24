# Second brain and working rules

The second brain is at `{{BRAIN}}`: curated notes in `wiki/`, sources in `raw/`, standing rules in `rules/`. Read `{{BRAIN}}/CLAUDE.md` before you change anything in it.

## Session start
When a task concerns a project or an earlier decision, search the brain first (`search_brain` or `get_index` on the `second-brain` MCP server, or read `{{BRAIN}}/wiki/index.md`), and read only the matching pages. Skip this for quick questions and unrelated work.

## Plan before building
For anything bigger than a small fix, follow `{{BRAIN}}/rules/planning.md`:
1. **Read** the brain, the code and the memory. Name what you used.
2. **Interview** the human until nothing is a guess.
3. **Spec** to `docs/specs/`, then approval.
4. **Plan** to `docs/plans/`: small tasks, exact files, a proof for each. Then approval.
5. **Build** every task without asking to continue. Tick a box only after its proof passed.
6. **Prove** the result in the real program.
7. **Save** decisions and findings to the brain.

No code before the plan is approved. After approval, stop only if the plan is wrong, something needs money, an account or a password, a step would delete, publish, push, merge or message without approval, or a task still fails after its cause was investigated.

## Working rules
- Say when something is wrong. Never agree to please.
- Read short commands literally: "stop", "don't" and "skip" apply to what follows them.
- Proof is a check that ran, not an opinion. Report failures plainly.
- Build what was asked, not only what lies under it.
- Work on a branch or in a worktree, never on the live main tree.
- No em dashes or en dashes in prose.
- Full versions: `{{BRAIN}}/rules/`. Read the matching file when a rule matters to the task.

## Agents
- The main session plans and checks. Bulky work goes to subagents, with a complete brief that names the brain pages.
- Prefer `scout`, `researcher`, `implementer` and the reviewers over general agents.
- Set `model` on every spawn: `haiku` for lookups and formatting, `sonnet` for research, implementation and review, `opus` only for architecture, hard debugging and final review.
- One task per session. The plan file holds the state.

## Two stores
- **"What does it mean?"** goes to the wiki: central, for all projects, written by hand and cited.
- **"What connects to what?"** goes to graphify, if installed: one graph per project under `<project>/graphify-out/`. Never merge projects into one graph and never edit those files by hand.
- Every graphify build or update must also produce the Obsidian vault (`<project>/graphify-out/obsidian`).
- A project's `GRAPH_REPORT.md` (knowledge gaps, suggested questions) is the starting point for `wiki-self-heal`.

## Saving
After a session with decisions, findings or structural changes:
1. If the project has a graph, run `/graphify <project> --update`.
2. Update the wiki page, `wiki/index.md` and `wiki/log.md` (skill: `wiki-auto-save`).
3. Commit in `{{BRAIN}}`. Push only when the human says so.

Short facts and preferences go to `{{BRAIN}}/wiki/memories/`, one fact per file, with a line in its `MEMORY.md`. Do not keep them in a tool's own memory folder, where other tools cannot see them. Never delete memory files to tidy up. Never store passwords, keys or tokens.

A new rule that applies to every tool goes into `{{BRAIN}}/rules/`, not into this file.
