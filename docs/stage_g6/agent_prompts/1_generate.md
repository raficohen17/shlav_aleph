# Writing one grade-6 practice test (your task gives N)

Write ONE original Hebrew practice test for the Israeli gifted-program entrance test taken in GRADE 6 (the computerized test for the middle-school gifted programs). The test is ו{N}, file tests/test_g6t{N}.html. Working folder: the generator kit (the repo layout: docs/stage_g6 + tests/ + template/) (all paths below are relative to it).

Read in this order and follow exactly:
1. generator_spec_g6.md – the binding rules, including the plan clarifications and "לקחים מבדיקת הפיילוט (ו1)".
2. test_plan.md – only the section "## מבחן ו{N}". Every assignment there is binding: series and answers, exact shape rules, arithmetic answers, analogy relation and logic type of each item, and the correct-answer position of every multiple-choice item. If one is impossible, report it rather than silently swapping it.
3. ../stage_b_g3/generator_spec_g3.md – lessons 1–15.
4. template/reference_b.html – markup and classes only. The stylesheet is template/style.css; link it from tests/ as ../template/style.css.
5. topics_g6.md – facts, the 6 chapters, question types, tricks, and the forbidden items.

tests/test_g6t1.html is the finished pilot. Use it as a markup and quality reference only; never reuse its content, pairs, stories or puzzles. Another agent may still be editing it, so do not modify it.

Then:
- Write tests/test_g6t{N}.html: 6 parts, 60 questions, one worked example per part, and the key at the end. No nikud.
- Logic checks: for every logic item, write a small Python brute-force script that proves the question has exactly one answer, and run it. Put the scripts in scratch/g6t{N}_logic/ (create it).
- Series checks: verify every part 2 series with code. The rule must reproduce every shown term and the answer. Also check that no second simple rule fits all shown terms with a different value.
- Render with scripts/render.sh tests/test_g6t{N}.html pdf/test_g6t{N}.pdf. Look at every page as an image (pdftoppm -r 60 -png into scratch/g6t{N}_self/). Fix overflow and unclear drawings.
- Self-check: solve everything from the rendered pages.
  - The answer matches the key, the position matches the plan, and the value matches the plan.
  - Analogies: test the bridge sentence on all 4 options.
  - Figures: test all rotations and mirrors and other counts against every option.
  - Analogy pairs: check that the bold pairs are not the ones used in the pilot (ו1).

Report back in under 300 words: paths and page count; any plan assignment you could not follow; the results of the logic and series checks; items you are unsure of; the number of self-check fixes; and the list of your 10 bold analogy pairs.
