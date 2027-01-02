# Voice modulation: measured, 29 Dec 2026
Tool: `tools/voice_meter/measure.py file.wav` (pitch, pauses, phrase by phrase). Same code run on 10 public reels and on our own takes. Music under a voice hides short pauses, so pause figures for reels with a bed are too low.

| Voice | Views | Syllables/s | Share silent | Usual pause | Longest | Pitch spread (sd, semitones) |
|---|---|---|---|---|---|---|
| Girish DhKyWAMgqra (closest to ours: male, 144 Hz, to camera) | 125K | 3.7 | 12% | 0.21 s | 0.70 s | 3.9 |
| Girish DhVOPORgCT- (140 Hz) | 71K | 3.8 | 14% | 0.19 s | 0.37 s | 3.4 |
| divya DhE7Y8IB9q8 | 4.5M | 4.2 | 14% | 0.17 s | 0.35 s | 3.9 |
| fincaina DfHse9pusRx | 1.2M | 4.1 | 18% | 0.24 s | 0.59 s | 4.6 |
| sipandsips, sakchi, madflix, kaasu (5 with music) | 600K-15M | 4.5-5.4 | hidden | 0.12-0.16 s | 0.12-0.50 s | 3.0-4.6 |
| His own real voice, 5 s | - | 3.9 | 19% | 0.29 s | 0.56 s | 2.7 |
| Our v5 voice (he: too much stress, odd pauses) | - | 3.0 | 30% | 0.49 s | 0.85 s set | 3.1 |
| Our v6 voice | - | 3.45 | 19% | 0.36 s | 0.48 s set, 1.0 s at the end | 2.9 |

## What it means
1. Speaking speed inside a phrase is about the same for Girish and for us. **The slowness was silence, not speed.** Shorten pauses; do not speed the voice up. This explains why 1.0x felt very slow and 1.2x very fast.
2. **Stress is a small move.** In Girish's reels a whole phrase sits within about 4.5 semitones of his normal pitch; only a word peaks at 7-11. Our "thirty-three" lifted the whole phrase 7.7 with a peak of 11.7 and ended up there. That is what he heard as over-stressed.
3. Variety comes from phrase to phrase: neighbours differ by 2-5 semitones, about half of the phrases end low and half end up or level. Ours fall 85% of the time, still a gap to close.
4. Long pauses (0.5-0.7 s) belong at real turns and after a number or promise the viewer must take in; an explainer with steps needs 5-7 of them. Do not chase another reel's share of silence: v6 did and the owner missed the pauses.
5. Asking HeyGen for "stronger", "excited" or adding "!" overshoots. Ask for the situation ("telling a friend over coffee"), and say what not to do.

## Outside evidence
- Review of studies on confident and persuasive speech: more variation in pitch and loudness and a faster rate go with confidence; high pitch and many pauses with doubt. Findings on rate conflict between studies. (DELTA, SciELO)
- Speaking guides agree on one stressed word a sentence. (Advice, not tests)
- HeyGen: short bracket tags such as [pause], [softly], [slowly] exist for its voice API; one tag per place, not on every sentence. Not tested in the web app. Mirror Voice copies his own recorded delivery: the best option for natural modulation.
Limits: 10 reels, two pages for the male match. A strong hint, not proof that the voice caused the views.

## 2 Jan 2027: why the job reel sounded flat, and the fix being tested
Same voice clone ("-- 5"), same words, first 34 s. Both tests made through the HeyGen connector.

| Take | Pitch spread (sd) | Phrase-to-phrase change | Match to his real voice |
|---|---|---|---|
| Job reel as sent (one direction for the whole script) | 2.7 | 1.3 | 0.71 |
| Directed: one tone tag per line | 3.4 | 2.5 | 0.73 |
| No tags, pitch variance 1.35 | 4.3 | 2.6 | 0.70 |
| Girish, closest public match | 3.4-3.9 | - | - |

- Cause: one mood line for the whole script gives the same melody on every sentence.
- Tags: [serious] [warm] [surprised] [calm] [as if sharing a secret] [pause]. A tag changes what follows it until the next tag.
- Lock a word with `<pron ipa="/ˈænəlaɪzɪz/">analyses</pron>`: the verb was read as the plural noun.
- Pending: which take he prefers. Then make it the standard.
