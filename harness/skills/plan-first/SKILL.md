---
name: plan-first
description: Plan non-trivial work before building it. Reads the second brain, interviews the user, writes a spec and a task plan as files, gets approval, then builds and checks task by task without babysitting. Use when the user asks to build, add, change or redesign something bigger than a small fix, or types /plan-first.
argument-hint: "[what you want to build]"
---

# Plan first

Request: $ARGUMENTS

1. Read `{{BRAIN}}/rules/planning.md` completely and follow it. It is the rule; this file only starts it.
2. Say which row of its size table this work falls in, and why.
3. Do step 1 (read the brain, the code, the memory). List what you found by page and file name.
4. Do step 2. Ask your first question and wait. Do not write code, a spec or a plan yet.
5. Then the spec from `{{BRAIN}}/templates/spec.md`, approval, the plan from `{{BRAIN}}/templates/plan.md`, approval.
6. After the plan is approved, build all of it. Stop only for the reasons listed in the rule.

If the Superpowers skills are installed, `brainstorming` covers the interview and spec, `writing-plans` the plan, and `subagent-driven-development` or `executing-plans` the building. Use the file locations and stop rules from `planning.md` with them.
