# shlav_aleph – design research (30.11.2026)

## Current state (read from live HTML/CSS)
Index: H1 + long lead → 4 track cards (anchors) → AI disclaimer → "who takes what" → 4 sections × 8 cards (buttons "אונליין"/"PDF") → structure → tips → footer. One accent `#1F4FD8` on `#F3F5F9`, white 14px-radius cards, Heebo 400–700 + Rubik headings, no imagery, no icons. Quiz: separate picker grid (150px tiles), sticky bar with timer/progress/checkbox/3 buttons, test rendered as a print "paper" (Noto Sans Hebrew from template/style.css), options are `li` rows of 40px min-height.

## Top 8 problems (by impact)
1. **No "which test is my child taking?" decision aid.** Four similar cards differ only in small meta text. Grade 2 vs grade 3 stage B, and stage A vs stage B, are the confusions parents actually have. Eligibility is buried below the disclaimer in a `<details>`.
2. **Dates are stale and not prominent.** Stage A is on 30.11.2026 (gaonchik/lomdania show it in a top bar), but the card says "December". Grade 6 registration closes today and appears only inside the eligibility panel.
3. **One long page with 32 near-identical cards.** Grade 2B, 3B and 6 cards are just "מבחן 1…8". There is no topic, difficulty or duration, so information scent is weak and every option looks equal.
4. **The primary action is ambiguous.** "אונליין" and "PDF" have equal weight on every card. The "כל המבחנים אונליין" link is a separate, competing path, and there is no "start here / test 1 first" recommendation.
5. **The disclaimer sits above the content.** An AI warning before any value makes a poor trust signal. There are no positive signals either: no matching of the official format, no worked example, no last-updated date.
6. **The quiz looks like an adult form.** It renders a print layout on screen, its 40px option rows are below the 2×2 cm kids' guideline, the 0.9rem grey checkbox label is hard to read, and three equal buttons sit in the bar. A child can hit "התחלה מחדש" by accident.
7. **Feedback has no emotion or progress.** Progress is grey text, the timer reads 00:00 counting up, and there is no per-section progress, no encouraging message and no celebration on finish.
8. **Bland, uniform visual language.** Everything is the same white card on grey, with no color coding per track, no illustration and no type contrast. The 4 tracks are not visually distinct, so returning parents can't spot "their" track at a glance.

