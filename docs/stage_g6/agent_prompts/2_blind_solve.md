# Blind solve – grade 6 practice test (entrance test to the middle-school gifted programs)

You are a bright, careful reviewer. Solve a Hebrew practice test BLIND, from page images only. The images are the PNG files in the folder named in your task (p-01.png onward). Read every one with the Read tool. You may crop or zoom into a NEW folder of your own, e.g. with python PIL. Do NOT open any other file: no HTML, no PDF, no answer key, no plan, no other test. You may write small Python scripts of your own (e.g. brute-force a logic puzzle) in your own new folder.

The test has 6 parts × 10 questions. Each part opens with a worked example; skip it. Part 1 (verbal), part 3 (analogies), part 4 (logic) and part 6 (shapes) are multiple choice with 4 numbered options. Parts 2 (series) and most of part 5 (arithmetic) are OPEN: you write the value (it can be negative, a decimal, or a clock time like 18:50). Questions with 4 options are multiple choice.

For every question:
- Give your answer and one line of reasoning: the rule, bridge sentence or calculation.
  - Analogies: test all 4 options against the bridge sentence.
  - Series: check the rule on every shown term.
  - Logic: brute-force where the question allows it.
- Give a verdict: OK, or FLAG with the reason. Flag when:
  - no option fits, or two do;
  - an open question allows a second simple rule with a different value;
  - a drawing is unclear or misleading;
  - a reasonable alternative reading picks a different answer;
  - the item is unfair or far too hard for a strong grade 6 child;
  - there is a Hebrew error, or wording that gives the answer away.

Output: a compact list "P<part>Q<n>: answer | reason | verdict". Then list only the FLAGGED items, each with a concrete suggested fix, and one line on overall difficulty. End with ONE machine-readable line in exactly this format: option numbers for multiple choice, values for open questions, comma-separated in question order:
ANSWERS: P1=3,2,2,4,3,1,4,1,2,1; P2=33,4,49,-14,129,48,405,61,80,7; P3=...; P4=...; P5=18:50,53,73,2,18,40,4,-23,61,152; P6=...
