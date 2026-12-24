# Memory: the LLM wiki comes first

The wiki in this folder is the **main memory** for every tool, model and project. It outranks the model's own knowledge, old chats and any tool's private memory.

## Reading, at the start of every task
1. Open `wiki/index.md` (or call `get_index`). Every time, also when you think you remember.
2. Read the pages that match the task, and the last entries of `wiki/log.md`.
3. Name the pages you used. If there is none, say "the wiki has nothing on this". Then use the files or a primary source, not a guess.

## When sources disagree
1. What the code or the running program shows today
2. The wiki
3. Other notes and chats
4. What the model remembers from training

If 1 contradicts the wiki, correct the page and log it. Never silently pick a side.

## Writing
- Decisions, findings and causes go to a wiki page, the index and the log (`wiki-auto-save`).
- Short facts and preferences go to `wiki/memories/`, one per file, with a line in `wiki/memories/MEMORY.md`. The installer points Claude Code's own memory at this folder.
- Something that is only in a chat is not remembered. Write it down before the session ends.
- No source, no page. No passwords, keys or tokens.
