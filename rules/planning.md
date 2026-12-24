# Karpathy planning: read the wiki, interview, spec, plan, then build

**Every task starts here.** Only the depth changes with the size of the work. The name comes from the first step: the plan grows out of an LLM wiki, Andrej Karpathy's pattern. The steps after it are the author's own. The human decides **what** and approves the plan once. The agent then builds, checks and repairs without being watched.

## How deep to plan

| Work | What to do |
|---|---|
| A question or a lookup | Read the wiki index and matching pages, then answer and name them |
| A tiny fix with an obvious cause | Read the wiki, write a three-line plan in chat (goal, file, proof), do it, run the proof |
| One small feature or a bug fix in a few files | Read the wiki, short plan in chat: goal, files, proof for each step. Wait for a yes |
| Anything else: new project, several files, a design choice, unclear request | All the steps below, with files |

If a small job grows, stop, say so, and move up a row.

## 1. Read before thinking

In this order, before proposing anything:

1. **The wiki, the main memory** (`memory.md`). `wiki/index.md`, then only the pages that matter. Note what was already decided, tried or ruled out.
2. **The code.** The project's graphify graph if it has one, then the files themselves. Never state how the code works from memory.
3. **Memory.** `wiki/memories/MEMORY.md` for preferences and gotchas.

Name what you used. If the brain has nothing on the topic, say that.

## 2. Interview until nothing is a guess

- Ask about anything whose answer would change what gets built. One topic at a time, in plain language.
- Offer two or three concrete options with your recommendation when the choices can be named.
- Never ask what the brain, the code or the human already answered.
- Say it at this point if the idea looks wrong. It is cheapest now.
- New costs, accounts, licences or services are always a question, never an assumption.

## 3. Write the spec

Copy `templates/spec.md` to `<project>/docs/specs/YYYY-MM-DD-<topic>.md`. It says what and why, what is out of scope, and how "done" is recognised. Explain the design in plain language with a small diagram. **The human approves it.**

## 4. Write the plan

Copy `templates/plan.md` to `<project>/docs/plans/YYYY-MM-DD-<topic>.md`.

- Write it for a builder who has never seen this conversation. Everything they need is in the file.
- Each task is small, names its exact files, and ends in something testable.
- Each task has a **proof**: a command and the output that means it passed.
- No line that decides nothing ("handle edge cases", "add validation", "TBD").

Check it against the spec: every requirement has a task, names match between tasks. **The human approves it.** This is the last planned stop.

## 5. Build without babysitting

- Work on a branch or in a git worktree, never on the live main tree.
- One task at a time, in order. Give each to a fresh subagent when subagents work; otherwise do them one by one yourself.
- For behaviour: write the test, see it fail, write the code, see it pass.
- Run the proof. Tick the box in the plan file only after it passed. Commit that task.
- A failed proof goes back to be fixed. After two failed repairs of the same problem, stop patching and find the cause.
- Do not ask "should I continue?". Continue.

**Stop and ask only when:**

- the plan is wrong or contradicts what you found
- the work needs money, an account, a password, or something outside the plan
- a step would delete data, publish, push, merge, or message somebody, and the human has not already approved it
- the same task still fails after its cause was investigated

If one task is blocked, note it in the plan and carry on with tasks that do not depend on it.

## 6. Prove it

Run every check in the spec's "Done when" list, in the real program. Report what was run and what came out. A model saying "it works" is not proof, and neither is a test that never failed. See `verification.md`.

## 7. Save it

Decisions, findings and what went wrong go into the brain: the project's page, `wiki/index.md`, one entry in `wiki/log.md`. Refresh the project's graph if its structure changed. The next plan starts from here.

## Continuing in a new session

The plan file is the state. A new session gets one line:

> Read `docs/plans/<file>.md` and continue from the first unticked task.
