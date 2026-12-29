# Content engine: how the daily ideas are made

Goal: 10 ranked, fact-checked reel ideas every morning, so the best one can be made that day. Written from the 25 Dec 2026 study (`research/`).

**First gate: `AUDIENCE.md`.** Only ideas a mass affluent professional relates to. Everything is written in English. This wins over any older note.

## What the evidence says
- **Shares per 1,000 views is the signal, not views.** Real hits sit at 14-43. Ordinary finance reels 2-6. Paid ones under 1.
- **Topics that get forwarded:** money you or your parents are owed; paying too much without knowing; free or cheaper until a date; a trick with a rupee loss; a rule change at work; paperwork for a life stage; awkward money talk between two people.
- **Topics that don't:** fund categories, FD laddering, tax harvesting, celebrity earnings (watched, not sent), foreign news.
- **Second movers still win.** The same Aadhaar deadline did 262K for one creator and 1.5M for another about 5 days later.
- **X is early for only some topics** (UPI alerts up to 13 days, plastic notes up to 4). The RBI page is the best early source for rules.

## Two runs, one result
- **Laptop run, 10:07 am IST:** reads Instagram and X in signed-in Chrome, so it also gets share counts. Uses `watchlist.md`, `ig_read.js` and the X searches in `research/sources.md` section 5 (steps marked "laptop").
- **Cloud backup, 11:23 am IST:** first checks whether `ideas/<today>.md` is on main. If it is, stop: nothing to do and no message. If not, the laptop was off, so do the whole run with the cloud steps.
- Never make a second set of ideas for the same day.

