# Handoff: set up your second brain

About you: you already run Claude Code with GLM. This adds memory and planning on top. Your model settings and key stay as they are.

You need `git`, Python 3.9 or newer, and Node.js 22 or newer for GLM's picture tool. It is written for Linux and macOS. On Windows the automatic server start is missing.

**What was tested:** the server and the installer passed their tests on Windows. The Linux and macOS auto-start, and the whole setup with GLM, have not been run yet. So do "Check that it works" line by line.

## The quick way: let your agent do it

Start `claude` in your home folder and paste this:

> Clone https://github.com/MrWhosNexus/second-brain-starter to `~/second-brain`. If that folder exists, stop and ask me. Read its README.md and HANDOFF.md, then do "Step by step" from HANDOFF.md. Run the installer with `--dry-run` first and show me what it would change before you run it for real. Never print or change my API key. If something fails, show me the exact error and do not work around it. At the end, do "Check that it works" and give me the result of each line.

## Step by step

**1. Get the files.**

```bash
git clone https://github.com/MrWhosNexus/second-brain-starter ~/second-brain
```

**2. Make it yours, and private.** Your notes will live in this folder, and this repository is public. **Do not fork it: a fork of a public repository is public too.** Rename the link to it, so nothing can be pushed there by accident:

```bash
cd ~/second-brain && git remote rename origin starter
```

A backup is optional. If you want one, create an empty **private** repository and add it as `origin`.

**3. Look at what the installer would do, then run it.** `--service` keeps the server running after a restart.

```bash
python3 install.py --dry-run --service
```

```bash
python3 install.py --service
```

It adds a marked block to `~/.claude/CLAUDE.md`, copies agents, skills and hooks, adds two hooks to `settings.json`, and points Claude Code's own memory at `wiki/memories/`. It keeps what you already have and backs up each file it changes in `~/.claude/second-brain-backups/`. Those backups can contain your key, so do not share them.

**One shared memory:** what Claude Code remembers from *all* your projects goes into `wiki/memories/`. Every project can read it, the server can serve it, and git commits it with the brain. That is the point of one main memory, and one more reason to keep the brain private. If you work on something confidential, add `--separate-memory` to the install command. It also undoes an earlier install and is remembered for updates; `--shared-memory` switches back. Notes already in `wiki/memories/` stay there until you move them.

Without `--service`, start the server yourself: `python3 server/brain_server.py`

**4. Connect Claude Code to the server.**

```bash
claude mcp add --scope user --transport http second-brain http://127.0.0.1:8765/mcp
```

**5. Add the planning skills (recommended).** [Superpowers](https://github.com/obra/superpowers) guides interviews, plans and testing. The rules work without it.

```bash
claude plugin marketplace add anthropics/claude-plugins-official
```

```bash
claude plugin install superpowers@claude-plugins-official
```

**6. Code graphs (optional, later).** [graphify](https://github.com/safishamsi/graphify) maps what connects to what in a codebase. The rules mention it and work without it.

```bash
pip install graphifyy && graphify install
```

**7. Give GLM its tools.** Follow [glm-setup](wiki/concepts/glm-setup.md): compare your settings, add the picture tool, do the eye test. For 3D work, read [glm-3d-workflow](wiki/concepts/glm-3d-workflow.md) next.

**8. Close Claude Code and open it again.**

## Check that it works

| Do this | You should see |
|---|---|
| `curl http://127.0.0.1:8765/healthz` | `{"ok": true, ...}` |
| `claude mcp list` | `second-brain` connected |
| In a new session: "Which rules do you follow before building something?" | It names reading the brain, the interview, the spec and the plan |
| "Call get_index on the second-brain server" | The index with two GLM pages |
| `/plan-first a small to-do app` | It asks you a question. It must **not** start with code |
| "Use the scout agent to find where the planning rule is" | An answer from `scout`. If this fails, subagents do not work with your model: say "do the tasks one after another yourself" |

If `/plan-first` is unknown, say: "Read ~/second-brain/rules/planning.md and follow it for this: ..."

## How to work now

**Before:** prompt, look, correct, prompt again.

**Now:**

1. Say what you want: `/plan-first ...`
2. Answer its questions. This is where your time goes, and it is the best place for it.
3. Read the spec. Is this the right thing?
4. Read the plan. Does every task have a proof you believe?
5. Say "approved, build all of it" and leave. It stops only for the reasons in `rules/planning.md`.
6. Come back and check the "Done when" list yourself, in the real program.

**First evening:** take one small, real task you would normally prompt your way through, and do it this way. Then tell the agent: "Save what we decided to the brain."

**Three habits that matter most:**

- When you catch yourself correcting the same thing twice, tell it to add a rule to `rules/`. You will not have to say it again.
- When the result is wrong, look at the plan first. The mistake is usually there.
- One task per session. For the next one, start fresh. The plan file and the brain carry the memory.

**How far to let it run:** start with your normal permission prompts. Allow more commands as you see which ones it uses safely. Do not switch permissions off.

## A second computer

Run the server on one machine and let the other one read it over Tailscale. On the machine that has the brain, find its address:

```bash
tailscale ip -4
```

Then use that address, here `100.64.0.10`, for the server and for `claude mcp add` on **both** machines:

```bash
python3 install.py --service --host 100.64.0.10
```

```bash
claude mcp add --scope user --transport http second-brain http://100.64.0.10:8765/mcp
```

If you did step 4 before, remove the old entry first: `claude mcp remove --scope user second-brain`

There is no login. Everyone in your Tailscale network who can reach this port can read your brain. If you share a network with somebody, limit the port in the access controls.

The second machine can read through the server, but writing needs the files. Clone your private repository there, and pull before you write.

## If something goes wrong

| What you see | What to do |
|---|---|
| `curl` cannot connect | Linux: `systemctl --user status second-brain`. macOS: read `~/Library/Logs/second-brain.log` |
| Linux: server is gone after logging out | `sudo loginctl enable-linger $USER` |
| "cannot listen on ..." | The port is in use, or Tailscale is not running. Another port: `--port 8766`, and use it in `claude mcp add` too |
| "host or origin not allowed" | Use the address, not the machine name. Or set `BRAIN_ALLOWED_HOSTS` for the server |
| It starts coding without a plan | Say "stop, planning.md first". If it keeps happening, check that `~/.claude/CLAUDE.md` contains the second-brain block |
| You want everything back as it was | Copy the files back from `~/.claude/second-brain-backups/`, and run `claude mcp remove --scope user second-brain` |

## Updates

```bash
cd ~/second-brain && git pull starter main
```

Commit your own changes first. Then run `python3 install.py` again.
