# Rough video, made only in code (no credits)
Three.js stand-in host + the real reel's layouts + free offline voice. A strip below the reel shows scene number, time, stressed word, pause and tone.
1. `script_x.py`: one row per line (scene, spoken text, caption with *stress*, pause, tone). 2. In a work folder: `npm i three`.
3. `python voice_run.py script_x WORK 1.18` 4. `python render.py WORK x.mp4 1,5,9` for stills, look at them, then without the times for the full video (60 s takes about 2.5 min).
Scenes are in `page.html`. Approve this before any HeyGen credits; its pauses and tone notes become the voice directions.
Another reel: put its scenes in `page_x.html` and run with `PAGE=page_x.html python render.py ...` (example: `page_fraud.html` with `script_fraud.py`).