## Daily run
1. **Rules and news** (WebFetch, together): `https://www.rbi.org.in/Scripts/NotificationUser.aspx`, `https://www.businesstoday.in/personal-finance`, `https://www.outlookmoney.com/news`, `https://www.outlookmoney.com/banking`, `https://www.moneylife.in/`. Plus one rotating search (EPFO / IRDAI health insurance / new rules from the 1st). Check the newest item's date: stored copies can be old. Mondays add SEBI RSS, Income Tax news, TRAI, PIB.
2. **Creators, laptop:** today's names in `watchlist.md` with block 1 of `ig_read.js`, about 40 page loads at a normal pace; keep reels under 10 days old at 2x typical, then open up to 8 with block 2 for shares per 1,000 views. Drop paid reels.
   **Creators, cloud:** read `data/creators.json` (written before this run by `.github/workflows/creators.yml`, through Meta's official API). Use it if `date` is today or yesterday. `breakouts` are reels under 10 days old at 2x that creator's typical views. If the file is missing or older, Instagram was not read today: say so, and lean on X and news.
3. **Judge the breakouts.** Laptop: by shares per 1,000 views; hidden shares = "hidden". Cloud: by views against typical, then comments and reposts. The API never gives other people's share counts, so write "shares not checked". For topic types with known share rates, use the table in `ops/COPYWRITING.md`.
4. **X, laptop:** the four searches in `research/sources.md` section 5 with today's dates.
   **X, cloud** (cloud browser, no login, read only): open the profile pages of the accounts below. Each shows recent posts with likes and views. X search needs a login, so do not use it. If a page shows only old or no posts, use WebSearch limited to x.com. 300+ likes is useful. A viral post is a lead, never a source.
   **X every day (10):** IndianTechGuide, Indian_Analyzer, CaVivekkhatri, PushkarRThakur, Ravisutanjani, DealsDhamaka, StoxPlexShubham, LiveLawIndia, thekaipullai, PIBFactCheck
   **X rotating (5 a day):** SanjayYada7n, drprashantmish6, NIKHILLJHA, pattufreefincal, Abhishekkar_, IndiaTaxTalk, Harshith740, R_N_Vaghani, refsrc, monikahalan, gurjota, __my__opinions, CCardClarity, officialepfo, NPCI_NPCI
5. **Questions people type:** WebFetch Google autocomplete for 2 phrases tied to the top ideas.
6. **Merge** into one list. Same topic from two places = one idea, stronger score. **Then run the five questions in `AUDIENCE.md`; drop what fails before scoring.** Also look for ideas from this viewer's own calendar: RSU vesting, advance tax, home loan resets, return deadlines, appraisal and job-switch months. Fewer than 10 good ideas is fine; never fill the list with ones that fail.
7. **Fact-check the top 10** (and before any reel is made, check every spoken line, card, sample screen and footnote against the law, circular, agreement or official guide itself, with a table in the plan file. Sample screens must show only what the real screen shows). One official page, or two news reports that agree. Run every sum. If it can't be checked, it can't be in the list.
8. **Score, rank, write** the top 10 into the Sheet's "Daily ideas" tab (new rows directly under the header, newest first) and `ideas/<date>.md`.

## Stay three days ahead
After the ideas, fill the plan for **tomorrow, the day after, and the day after that**, so two missed days cost nothing.
1. Read the Sheet's "3-day plan" tab. Keep every row that is still true. Never change a row whose Status is Approved, Made or Posted.
2. For each empty day choose, in this order: an idea he marked in "Your pick" that has no plan row yet; then the highest score whose best-before date is on or after that day. No topic twice in 21 days. Do not put a news-of-the-day idea on days 2 or 3.
3. Write the full script to `plan/<date>.md` with `ops/PRESENTER.md`, `ops/COPYWRITING.md` and `ops/VOICE.md` (mark pauses, stress and pitch in the spoken words) (one presenter, no skits or dialogue): three first lines with the pick marked, a table (seconds, spoken words, what is on screen), who sends it to whom, sources with dates, caption. Recheck each fact and sum on the day it is written. Read `content_engine/LEARNINGS.md` first: its opening rules are compulsory. Follow the structure table in `research/retention-deep-dive.md`, 30-45 s. In every script, give each line a visual and name its kind (generated, real snippet, stock, animation). For a survey, article or circular you quote, save the link and the exact line to show on screen.
4. Status starts as "Script ready". Statuses: Script ready, Made, Approved, Posted, Dropped.
5. If a planned script has gone out of date, mark it Dropped, say why, and fill the day again.
Making and posting are separate steps: no reel with his face goes to `queue/` before he approves that reel.

## Score (100)
| Points | For |
|---|---|
| 30 | Proof people forward it: measured shares per 1,000 on a close reel (20+ = 30, 10-20 = 20, 5-10 = 10). Shares not checked: a breakout at 5x typical = 20, 2-5x = 12, or 500+ likes on X = 12 |
| 20 | Money at stake for the viewer, with something to do about it |
| 15 | One named receiver ("send to the friend buying a bike") |
| 15 | Timing: a date within 2 weeks or news under 3 days old |
| 10 | Not crowded: fewer than 5 recent reels seen. "Not checked" = 5 |
| 10 | The twin plus code-made graphics can show it |
Take off 20 if the honest version needs so many conditions that the first line stops being true.

## Each idea must have
The audience answer (which part of their life); a first line in plain English a stranger understands; who sends it to whom; **our fresh angle** (what earlier reels missed: the condition, the worked sum, what to do if refused, the correction); sources; format (from COPYWRITING.md); best-before date.

## Never
Stock, fund or insurance picks; politics; proposals presented as rules; copied scripts, footage or titles; real politicians or film stars; naming a company as a villain; claims from another reel that were not checked. Never like, follow, comment, save, message or post while researching. If Instagram or X shows a login wall or challenge: stop that site for the day and say so.

## If Chrome is offline, or something can't be read
Carry on with the rest, mark it "not checked", and name it in the message. Never sign in to anything, and never try to get past a login page. `ig_read.js` is only for hand checks of share counts.

## Preview before filming (owner's request, 29 Dec 2026)
- **How (29 Dec):** use `tools/sketch_preview`: a stick-figure video, one drawing per phrase, free offline voice, big captions. The owner rejected the slide-like web preview. Send the MP4, get a yes, then spend HeyGen credits.
After a script is drafted, build a rough moving preview in code (Three.js for objects, plain HTML for type, stills for pictures) and get his yes before using HeyGen credits.

## Story check before any sketch (owner's notes, 29 Dec)
Hook, gap, question, reasons that build, cost, answer, last line. Read the lines in order and join each pair with 'so', 'but' or 'because'; if none fits, move or cut the line. Tell each fact once: the body adds to the hook, never replays it. Hold one number back for the end. Only one ending.
