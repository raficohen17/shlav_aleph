# Figure review – grade 6 practice test (entrance test to the middle-school gifted programs)

Review ONLY the drawings (SVG figures and drawn tables) of one Hebrew practice test, to catch drawings that are wrong, ambiguous or misleading. The figure items are:
- part 2: series shown as tables, machines or rings;
- part 4: any diagrams;
- part 6: shapes.

The answer key at the end of the HTML (section.answers) states the intended rule or value of each item.

Your task names the HTML and the PDF. Render the relevant pages at 110 dpi (`pdftoppm -r 110 -png -f A -l B`) into a NEW scratch folder of your own and look at them. Also read the SVG source to verify exact coordinates, counts, angles, fills and numbers.

For each figure item:
1. Read the intended rule in the key and verify in the SVG that every frame, cell, number and option follows it exactly:
   - counts;
   - rotation angles and directions, clockwise vs counterclockwise AS SEEN on the page (SVG y points down);
   - mirror vs rotation;
   - fills and colours;
   - positions.
   For tables, rings and machines, check every number against the rule and that the arrows point as the rule says.
2. Check that exactly one option fits (or, for open items, that the value is forced). Then try the 2–3 most natural alternative rules a child might find, including ALL rotations and mirrors for any transformation item, and check that none of them picks a different option or value. Symmetric shapes make rotation and mirror indistinguishable.
3. Check legibility at print size:
   - line weight at least 2, and features not too small;
   - colours (blue/orange/yellow) distinguishable in grayscale;
   - no overlaps that hide information;
   - polygons in options have at most 8 sides;
   - the "?" is clear.
4. Check reading direction: rows read left to right, and the "?" is the last frame on the right. Exception: "missing in the middle" items must follow the rule on both sides.

Report: "P<part>Q<n>: OK", or "PROBLEM: <what exactly, with SVG evidence> → <concrete fix>". Also list any item where the key's explanation does not match the drawing. Do not edit any file.