## Hypotheses (ranked by expected impact)
- **H1:** Replace the track grid with a 2-question chooser above the fold ("באיזו כיתה הילד?" as 4 big chips ב/ג/ו, then for ב "קיבלתם זימון לשלב ב'?" yes/no) that leads to exactly one track → navigation: fewer wrong-track visits and less scroll. Sources: GOV.UK "or" steps https://design-system.service.gov.uk/patterns/step-by-step-navigation/ ; lomdania's "לפי כיתה ושלב" menu and haprofessor's grade/test filter.
- **H2:** Split into one page per track (`g2a.html` etc.) with the index as a router. Each track page holds its tests, structure and tips only → findability: shorter pages, shareable links for parent WhatsApp groups. Source: NN/g information scent https://www.nngroup.com/videos/information-scent/
- **H3:** On each track card and page, add a date strip: "📅 המבחן: 30.11.2026 · בבית הספר · 40 דק'" plus a red "ההרשמה נסגרת היום" chip when a deadline is ≤7 days away → findability: dates are the first thing parents scan for. Evidence: gaonchik and lomdania both lead with the stage A date (https://www.gaonchik.co.il/ , https://www.lomdania.co.il/).
- **H4:** Give each track page a GOV.UK-style numbered step-by-step: 1 "מה במבחן" → 2 "מבחן 1 אונליין (אבחון)" → 3 "תרגול 2–7" → 4 "מבחן 8 בתנאי זמן" → 5 "ביום המבחן". This turns 8 equal cards into a path → usability: a clear start point. Source: https://design-system.service.gov.uk/patterns/step-by-step-navigation/
- **H5:** Add one primary CTA per track, "להתחיל מבחן 1 אונליין ←" (solid, 56px tall), with PDF as a secondary text link carrying a printer icon → usability: one obvious next action. Source: GOV.UK start button https://design-system.service.gov.uk/components/button/
- **H6:** Color-code tracks: ב'-א' coral `#FF6B57`, ב'-ב' teal `#14A3A1`, ג' violet `#7A5AF8`, ו' navy `#1E3A8A`. Use each color on the chip, page header band and quiz bar → navigation: faster recognition on return visits. Source: Khan Academy Kids and Prodigy use per-subject colors; NN/g cards https://www.nngroup.com/articles/cards-component/
- **H7:** Give the grade 2B/3B/6 cards real titles (e.g. the stage A theme names), a section mix ("מילולי · כמותי · צורות") and a duration → findability: stronger scent than "מבחן 3". Source: NN/g information scent.
- **H8:** Move the AI disclaimer to a one-line note under the tests plus the footer, and replace it up top with positive trust bullets: "בפורמט הרשמי של משרד החינוך", "ציון + הסבר לכל שאלה", "חינם, בלי הרשמה, בלי פרסומות", "עודכן 11/2026" → taste and trust. Evidence: competitors all lead with credibility (founder, press, rating).
- **H9:** Show a "בדיקת התאמה" FAQ answer block ("ילדי בכיתה ג' ולא נבחן בשלב א' – איזה מבחן?") as an accordion near the chooser → findability. Source: the iqute/gaonchik FAQs answer exactly these questions.
- **H10:** Make quiz answer options full-width tappable cards at least 64px tall (≈2 cm on phones), with a 12px gap, letter bubble at the start and a 2px border; selected = filled track color + ✓ → usability for 7-year-olds. Source: NN/g kids' physical development, 2×2 cm targets https://www.nngroup.com/articles/children-ux-physical-development/
- **H11:** Use one-question-per-screen mode for grade 2 online (prev/next, a big "הבא" bottom bar), keeping the full-page "paper" view for print and grade 6 → usability: no scrolling for young readers. Source: NN/g children's sites ("avoid scrolling for young children") https://www.nngroup.com/articles/childrens-websites-usability-issues/
- **H12:** Replace the progress text with a segmented progress bar per section (dots filled in track color) plus "שאלה 7 מתוך 20" → usability: kids see how much is left. Source: Duolingo lesson bar https://design.duolingo.com/
- **H13:** Move "התחלה מחדש" into a ⋯ menu behind a confirm dialog, and keep only "סיום ובדיקה" visible, only once ≥1 answer exists → usability: fewer accidental resets.
- **H14:** Add a results screen: big score ring, "כל הכבוד!" or "מתאמנים ומשתפרים" by score band, then per-section bars and a "לתרגל את הטעויות" button → taste and motivation. Source: Duolingo and Brilliant end-of-lesson summaries.
- **H15:** Make instant feedback the default for grade 2 practice, with a soft green `#E6F7EC` / warm amber `#FFF4D6` instead of red for wrong answers, plus a short "נסו לחשוב על…" hint → usability: less discouraging. Source: Khan Academy Kids's gentle error style.
- **H16:** Set grade 2 quiz text at 22px/1.9 in Noto Sans Hebrew (full nikud coverage, see table), and grade 3–6 at 19px → readability. Source: NN/g 14pt min for young kids; BBC GEL games 15px floor https://bbcbreakingnews.pages.dev/gel/features/games-framework
- **H17:** Font pairing: **Fredoka 600** (rounded) for headings/chips + **Assistant 400/600** for parent body text + **Noto Sans Hebrew** for vowelized test text → taste: friendly but trustworthy. Fredoka has Hebrew and nikud marks with mark positioning (verified locally).
- **H18:** Add a sticky bottom tab bar on mobile track pages: "מבחנים · מה במבחן · טיפים · תאריכים" (4 items, 56px) → navigation on phones. Source: NN/g mobile navigation https://www.nngroup.com/articles/mobile-navigation-patterns/
- **H19:** Add a "continue where you stopped" banner on the index, read from the existing localStorage ("המשך מבחן 3 – שאלה 12") → usability for returning visitors.
- **H20:** Add a simple illustrated hero: a flat SVG mascot (an owl or light-bulb character) with 3 blobs in the track colors, under 8 KB inline → taste. Source: Duolingo/Khan Kids character-led friendliness; NN/g says kids expect characters.
- **H21:** Use a 3D "press" button style (4px darker bottom border, translateY on :active) for kid-facing buttons only → taste and affordance for kids. Source: Duolingo buttons.
- **H22:** In the quiz picker, group by track with a colored header and show per-test status chips ("לא התחיל / בתהליך / 85%") → findability of the next test.
- **H23:** Put a "מה במבחן" mini-infographic per track: 3–6 section tiles with icon, question count and minutes (e.g. ו': 6 פרקים · 90 דק') → findability: answers the parents' second question visually.
- **H24:** Show the timer only on request ("להציג שעון") for grade 2, and as a countdown to the real duration for grade 6 → usability: less anxiety for young kids, realism for older ones.
- **H25:** Hit contrast ≥4.5:1 on all text. Muted `#566377` on `#F3F5F9` passes (~5.6:1), but white on coral `#FF6B57` (2.8:1) or teal `#14A3A1` (3.1:1) fails, so put ink text on those fills or use darker text variants (coral `#B4321F` = 6.2:1 on white) → accessibility. Source: WCAG 1.4.3.
- **H26:** Use a print CTA that opens the PDF in a new tab with a size label ("PDF · 12 עמ'") → usability: parents know what they get before tapping.

## Hebrew fonts – nikud check (cmap of Google Fonts Hebrew subset, U+05B0–05C7)
All have GPOS mark positioning. Most lack only meteg (05BD) or rafe (05BF), which is irrelevant for school text.
- **Complete:** Noto Sans Hebrew, Noto Serif Hebrew, Frank Ruhl Libre.
- **All common vowels:** Heebo, Assistant, Fredoka, Rubik, Varela Round, Secular One, Suez One, IBM Plex Sans Hebrew, Alef, Karantina, Amatic SC.
- **Recommendations:**
  - Vowelized body text: Noto Sans Hebrew (open counters, already used in PDFs, so print and screen match).
  - Display fonts: Fredoka, Varela Round or Secular One.
  - Avoid: Karantina and Amatic SC for anything a child reads, since they are condensed or handwritten and work only as decoration.

## Design moods
1. **"מחברת צבעונית" (playful notebook):**
   - Palette: bg `#FFF9F0`, ink `#1F2937`, coral `#FF6B57`, teal `#14A3A1`, violet `#7A5AF8`, sun `#FFC53D`, line `#EADFCF`.
   - Fonts: Fredoka 600 + Assistant, with Noto Sans Hebrew for test text.
   - Shape: 20px radius, chunky 3D buttons, dotted-grid paper texture, sticker-like track chips.
   - Rationale: warm and kid-inviting while staying cream-and-ink clean, close to Khan Academy Kids.
2. **"שקט ואמין" (calm trustworthy, GOV.UK × Oak):**
   - Palette: bg `#F7F7F2`, ink `#0B0C0C`, primary green `#00703C`, link `#1D4ED8`, highlight `#FFDD00`, track tints `#E8F1EC`/`#E6EEFB`/`#F1EAFB`/`#FDEDE8`.
   - Fonts: Assistant 700 headings + Assistant 400 body, with Noto Sans Hebrew for tests.
   - Shape: 4–8px radius, strong left (inline-start) color bars, numbered step-by-step lines, no shadows.
   - Rationale: maximizes parental findability and trust. The fun stays in the quiz only.
3. **"מעבדת חשיבה" (Brilliant-style bold):**
   - Palette: bg `#FFFFFF`, ink `#111827`, deep indigo `#3730A3`, electric lime `#B4F000`, orange `#FF8A00`, soft lilac `#EEF0FF`.
   - Fonts: Secular One headings + Heebo body, with Noto Sans Hebrew for tests.
   - Shape: big geometric shapes (circle, triangle, square, echoing the shapes section), 16px radius, thick 2px outlines, high-contrast blocks.
   - Rationale: signals "thinking puzzles" and appeals to grade 3–6 kids without looking babyish.
