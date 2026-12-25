# Content engine: how the daily ideas are made

Goal: 10 ranked, fact-checked reel ideas every morning, so the best one can be made that day. Written from the 25 Dec 2026 study (`research/`).

## What the evidence says
- **Shares per 1,000 views is the signal, not views.** Real hits sit at 14-43. Ordinary finance reels 2-6. Paid ones under 1.
- **Topics that get forwarded:** money you or your parents are owed; paying too much without knowing; free or cheaper until a date; a trick with a rupee loss; a rule change at work; paperwork for a life stage; awkward money talk between two people.
- **Topics that don't:** fund categories, FD laddering, tax harvesting, celebrity earnings (watched, not sent), foreign news.
- **Second movers still win.** The same Aadhaar deadline did 262K for one creator and 1.5M for another about 5 days later.
- **X is early for only some topics** (UPI alerts up to 13 days, plastic notes up to 4). The RBI page is the best early source for rules.

## Daily run (all in the cloud; no laptop needed)
1. **Rules and news** (WebFetch, together): `https://www.rbi.org.in/Scripts/NotificationUser.aspx`, `https://www.businesstoday.in/personal-finance`, `https://www.outlookmoney.com/news`, `https://www.outlookmoney.com/banking`, `https://www.moneylife.in/`. Plus one rotating search (EPFO / IRDAI health insurance / new rules from the 1st). Check the newest item's date: stored copies can be old. Mondays add SEBI RSS, Income Tax news, TRAI, PIB.
2. **Creators**: read `data/creators.json` (written before this run by `.github/workflows/creators.yml`, through Meta's official API). Use it if `date` is today or yesterday. `breakouts` are reels under 10 days old at 2x that creator's typical views. If the file is missing or older, Instagram was not read today: say so, and lean on X and news.
3. **Judge the breakouts** by views against typical, then comments and reposts. The API never gives other people's share counts, so write "shares not checked". For topic types with known share rates, use the table in `ops/COPYWRITING.md`.
4. **X** (cloud browser, no login, read only): open the profile pages of the accounts below. Each shows recent posts with likes and views. X search needs a login, so do not use it. If a page shows only old or no posts, use WebSearch limited to x.com. 300+ likes is useful. A viral post is a lead, never a source.
   **X every day (10):** IndianTechGuide, Indian_Analyzer, CaVivekkhatri, PushkarRThakur, Ravisutanjani, DealsDhamaka, StoxPlexShubham, LiveLawIndia, thekaipullai, PIBFactCheck
   **X rotating (5 a day):** SanjayYada7n, drprashantmish6, NIKHILLJHA, pattufreefincal, Abhishekkar_, IndiaTaxTalk, Harshith740, R_N_Vaghani, refsrc, monikahalan, gurjota, __my__opinions, CCardClarity, officialepfo, NPCI_NPCI
5. **Questions people type:** WebFetch Google autocomplete for 2 phrases tied to the top ideas.
6. **Merge** into one list. Same topic from two places = one idea, stronger score.
7. **Fact-check the top 10.** One official page, or two news reports that agree. Run every sum. If it can't be checked, it can't be in the list.
8. **Score, rank, write** the top 10 into the Sheet's "Daily ideas" tab (new rows directly under the header, newest first) and `ideas/<date>.md`.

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
A first line in Hinglish a stranger understands; who sends it to whom; **our fresh angle** (what earlier reels missed: the condition, the worked sum, what to do if refused, the correction); sources; format (from COPYWRITING.md); best-before date.

## Never
Stock, fund or insurance picks; politics; proposals presented as rules; copied scripts, footage or titles; real politicians or film stars; naming a company as a villain; claims from another reel that were not checked. Never like, follow, comment, save, message or post while researching. If Instagram or X shows a login wall or challenge: stop that site for the day and say so.

## If something can't be read
Carry on with the rest, mark it "not checked", and name it in the message. Never sign in to anything, and never try to get past a login page. `ig_read.js` is only for hand checks of share counts.
