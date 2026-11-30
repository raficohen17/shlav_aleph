# Website redesign: 20 rounds of hypothesis and test (30.11.2026)

**Deployed: round 20 plus two bug fixes.** Blind rubric score: original 2.93 (four judges: 3.09, 2.89, 2.86, 2.86), round 20 3.93 (two judges: 4.09, 3.77). The 4.3 target was **not** reached.

## How far to trust the numbers
- Judges are LLM agents looking at screenshots and code. No parent or child has used the new design.
- Rounds 1-6 (versions v02-v07): changes were stacked with no keep/revert step, and the judges were told the change and the hypothesis. Those scores are discarded. In round 7 all seven versions (v01-v07) were re-scored blind (random ids, no change notes).
- Judge noise: the same version scored twice differed by 0.20, 0, 0, 0 and 0.32. So the total gain (about +1.0) is real; single steps below about 0.3 are not measurable this way.
- Rounds 8-20: prediction written first (`protocol.md`), then measured in a browser (`audit.py`) or put to a blind A/B vote with random sides, 3 judges. A/B judges often preferred the same side for the same reason, so 3/3 is not three independent proofs.
- One rule was amended before any vote: page height may grow up to 10% per round.

## Rounds
| # | Hypothesis | Test | Result |
|---|---|---|---|
| 1 | navigation bar | blind rubric (after the fact) | 2.93 -> 3.34, kept |
| 2 | warm identity, colour per track | blind rubric | 3.34 -> 3.34, no measurable gain; later beat two rival looks 6/6 |
| 3 | facts strip per track | blind rubric | 3.34 -> 3.57, below later noise estimate |
| 4 | compact test bar, finish button, clock fix | blind rubric | 3.57 -> 3.64, within noise |
| 5 | results screen | blind rubric | 3.64 -> 3.64, no measurable gain; had two bugs |
| 6 | identity and navigation defect fixes, saved progress | blind rubric | 3.64 -> 3.75, within noise |
| 7 | blind re-scoring of v01-v07, judge noise | 10 judges | method fixed |
| 8 | fix measured defects | browser | contrast failures, small targets, cut titles, overflow all -> 0; kept (it added the repeated-number bug fixed at the end) |
| 9 | answer options as cards | A/B | 3/3, kept |
| 10 | compact phone header, 2x2 track cards | browser | 4th track card ends at 662px, was 994; kept |
| 11 | "what comes next?" hero | A/B | 3/3 on taste, 0/3 on clarity; kept, cost fixed by round 10 |
| 12 | aligned option cards | browser | inset 30px -> 0; kept |
| 13 | shorter phone home | browser | -13% against a predicted -25%, anchor broken; **reverted** |
| 14 | continue link and status in the list | browser | kept |
| 15 | shorter phone home, second try | browser | prediction **missed** (5378px against <=5065) |
| 16 | round 15 put to a vote, 3/3 required | A/B | 3/3 high confidence, kept |
| 17 | "thinking lab" look | A/B | 0/3, rejected |
| 18 | "calm" look | A/B | 0/3, rejected |
| 19 | tappable track cards | A/B | 3/3 high confidence, kept |
| 20 | right current-track chip, topics on phones | browser | kept |

After the final scoring: the mistakes list is grouped by passage/task (numbers no longer repeat) and a "back to the result" button was added. Checked in the browser, **not** re-scored.

## Checks on the deployed version
32 tests answered by key in the browser: 1461/1461. Unit tests 15/15. Audit at 360, 390 and 1280px, light, and 390px dark: no overflow, no text below WCAG contrast, no tap target under 44px, no cut title. Dark mode was audited, not judged for looks.

## Left open
- The online test list is plain compared with home (all three round 19 judges).
- A test is one long page: no jump between chapters, reading passage far from its questions.
- Grade 3 has no date on the page. Dates on prep sites were not verified, so none were added.
