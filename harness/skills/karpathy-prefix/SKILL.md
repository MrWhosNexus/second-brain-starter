---
name: karpathy-prefix
description: "The reading order before any solution: wiki, then graph, then memory, then write. Use before writing code, a plan, a design or an answer about a project that has pages in the second brain, and put it in every subagent brief."
---

# Wiki. Graph. Memory. Then write.

A plausible answer from training data is the failure this prevents.

1. **Wiki.** Open `{{BRAIN}}/wiki/index.md` (or call `get_index` on the `second-brain` server). Read the pages that matter, and the end of `wiki/log.md` for anything newer. Quote the page, do not paraphrase from memory.
2. **Graph.** Check facts about code structure (what calls what, where something lives) with `/graphify query "<question>"` on the **project's own** graph. No graph: read the files. Never guess a connection.
3. **Memory.** Look in `{{BRAIN}}/wiki/memories/MEMORY.md` for preferences, project state and gotchas.
4. **Write.** Only now. Afterwards: refresh the graph if structure changed, update the wiki page, add the log entry.

## Before you reply
- Did I name the page I used, or say that the brain has none?
- Did I check structural claims in the graph or the files?
- Did I look for an earlier decision before making a new one?
- Is every new decision written to a file, not only said in chat?

If an answer is no, read first.
