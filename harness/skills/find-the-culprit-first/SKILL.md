---
name: find-the-culprit-first
description: "Identify the ACTUAL cause of a recurring or annoying symptom empirically BEFORE fixing anything. Use whenever the user reports 'X keeps happening', 'a window keeps popping up', 'it keeps taking me out', 'something is slowing/interrupting me', 'this keeps crashing', or any nuisance whose source is not yet proven. Guards against name-anchoring, first-plausible-match bias, and fixing a real-but-wrong thing. Match the symptom's cadence to the culprit's cadence before touching a fix."
trigger: /find-the-culprit
---

# Find the Culprit First

**The rule: prove what is causing the symptom before you fix anything.** A fix applied to
a plausible suspect that you never confirmed is worse than no fix — it burns time, changes
the user's system, and leaves the real problem running while everyone believes it's solved.

This skill exists because of a real failure: a user reported "the bridge save window
keeps taking me out of my game." The name "bridge" matched a bridge sync task, so
that was fixed first — but that task was `ONLOGON` (fires once per login), and the symptom
recurred **every few minutes during a match**. The cadence never matched. The real culprit
was a *different* task (an auto-updater, every 5 minutes, Interactive session) whose
`git.exe` children flashed console windows. **Had the cadence been checked first, the wrong
fix would never have shipped.**

## When to use

Any nuisance whose cause is not yet proven: recurring windows/popups, focus loss, periodic
slowdowns, "keeps happening", unexplained CPU/disk/network, a process that keeps respawning,
mystery crashes. Not for a bug with an obvious, single, already-located cause.

## The one question that catches most mistakes

**"How often does the symptom happen, and does my suspect fire at that same rate?"**

If the symptom is every ~5 minutes and your suspect runs once at login, it is NOT your
suspect — no matter how well its name matches. Cadence mismatch = wrong culprit. Stop.

## Procedure (do these in order — do not skip to the fix)

1. **Characterize the symptom precisely.** Frequency/cadence (every N minutes? on an action?
   at random?), duration, what it looks like, when it started, what changed recently. Ask the
   user for the cadence if you don't have it — it is the single most discriminating clue.

2. **Enumerate ALL candidates, not the first match.** List every mechanism that could produce
   it. Do not stop at the one whose name matches the user's words — name-matching is the
   trap. On Windows a recurring window can come from: scheduled tasks *with a repetition
   interval* (not just login triggers), startup items, a running background loop that shells
   out periodically, git hooks / file watchers, app auto-updaters, services.

3. **Gather evidence before fixing.** Confirm each candidate against the symptom with real
   data, cheapest first:
   - Logs with timestamps — do the entries recur at the symptom's cadence?
   - Scheduled-task run history and *repetition intervals* (enumerate by interval, not by name).
   - Live process/window monitor — catch the thing as it appears (new `conhost`/`cmd`/
     `powershell`/`git`/`node` processes, their command line and parent).
   - Correlate timing: culprit's fire times must line up with when the user is interrupted.

4. **Confirm the cause↔symptom link.** State the mechanism end to end ("task fires every 5m →
   runs git in an Interactive session → child console window flashes → steals focus"). If you
   can't tell that story from evidence, you have not found the culprit yet — keep looking.

5. **Only now, fix — the smallest change that addresses the confirmed mechanism.** A system/
   config change (scheduled task, startup, service) is persistent and needs the user's
   explicit OK; present the options and let them choose.

6. **Verify against the ACTUAL symptom, not a proxy.** Re-check the real thing the user
   complained about (the window stops appearing at its cadence), not just "the command ran."
   If the symptom persists, you fixed the wrong thing — return to step 2 with what you learned.

## Red flags that you're anchoring (stop and re-check)

| Thought | Reality |
|---|---|
| "The name matches, this must be it." | Names are the trap. Confirm by cadence + evidence. |
| "This is a plausible cause, let me fix it." | Plausible ≠ confirmed. Prove it first. |
| "I found *a* real problem, so I'm done." | You may have found a real-but-wrong problem. Does it match the symptom's cadence? |
| "It fires once at login" (for an every-few-minutes symptom) | Cadence mismatch. Not your culprit. |
| "I'll verify by re-running the command." | Verify against the user's actual symptom, not a proxy. |

## Note

Finding a real defect adjacent to the culprit is a bonus worth fixing and recording — but it
does not close the original ticket. The symptom is closed only when the symptom stops.
