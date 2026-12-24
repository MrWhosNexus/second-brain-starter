---
title: GLM 3D Workflow
tags: [glm, 3d, blender, video, workflow]
sources:
  - harness/skills/studio-workflow/playbook.md (this repository, 2026-12-24)
  - https://docs.z.ai/devpack/mcp/vision-mcp-server (accessed 2026-12-24)
  - https://docs.z.ai/guides/llm/glm-5.4 (accessed 2026-12-24)
related: [[glm-setup]]
last_updated: 2026-12-24
---

# GLM 3D Workflow

How to do 3D pictures and videos with GLM and Blender. The full method is the `studio-workflow` skill and its playbook. It was used with other models. **These GLM steps are a proposal from that experience and have not been run with GLM.** Correct this page when you learn more.

## Before the first render

1. **Eyes.** Do the eye test in [[glm-setup]]. No working eyes, no 3D work.
2. **Blender version.** Its Python commands change between versions. Look first, and check commands against the manual of that version, not from memory:

   ```bash
   blender --version
   ```

3. **A real photo** of the thing, saved in the project. It is the standard for every comparison.
4. **A plan**, by `rules/planning.md`. For 3D the spec also names: real sizes in millimetres, camera, lights, materials, picture size, and the photo.

## The loop

One object, one change, one look.

1. Write the script in small files: model, materials, light and camera, render.
2. **Shape first.** Render grey, without materials, at half size. Look. Fix the shape before anything else.
3. **Then light.** One large soft light, one coloured edge light, dark around them.
4. **Then materials.** One at a time, with small imperfections.
5. After **every** render, look at the file and answer in writing:
   - What do I see? (Describe it before judging it.)
   - What are the three worst differences from the photo?
   - Which one do I fix now, and with which line of the script?
6. Fix that one thing. Render again. At most four rounds, then show the human the picture and the photo side by side.
7. Only when the still holds: a short piece of movement, then the whole shot.

Every render goes through the queue, one at a time:

```bash
python3 ~/.claude/skills/studio-workflow/scripts/turn.py -- blender -b -P shot.py
```

## Which problem is it?

| What you see | Likely cause | What to do |
|---|---|---|
| It praises a bad picture | It did not open it, or cannot see it | Repeat the eye test. Make it describe the picture before judging |
| Python errors from Blender | Commands of another version | Give it the version and the exact error. Look the command up in that version's manual |
| No error, but an empty or black picture | Camera points away, no light, object hidden or huge | Print positions and sizes of camera, light and object. Render from a second angle |
| Shape is wrong again and again | Too much at once, sizes guessed | One part at a time, sizes from the photo or a ruler |
| Looks like a computer drawing | Perfect surfaces, flat light, sharp edges | Section 4 of the playbook |
| Each fix breaks something else | Whole script rewritten each time | Change only the named lines, commit after each good picture |
| It says "done" too early | No proof in the plan | The proof is: picture opened, described, compared with the photo |
| It stops or slows down | Credits, or several helpers at once | One helper. See the limits in [[glm-setup]] |
| Blender is very slow | It uses the processor | Have the script print the render device, and set the graphics card |

## First prompt

> /plan-first One picture: a glass of water on a dark table, one large soft light, one coloured edge light. Read glm-3d-workflow in the wiki and the studio-workflow playbook. The photo to match is /path/glass.jpg. Follow the loop: grey shape first, then light, then materials. After every render, open the picture and write what you see before you judge it.
