# Evaluation criteria — shlav_aleph website (index.html + quiz.html)

Artifact: the static site (index.html, quiz.html, quiz/quiz.css, quiz/quiz.js, template/style.css). Test content (tests/*.html) is out of scope.
Budget: $50 (session model; judges never on a more expensive tier). Max iterations: 20 (user asked for 20 rounds; plateau does not stop the loop, it only changes the hypothesis source).
Target: weighted score ≥ 4.3 and no criterion below 3.5.

## Data: 8 task scenarios (judge walks each one through the screenshots + source)
- S1 Parent, phone, grade 2 child, November: "There's a test at school in December — which practice tests, and how do I print one?"
- S2 Parent, phone: "Can my grade 3 child take the test? Which test is it, and which practice tests?"
- S3 Parent of grade 6, desktop: "When is registration, what's on the test, and start an online test."
- S4 Child (7), phone: start grade 2 stage A test 3 online and answer the first questions.
- S5 Parent: "Is this official? Who made it and can I trust it?"
- S6 Returning user: continue the test started yesterday / see which tests were already done.
- S7 Parent, phone: get the PDF of grade 2 stage B test 5.
- S8 Grade 6 child: timed test with typed answers; after finishing, understand the score per chapter and what to review.

## Criteria (1–5 each)
1. **Findability – getting the right information** (HIGH, ×2): Can each scenario's information be found fast, on the first screen or one tap away, without reading walls of text? 5 = every scenario answered within 1–2 taps with clear information scent; 3 = findable but needs scrolling/reading dense panels; 1 = key facts hidden or missing.
2. **Navigation & wayfinding** (HIGH, ×2): Does the user always know where they are and how to get to the other tracks, the quiz, PDFs and back? 5 = clear track entry, persistent/obvious way back and across, consistent labels between home and quiz; 3 = works but long scroll, weak orientation; 1 = users get lost.
3. **Visual design & taste** (HIGH, ×2): Distinct, warm, crafted identity suited to parents and kids (typography, colour, hierarchy, rhythm, details), without hurting clarity. 5 = memorable and polished, like a good product site; 3 = clean but generic/bland template; 1 = ugly or chaotic.
4. **Usability of the quiz** (MEDIUM, ×1.5): For a child on a phone: readable, big targets, clear progress/timer/finish, clear results and review. 5 = effortless for a 7-year-old; 3 = usable with adult help; 1 = confusing.
5. **Mobile usability & readability** (MEDIUM, ×1.5): First screen on a 390px phone, text length, tap targets, line length, scroll length. 5 = first screen answers "which test" and leads on; 3 = OK but long/dense; 1 = broken.
6. **Trust & clarity of copy** (LOW, ×1): Honest, concise, clear about what the site is (unofficial, AI-made, checked), easy to scan. 5 = crisp; 3 = correct but wordy; 1 = misleading or confusing.
7. **Accessibility & robustness** (LOW, ×1): Contrast, focus, RTL correctness, dark mode, no overflow, works without JS for the home page. 5 = solid; 3 = minor issues; 1 = serious problems.

Weighted score = Σ(score×weight) / Σ(weights) where weights = 2,2,2,1.5,1.5,1,1 (Σ = 11).
