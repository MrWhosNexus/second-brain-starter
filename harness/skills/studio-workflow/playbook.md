# Studio workflow (photoreal videos and pictures with any LLM)

A way for one person and any capable coding agent to make short photoreal videos and pictures: the agent writes scripts, the scripts drive real programs (Blender, an editor, a sound program), and the agent looks at the results and corrects them. Nothing here depends on one model or one company. It needs an agent that can run shell commands, edit files and look at pictures.

## 1. The five ideas that made it work

1. **Everything is a script.** Scenes, cuts, words, sound and exports are files. A change is an edit and a new run, never a lost hour of clicking.
2. **Look at every result.** A script that ends without an error proves nothing. The agent opens the picture, compares it with the standard, and says what is wrong.
3. **Still first, film later.** One to three stills of the hardest shot, corrected until they hold, then the whole shot.
4. **One heavy job per computer.** All graphics work stands in one line. More computers, not more jobs at once.
5. **Files are the memory.** Plan, rules, times and state live in files, so any helper, session or other model can go on.

## 2. Roles

| Role | Does | Never |
|---|---|---|
| Owner (a person) | Says what is wanted, approves scripts, records the voice, says yes to paying, installing, posting | |
| Lead (one session) | Plan, order, checks every result with its own eyes, tells the owner in plain words | Renders everything itself |
| Helper (one per video) | Makes one whole video: scenes, renders, sound, words, cut, cover, checks | Touches files of other videos, starts more helpers |
| Recorder (one for all) | Records the real app screens once, for everybody | Draws or invents a screen |
| Reviewer (fresh, did not make it) | Looks at the finished frames, lists the worst faults first | Fixes things |

If the model or plan allows only one request at a time, the same person or session plays the roles one after the other. The files are the same.

## 3. The steps for one video

1. **Script.** 6 to 10 short lines, one idea each. Every line is checked against the product: what does it really do today?
2. **Times.** One file holds the start and end of every shot and word. Everything else reads it. When the real voice arrives, only this file changes.
3. **Shot list.** For each line: what is seen, what moves in the first second, where the words sit.
4. **Stills.** The hardest shot first. Beside a real photo at the same size. At most four rounds.
5. **Render.** Draft size (720 x 1280), 450 to 600 frames of time per video. Slow camera moves: only every second frame, a frame interpolation tool makes the rest. Fast movement: all frames. Scripts skip frames that exist.
6. **Meanwhile**, while renders wait: sound, words, app recordings, cover.
7. **Cut** by script. Words, end card, loudness (-14 LUFS, peak under -1 dB).
8. **Check.** A sheet with two frames a second. The same sheet at phone size. Every close-up at full size. Length, picture size, frame rate, loudness by a tool, not by feeling.
9. **Fix once**, export, small copy for the phone, cover.
10. **Report**: what is done, what is weak, what was not checked. "Nobody has listened to it" is a useful sentence.

## 4. How it gets photoreal

- One large soft light, one coloured edge light, black around them. No glowing white blocks, no flat colours.
- Real sizes in millimetres. Real thickness in glass and clear plastic. Every edge has a small bevel.
- Surfaces are never perfect: fine scratches, fingerprints, dust, small changes in shine.
- Depth of field and motion blur like a real lens (85 to 100 mm for close-ups).
- Movement starts softly, goes slightly past its end, settles. The camera never stands still longer than half a second.
- One strong image per video that nobody has seen before. Ask: would somebody stop for the first second?
- Large black areas look empty on a phone: use dim objects, a reflection or a soft foreground.
- Dust that is too bright and too regular looks like stars.

## 5. Words on the picture

- At most five words at a time, at least 0.9 seconds each, away from bright edges.
- Check everything at 360 x 640. What cannot be read there is too small.
- App screens are always real recordings. Whole sentences stay inside the frame.
- Interpolation tears text: never let it run over a page change, cut straight to the settled page.

## 6. Truth

- Say only what the product does today. If a picture suggests more, change the picture or add a small line.
- Record screens from the version people can download, not from the newest build.
- Never invent numbers, times or results. Leave the place open until there is a real one.
- No other company's logo, name or footage.

## 7. Many jobs, few computers

- `scripts/turn.py` gives every heavy job a ticket: lowest number first, then first come. Every step is worth ten minutes of waiting, so a long wait moves a job up. 2 = tests under a minute, 4 = the video that is next to finish, 5 = everything else.
- Batches of about 120 frames, so others get a turn. At most four waiting jobs per video.
- Packing video files and sound is processor work: use a second lane, so the graphics card does not stand idle.
- `scripts/remote_job.sh` sends a job to another computer. It finishes there even when the connection drops, and is fetched later. One whole shot on one machine: two programs or versions never look exactly the same.
- One file says whose turn it is (NOW and ORDER). Whoever finishes sets the next name.
- Keep 15 GB free on every machine. Fetch and clear often.

## 8. Rules for helpers

- Read the guide, the plan and your script first. Work only in your own folders. Copy shared parts before changing them.
- Stop only processes you started yourself, by their number. A helper once stopped other videos' jobs because the script names were the same.
- Never put a program that takes its own ticket inside another ticket: both wait for ever.
- Never sit in a waiting loop. Start the job in the background and do something else.
- No downloads, installs, sign-ins, uploads or payments without the owner's yes.
- Report in under 150 words: paths, length, what is weak, what changed in the script.

## 9. Traps we paid for

| What happened | What to do |
|---|---|
| A fix was copied from another video and did not help | Find the real cause first; the first explanation was wrong |
| A program downloaded 540 MB by itself although told not to | Watch free space and network after the first run of any new tool |
| The second computer looked idle while a test held its turn | Take the turn only for the minutes that really render |
| Unreal on an M1 Pro ran without path tracing, clear plastic came out broken | Test one frame per program and machine before planning with it |
| Many short tests kept a finished film waiting for its export | Let waiting time count, and look at the line when a job is late |

## 10. Prompts that work with any model

**Lead:** "Read the studio workflow, then the plan. Make the video on the NOW line. Show me the script first. Look at every picture yourself. Tell me in plain words what is done, what is weak and what you did not check."

**Helper:** "You lead one whole video: NAME. Read GUIDE, PLAN and your script first. The picture idea is: ... Work only in folders named NAME. All graphics work goes through turn.py. Stills first: make two of the hardest shot, look at them beside STANDARD, fix them, then render. Report in under 150 words."

**Reviewer:** "You did not make this. Look at these frames in order. List the five worst faults, worst first, with the second where each one is. Is anything shown that the product cannot do? Is any text unreadable on a phone? Answer: good enough as a draft, yes or no."

## 11. Tools and what each one is for

| Job | Tool we use | Free or open replacement |
|---|---|---|
| Scenes and renders | Blender, driven by Python scripts | it is free itself |
| Moving camera through a room | Unreal Engine, by script | Blender |
| More frames per second | Topaz Video AI, by its own ffmpeg | RIFE |
| Raw textures and backgrounds | Open Higgsfield with local models | ComfyUI |
| Editing, end card, loudness | FilmCraft, by command line | ffmpeg |
| Pictures and covers | PhotoCraft, by command line | Pillow (Python) or GIMP |
| Music and sound | FL Studio, by script | REAPER |
| Placeholder voice | Chatterbox, on the own computer | Kokoro |
| Recording an app's real pages | a headless browser with a stepped clock | the same, it is free |
| Sheets, sizes, phone copies | ffmpeg and ffprobe | free |
