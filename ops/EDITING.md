> Read `ops/VOICE.md` before making the voice, and `ops/PRESENTER.md` first: one presenter, professional tone. Where they differ, it wins.

# HOUSE STYLE FROM 26 DEC 2026: moving posters (owner's reference: @vibha.in.progress DhYC2LDtxzi)
This section wins over the older list below. Evidence: `content_engine/research/vibha-and-girish.md`.
1. **Beat table first.** Split the script into 1-3 s beats. For each: exact words, the one key word, the object that shows it, ground, MOVE or HOLD, how it joins the next.
2. **Three grounds:** paper (247,244,237), ink (14,23,38), one accent per reel. Neighbours never match.
3. **Him:** cut out, black and white, in front of an accent circle, or full frame in colour for a personal line. On screen for at least half the reel, never away for more than 3 s, and his voice never stops. If the cut-out edge looks rough, use full frame. Always run `tools/poster_edit/defringe.py` on cut-outs and check hair and ears at full size on the darkest and lightest scenes: the owner rejected a white rim (27 Dec 2026). No big empty cream areas beside him.
4. **Words:** as spoken, blur to sharp in about 0.2 s. Joining words small and light, key word 3-4 times larger and bold. One font family. Key word may repeat huge and faint behind him. Never over his face, never tilted.
5. **The object acts out the word:** cut slices, missing drops out, penalty stamps, deadline page tears. Money objects use real sums.
6. **One camera:** scenes joined by a fast blurred slide of about 0.3 s, or the accent circle growing to fill the screen. Dissolve only between dark scenes.
7. **Pace:** a new scene about every 1.5-2.5 s. HOLD the heavy line up to 4 s with one thing still moving. Numbers and conditions stay long enough to read twice.
8. **Quiet before the key line:** about 0.3 s, no more.
9. **Loop:** last frame matches the first.
10. **Accuracy beats pace:** every condition that changes who the rule applies to stays readable.

## Sound
Voice first. Music: a real, licensed, instrumental track (calm piano or light electronic), at least 15-20 dB under the voice, dipping before the key line. Source: Meta Sound Collection, because Instagram's song library is for personal, non-commercial use. No home-made music. Effects only on real screen events. The owner listens before it goes out; if no track is right, voice only.

## Build order
Beat table, then six stills, then the first 5 seconds, then the rest. Check frames every 0.5 s. Read only the key words in order: they must tell the story.

---
# Older standard (still useful where it does not conflict)
# Editing standard for every new reel (set by the owner 24 Dec 2026; evidence added 25 Dec)

Studied frame by frame: about 55 reels from 16 creators, mostly finance. Details in `content_engine/research/`.

## What the evidence says first
**Editing does not rescue a weak topic.** Heavily edited reels flopped at 20-94K; two single-shot reels passed 1.6M. The edit's job is to make the point clear with the sound off and give no reason to leave.

## Fixed rules from the owner
Whole reel is his digital twin. No old presenter, no old AI voice, no page name or "AI" tag on top of the video. Instagram's AI label, the caption line and the generator's own mark stay. Nothing with his face is posted until he approves it.

## Build
1. **Frame 0 shows the subject** (bike, chain, form, phone) **and a 2-5 word promise** by 0.5 s. First spoken word by 0.1 s.
2. **Four layouts, rotated:** (a) visual on top about 48%, face below, promise tag on the seam; (b) cut-out over a themed world; (c) full face with a punch-in; (d) phone or document full screen, face in a circle.
3. **Full face returns at every turn:** the doubt, the comparison, the close. 1-3 seconds.
4. **Pace:** 3-5 visible changes in the first 5 s, then 3-5 per 10 s. A card that builds counts. A number card may hold 6-11 s if something on it moves. Never one still card for 25 s.
5. **The picture is the noun being spoken.** No generic men looking at charts.
6. **Numbers become objects:** price tag, stack, bill that grows line by line, struck-out value, counter.
7. **Colour means something:** red = cost or trap, green = saving or correct, marigold = the one key word. Nothing else gets those colours.
8. **App and form screens are redrawn**, large, dummy data, one field lit, the rest dimmed.
9. **One pointer at a time:** arrow, circle or highlighted row.
10. **Captions:** 2-5 words, white, one key word coloured, on the seam or at 65-75% height, never over the mouth, hidden while the promise tag is up. Every reel has them: both weak reels with a fair run had none.
11. **One hit moment** with sound and a small shake. No empty white flash frames.
12. **One presenter only.** No second role or skit.
13. **Lists:** whole menu in frame 0, fly back to it between items.
14. **Sources are shown:** our own headline card with name and date. No press clips, politicians or film stars.
15. **Sound:** quiet bed, whoosh on cuts, pop on text, one thud on the hit, voice on top.
16. **Close:** steps or a sheet worth a screenshot, who to send it to, follow card in the last 2-3 s.

## Check before sending
Contact sheet every 0.5 s: words cut off, mouth covered, empty frames, wrong sums, spelling. Safe area: nothing important in the top 220 px or bottom 320 px of 1920. Watch once muted.

Code: `tools/twin_edit/` (cut-out, sprites, scenes, sound).
