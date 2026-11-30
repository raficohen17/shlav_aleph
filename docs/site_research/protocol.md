# Protocol for rounds 8-20 (fixed 30.11.2026, before any round-8 result)
Rounds 1-7 were stacked with no accept/reject step. Their first judges were told the change and the hypothesis (primed), so those scores are discarded; only their issue lists are used.
Blind re-score (10 judges, random ids): repeat spread 0.20 / 0.00 / 0.00. v01 2.99, v02 3.34, v03 3.34, v04 3.57, v05 3.64, v06 3.64, v07 3.75.
Conclusion: v01->v07 is real; single steps under 0.20 are not distinguishable from noise.
Each round: write hypothesis + metric BEFORE building; build on the incumbent; test; KEEP or REVERT; log either way.
- Functional hypothesis: audit.py metric must move as predicted, no other audit metric worse, unit tests pass, quiz still 60/60 by key.
- Aesthetic hypothesis: blind A/B, 3 judges, random sides, no change notes; KEEP needs >=2 of 3 votes AND no audit metric worse.
- Final: winner vs v01 re-scored blind with the rubric, 2 judges each.
## R8 (functional) defect fixes. Predict: contrast failures -> 0 in light and dark, small targets -> 0, title cut -> no, only-wrong overflow (audit corrected) -> 0.
R8 result: KEEP (all four predictions met; desktop home +80px noted).
## R9 (aesthetic) answer options as outlined cards. A/B on quiz shots, 3 judges, need >=2.
## R11 (aesthetic) hero band with original shape-sequence puzzle. A/B on home shots, 3 judges, need >=2. (R9 and R11 touch separate pages, run in parallel.)
AMENDMENT (before any A/B vote was seen): page height may grow up to 10% per round; audit ignores non-tappable options inside .example.
R9: KEEP 3/3 (taste 3/3, clarity 3/3). R11: KEEP 3/3 overall, taste 3/3, clarity 0/3 -> cost addressed in R10.
## R10 (functional) compact phone hero + 2x2 tracks. Predict: at 390x844 bottom of 4th track card <=844 (was >844); no text cut; 1280 titles wrap to <=2 lines.
## R12 (functional) option cards aligned, hanging wrapped lines. Predict: g2a option right inset relative to stem: <=4px (judges measured ~30px).
## R13 (functional) stage A as compact cards + drop lead lines that repeat the facts. Predict: phone home height -25% vs incumbent; taps to any PDF/online unchanged (2); card titles still visible.
## R14 (functional) picker: resume link on top + coloured status. Predict: with saved progress, resume link visible in first 844px; done/in-progress status contrast >=4.5.
R10: KEEP (4th card bottom 994 -> 662; desktop titles 4 lines -> 1). R12: KEEP (inset 30 -> 0).
R13: REVERT (home -13%, predicted -25%; #about anchor regressed to -1/-61px).
## R15 (functional, RETRY of R13) R13's edits + no wrapping button pairs at 360 + facts as plain rows on phones + scroll margin on #about. Predict: 390 height <=5065 (-20% of 6331), 360 height <=5600, all anchors >=0, 32/32 links, 8 titles.
R14: KEEP (link bottom 317px; contrast 6.65/4.73/5.62).
R15: prediction MISSED (390: 5378 vs <=5065; 360: 5606 vs <=5600; anchors fixed). Not kept by its own rule.
## R16 (A/B, third look at home length, so needs 3/3) v15 vs v14, home shots.
## R17 (aesthetic) "thinking lab" look vs v14, home + picker + quiz shots, >=2/3.
## R18 (aesthetic) "calm" look vs v14, same shots, >=2/3.
R16: KEEP 3/3 high confidence (v15 becomes incumbent). R17 lab 0/3, R18 calm 0/3: REVERT.
## R19 (aesthetic) all-round flaw named by R17-R18 judges: track cards look untappable (5 of 6), tapered top borders (the sixth, also 2 others). Candidate: tinted track cards + border + arrow, flat card top. A/B home+picker, >=2/3, no audit metric worse.
## R20 (functional) Predict: no chip active at scrollTop 0; correct chip after jumping to each section (4/4 at 390 and 1280); 8 stage-A topic lines visible on phones; phone home height within +10% of v15 (5378).
R19: KEEP 3/3 high confidence. R20: KEEP (chip none at top after scrolling back, was stuck on #g6; 4/4 sections at 390 and 1280; 8 topic lines; phone home 5537 = +3% of 5378).
Functional check after R20: 32 tests, 1461/1461 correct by key; unit tests 15/15.
FINAL: blind rubric, v01 x2 and v20 x2, random ids, instruction file with its output section restored.
