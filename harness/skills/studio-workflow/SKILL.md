---
name: studio-workflow
description: Make photoreal short videos and pictures with scripted tools (Blender, FilmCraft or ffmpeg, PhotoCraft, FL Studio) and several agents. Use when asked to make, continue, check or plan a video, ad, render, product picture, cover or banner, or to share render work between computers. Works with any model that can run commands and look at pictures.
---

# Studio workflow

1. Read `playbook.md` beside this file. On GLM, also read `{{BRAIN}}/wiki/concepts/glm-3d-workflow.md`.
2. Read the project's plan and state file. If there is none, make them from `templates/`.
3. Then work by the steps in section 3 of the playbook.

Never skip these:
- Look at every picture you make. No picture tool? Say so and stop: you cannot do this work blind.
- Stills first, whole shots later. Every heavy job goes through `scripts/turn.py` (or the project's own queue, never both).
- Say only what the product does today. Never invent a screen, a number or a result.
- No install, download, payment, sign-in, upload or post without the owner's yes.
- Stop only processes you started, by their number.
- Report what is done, what is weak and what you did not check.

Scripts: `scripts/turn.py` (one heavy job at a time) and `scripts/remote_job.sh` (a job on another computer that survives a lost connection). Their first lines explain them.
