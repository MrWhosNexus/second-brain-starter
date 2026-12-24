# Agents and context

Most of the cost of agent work is rereading what is already in the window. Keep the window small.

## Who does what
The main session plans, checks and reports. Subagents do the bulky work, so their file dumps stay out of the main window. A single quick edit can stay in the main session.

| Agent | For | Model |
|---|---|---|
| `scout` | finding where something is | `haiku` |
| `researcher` | one question, web or docs | `sonnet` |
| `implementer` | one scoped code change | `sonnet` |
| `python-reviewer`, `typescript-reviewer`, `react-reviewer` | reviewing a diff | `sonnet` |
| the main model | architecture, hard debugging, final review | `opus` |

Set the model on every spawn. With another provider these three names are slots: `ANTHROPIC_DEFAULT_HAIKU_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL` and `ANTHROPIC_DEFAULT_OPUS_MODEL` decide which model really answers.

Start with one subagent at a time and add more only if your plan's limits allow it. If subagents do not work with your model, do the same tasks one after another.

## A good brief
Goal, exact files, what is already known (with the brain page), what done looks like, which check to run. A subagent knows nothing else. Read the brain first, then delegate.

## Rules
1. Use a narrow agent before a general one.
2. Search first, then read only the lines you need. Do not read whole large files through the shell.
3. No `sleep` or polling loops. Use background jobs that report when they end.
4. One task per session. State lives in the plan file, not in the chat.
5. After a long break, start a fresh session from the plan file.
6. Do not change model or tools in the middle of a session.
7. One writer per file. Two agents never edit the same files at once.
8. Agents run the narrow check and commit each finished task. The main session runs the full test suite.
9. Do not stop a running agent to change a detail. Let it finish, then change the next step.
10. Ask before starting a large multi-agent run.
