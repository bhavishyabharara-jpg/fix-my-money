> **Not in use.** On 25 Dec 2026 the owner dropped the two-character skit idea. Do not write skits. The Google Vids clip steps below are still correct.

# Chillar and Rocket: characters and how an episode is made
Fictional identical twins, born 4 minutes apart, both played by the owner's own AI twin. The AI label stays on every reel. No reel goes to `queue/` before the owner has approved that exact video.

## The two brothers
| | CHILLAR (older by 4 minutes, never lets it go) | ROCKET |
|---|---|---|
| In one line | Ek-ek rupaya ginta hai | Salary aayi, salary gayi |
| Wants | To never be cheated of one rupee | To enjoy life today |
| Look | Side-parted hair, thin round steel glasses, pen behind ear, olive shirt buttoned to the top | Messy hair, orange floral shirt over white tee, white headphones round the neck |
| Place | Tidy desk: red account book, green lamp, tea, pencils in a row | Bright sofa buried in open delivery boxes |
| Body | Sits straight, still, barely blinks, taps pen twice before a number | Sprawls, big hands, eyebrows, never still |
| Voice | Slow, flat, short sentences, long pauses | Fast, starts before he has thought |
| Says | "Bill dikha." "Likh raha hoon." | "Sirf!" about any price. "Free mein mila!" |
| Odd habits | Writes everything in the red book, including Rs 20 Rocket owes since school. Reuses tea bags. Shuts the book to end an argument | Gives his purchases names. Calls spending "investment". Always has a new parcel |
| Flaw | So careful he misses the fun. About one episode in five he is wrong or too stingy, and Rocket wins | Believes every offer and forgets every form |
| Heart | Quietly pays for Rocket's mistakes and writes it down | Generous; asks the question everyone is embarrassed to ask |

**Rule:** if you hide the names, every line must still sound like only one of them.
**Running thread:** the red book. The book can appear in any episode, but only when it adds something. Target: Rocket's first Rs 1 lakh saved.
**Never:** shaming for being poor, real brands, stock/fund/insurer picks, fear.

## Episode shape (20-30 s)
Accusation with a rupee number → wrong defence with one funny detail → "Bill dikha." → the rule and one sum → early celebration → "Ruk." and the catch, as short steps → the careful brother says on camera who to send it to.
**Every line must add a fact, a turn or a laugh.** Owner's note, 25 Dec 2026: after the last useful fact, stop. Episode 1's closing question and book entry were cut for this (34 s to 27 s).
**Names:** the owner removed the on-screen name tags (25 Dec 2026). Never show or speak a brother's name. Chillar and Rocket are working labels in these notes only.

## Making the clips (Google Vids, owner's Chrome)
1. AI Video > Clear > Ingredients > Avatar > scroll up > Me > Select. Type the prompt. Set Portrait, 720p, x1 and length (click the 10 s mark, then Left arrow once per second).
2. **One brother per clip.** Asking for both in one frame was refused by Google on 25 Dec 2026. Do not reword to get round a refusal.
3. Prompt = fixed description + action + one or two short lines in Devanagari. Keep the fixed parts identical every time:
   - Chillar: "plays a very careful man who writes down every rupee. Realistic scene, natural window light, static phone camera, waist-up, slightly left of centre. He sits very straight at a tidy wooden desk in an Indian flat: green table lamp, glass of tea, sharpened pencils in a row. Neat side-parted hair, thin round steel glasses, olive green shirt buttoned to the top, a pen behind his ear, a thick red cloth-bound account book open in front of him. Calm, deadpan, never smiles."
   - Rocket: "plays a cheerful, impulsive man who buys everything. Realistic scene, natural window light, static phone camera, waist-up, slightly right of centre. He sprawls sideways on a bright sofa in an Indian flat, surrounded by open delivery boxes, shopping bags and a half-unpacked speaker. Messy tousled hair, no glasses, loud orange floral shirt open over a white t-shirt, big white headphones around his neck. Restless, big hand gestures, expressive eyebrows."
   - End: "Quiet room sound, no music, no text on screen."
4. About 1 short sentence per 4 s. In a 10 s clip with three sentences the last one was dropped: use two clips.
5. "Something went wrong" is a glitch: Try again (no time charged). A terms message is a refusal: stop.
6. Click empty canvas, Insert, Insert in new scene. Open "Edit with transcript" on every clip and check each word. File > Download > MP4.
7. Episode 1 used 59 s of clip time for a 34 s reel. Check the seconds left before starting.

## Edit
`tools/twin_edit/ep1/`: `mk2.py` (cuts, zooms, cards, captions), `spr2.py` (cards), `snd2.py` (levels, effects, bed). Copy the folder per episode. Cut every pause except Chillar's. Music drops out for the last entry. Keep Google's sparkle in frame. If a stranger's shoulder shows, crop it out.
Then `ops/EDITING.md` checks.
