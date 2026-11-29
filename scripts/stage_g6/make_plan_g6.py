"""Generate test_plan.md for 8 grade-6 practice tests (the computerized entrance test to the middle-school
gifted programs). Every item that could collide between tests is fixed here: concrete number series and
their answers, exact shape rules, arithmetic answers, the analogy relation and the logic type per item,
and the correct-answer position of every multiple-choice item.
"""
import collections
import pathlib
import random

random.seed(20261129)
OUT = pathlib.Path(__file__).resolve().parents[2] / "docs" / "stage_g6" / "test_plan.md"
N = 8
PER_PART = 10

# ---------- part 1: verbal context ----------
VERBAL = [
 ("C1", "צמד קישור: לא רק…אלא גם / ככל ש…כך / גם אם / אלא אם כן / כל עוד", "צמד פוסל מיד 2 אפשרויות"),
 ("C2", "תנאי בדיעבד עם השלכה – 3 קווים (אילו…היה…, אז…)", "זמן שלושת הקווים חייב להתאים"),
 ("C3", "פועל ניבי / משלב גבוה (חזר בו, נמנע מ-, עמד על דעתו, נאות ל-)", "לקרוא את כל המשפט עם כל אפשרות"),
 ("C4", "עמדה ונימוק – 3 קווים (אוסר / מתנגדים / הנימוק)", "בדיקת כיוון: הנימוק תואם את העמדה"),
 ("C5", "ניגוד והשוואה: ואילו / בעוד ש / לעומת זאת / דווקא", "שני הצדדים חייבים להיות שונים באמת"),
 ("C6", "צירוף שלם בכל קו (3–6 מילים) – עלילה קצרה", "מסיח 'כמעט': שני קווים נכונים ואחד הפוך"),
 ("N1", "מילת תפל – משפט עם מילה מומצאת; באיזה משפט היא באותה משמעות", "לתרגם לקטגוריה לפי הפעלים שליד המילה"),
 ("S1", "המשפט הבא בסיפור – מסביר את ה'חידה' בסיפור", "למצוא את המוזר; לפסול סתירות"),
]
VERBAL_THEMES = ["ועדת קישוט", "מסע אופניים", "תחרות מדע", "תזמורת בית הספר", "ספרייה עירונית", "טיול לנגב", "מועצת תלמידים",
                 "חוג תיאטרון", "מוזיאון היסטוריה", "גינה קהילתית", "מכבי אש", "כתבה לעיתון", "אליפות שחמט", "שוק איכרים", "רופאת שיניים", "חנות ספרים"]

# ---------- part 3: analogies (relation per item; pairs chosen by the generator, scanned across tests later) ----------
ANALOGY = [
 ("R1", "תכונת אופי ← מה שחסר לה (אדיש : התעניינות)"),
 ("R2", "תכונה ← מה שהיא שואפת אליו (חוקר : לגלות)"),
 ("R3", "'אי אפשר ל-' (אטום : לחדור)"),
 ("R4", "מורפולוגיה – צורת הקטנה (דג : דגיג)"),
 ("R5", "פועל ← החומר שהוא מוסיף (סייד : סיד)"),
 ("R6", "פועל ← החומר שהוא מסיר (קילף : קליפה – אסור דווקא הזוג הזה)"),
 ("R7", "עוצמה חלש ← חזק (קריר : קפוא)"),
 ("R8", "חלק ← שלם רעיוני (מערכה : מחזה)"),
 ("R9", "כלי ← פעולה מדויקת בשם פעולה (מזמרה : גיזום)"),
 ("R10", "גורם ← תוצאה (בצורת : רעב)"),
 ("R11", "פרט ← אוסף (ענב : אשכול)"),
 ("R12", "יוצר ← יצירה (מלחין : סימפוניה)"),
 ("R13", "סמל ← מה שהוא מסמל (מאזניים : צדק)"),
 ("R14", "נרדפות במשלב שונה (פחד : מורא)"),
]
ANALOGY_DOMAINS = ["אמנות", "מדע", "טבע", "משפט וחברה", "מוזיקה", "ספרות", "בנייה", "מטבח", "גוף האדם", "ספורט", "מזג אוויר", "רגשות ואופי", "כלכלה", "חקלאות"]

# ---------- part 4: logic – every type once per test ----------
LOGIC = [
 ("L1", "מה נכון בהכרח (סילוגיזם, כולל 'אף אחד' / שלילה כפולה)", "עיגולים בתוך עיגולים; 'כל A הם B' לא הפיך"),
 ("L2", "סידור בתור / בשורה – 5 אנשים, 4–5 רמזים, שאלה על מקום אחד", "קודם רמז קבוע, אחר כך צמוד, בסוף שלילות"),
 ("L3", "ישיבה סביב שולחן עגול – 5–6 אנשים", "לקבע אחד; לבדוק תמונת ראי"),
 ("L4", "משחק ניחושים – קוד של 3 ספרות או מילה, 4–5 רמזים", "להתחיל מ'אף אחת נכונה'; לוודא פתרון יחיד בסקריפט"),
 ("L5", "הסקת כלל ממקרים (מי מגיב למה) – ולנבא מקרה חדש", "טבלה; לבדוק כל השערה על כל הדוגמאות"),
 ("L6", "קרבה משפחתית", "עץ משפחה מהסוף להתחלה"),
 ("L7", "דוברי אמת ושקר – 3 דוברים, בדיוק אחד משקר", "להניח שכל אחד משקר בתורו ולבדוק סתירה"),
 ("L8", "ימים ותאריכים (היום שאחרי מחרתיים של…)", "לתרגם לציר מספרים"),
 ("L9", "שרשרת השוואות (כבד / גבוה / מהיר) – מי בהכרח…", "לצייר קו; לזהות מה לא נקבע"),
 ("L10", "קבוצות וחפיפה (כמה עושים את שניהם / אף אחד)", "דיאגרמת ון; כלל ההכלה וההפרדה"),
]

# ---------- part 5: arithmetic ----------
ARITH = [  # code, type, trick, answer kind, (lo, hi) for numeric answers
 ("A1", "אומדן / סדר גודל (בחירה: 4 סדרי גודל)", "סדר גודל לפני חישוב", "mc", None),
 ("A2", "'חילזון' – עולה ונופל", "הצעד האחרון לבד", "num", (4, 14)),
 ("A3", "זמנים עם הפסקות (שעה 24 שעות)", "להמיר לדקות", "time", None),
 ("A4", "ספרה חסרה בתרגיל (אותה ספרה בשני מקומות)", "להתחיל מהאחדות", "num", (2, 9)),
 ("A5", "תכונות מספרים – 'מה בהכרח' (בחירה)", "דוגמה נגדית לכל אפשרות", "mc", None),
 ("A6", "עמודים, חיתוכים, מרווחים", "לצייר דוגמה קטנה", "num", (12, 61)),
 ("A7", "פעולה מומצאת מקוננת (כולל שליליים)", "מהסוגריים הפנימיים", "num", (-30, 60)),
 ("A8", "אחוזים – שינוי ואחריו שינוי", "לא חוזרים למחיר המקורי", "num", (60, 400)),
 ("A9", "דרך – זמן – מהירות", "יחידות: קמ\"ש ודקות", "num", (6, 90)),
 ("A10", "הספק משותף (ברזים, פועלים)", "כמה בדקה אחת", "num", (2, 20)),
 ("A11", "ממוצע – כמה צריך כדי להגיע לממוצע", "סכום = ממוצע × כמות", "num", (60, 100)),
 ("A12", "יחס וחלוקה (2:3, 'פי')", "חלקים שווים", "num", (12, 240)),
 ("A13", "שטח והיקף / נפח", "לפרק לצורות", "num", (12, 300)),
 ("A14", "גילים ('בעוד X שנים')", "טבלה: עכשיו / אז", "num", (5, 60)),
]

# ---------- part 2: series – generated concretely ----------
def g_interleaved():
    a, k, b, d = random.randint(2, 6), random.choice([2, 3]), random.randint(30, 60), random.randint(3, 7)
    seq = []
    for i in range(4):
        seq += [a * k ** i, b - d * i]
    return "סדרה שזורה (מקומות אי-זוגיים ×%d, זוגיים −%d)" % (k, d), ", ".join(map(str, seq[:7])) + ", ?", seq[7]

def g_growing():
    x, d, s = random.randint(2, 20), random.randint(1, 4), random.choice([1, 2, 3])
    seq = [x]
    for i in range(6):
        seq.append(seq[-1] + d + s * i)
    return "הפרשים גדלים (+%d, ואז +%d בכל צעד)" % (d, s), ", ".join(map(str, seq[:6])) + ", ?", seq[6]

def g_opcorr():
    a, b, x = random.choice([2, 3]), random.choice([-2, -1, 1, 2, 3]), random.randint(2, 5)
    seq = [x]
    for _ in range(5):
        seq.append(seq[-1] * a + b)
    return "פעולה + תיקון (×%d %+d)" % (a, b), ", ".join(map(str, seq[:5])) + ", ?", seq[5]

def g_negmul():
    x, k = random.randint(2, 6), random.choice([-2, -3])
    seq = [x * k ** i for i in range(5)]
    return "כפל במספר שלילי (×%d)" % k, ", ".join(map(str, seq[:4])) + ", ?", seq[4]

def g_crosszero():
    d = random.randint(6, 15)
    x = d * random.randint(3, 4) + random.randint(1, d - 1)
    seq = [x - d * i for i in range(6)]
    return "חיסור קבוע שעובר את האפס (−%d)" % d, ", ".join(map(str, seq[:5])) + ", ?", seq[5]

def g_decimal():
    k, x = random.choice([2, 3, 5]), random.choice([0.1, 0.2, 0.3, 0.4])
    seq = [round(x * k ** i, 3) for i in range(5)]
    fmt = lambda v: ("%g" % v)
    return "עשרוניים (×%d)" % k, ", ".join(map(fmt, seq[:4])) + ", ?", fmt(seq[4])

def g_table():
    r, c = random.sample(range(2, 10), 2)  # different steps, so both directions must be checked
    x = random.randint(10, 20)
    t = [[x - c * j - r * i for j in range(3)] for i in range(3)]
    shown = " / ".join(", ".join(map(str, row)) for row in t)
    return "טבלה 3×3: בשורה −%d, בעמודה −%d (החסר בפינה הימנית-תחתונה)" % (c, r), shown[: shown.rfind(",")] + ", ?", t[2][2]

def g_tablerows():
    k, x, c = random.choice([2, 3]), random.randint(1, 3), random.randint(3, 9)
    top = [x * k ** i for i in range(4)]
    bottom = [v - c for v in top]
    return "טבלה של 2 שורות: תחתון = עליון −%d (העליונה ×%d)" % (c, k), "עליונה: " + ", ".join(map(str, top)) + " · תחתונה: " + ", ".join(map(str, bottom[:3])) + ", ?", bottom[3]

def g_machine():
    c = random.randint(-3, 5)
    ins = random.sample(range(2, 10), 4)
    outs = [i * i + c for i in ins]
    if random.random() < 0.5:
        return "מכונה x×x%+d (קדימה)" % c, " · ".join("%d→%d" % p for p in zip(ins[:3], outs[:3])) + " · %d→?" % ins[3], outs[3]
    return "מכונה x×x%+d (הפוכה – מה נכנס?)" % c, " · ".join("%d→%d" % p for p in zip(ins[:3], outs[:3])) + " · ?→%d" % outs[3], ins[3]

def g_rings():
    k, start = random.choice([2, 3]), random.randint(2, 9)
    tops = [random.randint(-4, 7) for _ in range(4)]
    bottoms = [start]
    for t in tops:
        bottoms.append(bottoms[-1] + k * t)
    miss = random.randint(1, 3)
    shown = ", ".join("?" if i == miss else str(v) for i, v in enumerate(bottoms))
    return "טבעות: כל עיגול תחתון = הקודם + %d × העליון שמצביע עליו" % k, "עליונים: %s · תחתונים: %s" % (", ".join(map(str, tops)), shown), bottoms[miss]

def g_fib():
    a, b = random.randint(1, 6), random.randint(2, 9)
    seq = [a, b]
    for _ in range(5):
        seq.append(seq[-1] + seq[-2])
    return "כל איבר = סכום שני הקודמים", ", ".join(map(str, seq[:6])) + ", ?", seq[6]

def g_alternating():
    a, b, x = random.randint(3, 9), random.choice([2, 3]), random.randint(1, 6)
    seq = [x]
    for i in range(6):
        seq.append(seq[-1] + a if i % 2 == 0 else seq[-1] * b)
    return "פעולות לסירוגין (+%d, ×%d)" % (a, b), ", ".join(map(str, seq[:6])) + ", ?", seq[6]

def g_squares():
    x, c = random.randint(2, 5), random.choice([-1, 1, 2])
    seq = [(x + i) ** 2 + c for i in range(6)]
    return "ריבועים עוקבים %+d" % c, ", ".join(map(str, seq[:5])) + ", ?", seq[5]

SERIES_GENS = [g_interleaved, g_growing, g_opcorr, g_negmul, g_crosszero, g_decimal, g_table, g_tablerows, g_machine, g_rings, g_fib, g_alternating, g_squares]

# ---------- part 6: shapes – exact rules composed from parts, never repeated ----------
SHAPES_ = ["משולש", "ריבוע", "מחומש", "משושה", "עיגול", "מעוין", "חץ", "צורת L", "טרפז", "כוכב 5 קצוות"]
ASYM = ["חץ", "צורת L", "טרפז", "דגל", "משולש ישר-זווית"]  # rotation must be visible: never rotate a circle / square / star
FILLS = ["לבן / אפור / שחור", "פסים / משבצות / נקודות", "כחול / כתום / צהוב (נבדלים גם בגווני אפור)"]
def shape_rules():
    rules = set()
    while len(rules) < 22:  # 3 independent components in a row
        s = random.choice(ASYM)
        rot = random.choice(["90° עם כיוון השעון", "90° נגד כיוון השעון", "45° עם כיוון השעון", "180°"])
        mv = random.choice(["נקודה שחורה זזה פינה אחת עם כיוון השעון", "נקודה שחורה זזה 2 פינות נגד כיוון השעון", "קו קצר עולה קומה אחת (תחתית→אמצע→למעלה→תחתית)"])
        cyc = random.choice(["מילוי במחזור של 3: " + random.choice(FILLS), "מספר הקווים בפנים +1", "גודל מתחלף קטן/גדול"])
        rules.add(("S1", "שורה – 3 רכיבים עצמאיים", "%s: מסתובב %s; %s; %s" % (s, rot, mv, cyc)))
    while len(rules) < 32:  # missing in the middle
        a = random.choice(["מספר הצלעות +1", "מספר הנקודות +2", "סיבוב 45° עם כיוון השעון", "מילוי מתחלף לבן/שחור"])
        s = random.choice(ASYM) if "סיבוב" in a else random.choice(["משולש", "ריבוע", "מחומש", "עיגול"]) if "צלעות" not in a else "מצולע (מתחיל במשולש)"
        b = random.choice(["סימן + בפינה זז פינה עם כיוון השעון", "המסגרת מתחלפת רציפה/מקווקוות", "חץ קטן מסתובב 90° נגד כיוון השעון"])
        rules.add(("S2", "שורה של 5 – החסר באמצע (מקום 3)", "%s: %s, וגם %s" % (s, a, b)))
    while len(rules) < 44:  # 3x3 latin square with 3 attributes
        a = random.sample(SHAPES_, 3)
        f = random.choice(FILLS)
        n = random.choice(["1/2/3 נקודות", "קו אחד/שניים/שלושה", "קטן/בינוני/גדול"])
        rules.add(("S3", "מטריצה 3×3 – ריבוע לטיני של 3 תכונות", "צורות %s · מילוי %s · %s – כל ערך פעם אחת בכל שורה ועמודה" % ("/".join(a), f, n)))
    while len(rules) < 54:  # overlay / arithmetic of shapes
        op = random.choice(["חיבור (כל הקווים)", "חיבור עם ביטול קווים משותפים", "חיסור (משבצת 1 פחות הקווים של משבצת 2)", "רק הקווים המשותפים"])
        base = random.choice(["ריבוע עם אלכסונים וקווי אמצע", "משושה עם 3 קטרים", "עיגול עם 4 רדיוסים ושני קווים מקבילים", "משולש עם קווים מהקודקודים לאמצע הצלעות"])
        rules.add(("S4", "מטריצה 3×3 – שקפים", "%s; הקווים נלקחים מ-%s" % (op, base)))
    while len(rules) < 64:  # 2x2 analogy, two transformations at once
        t = random.sample(["סיבוב 90° עם כיוון השעון", "שיקוף אופקי", "החלפת צורה פנימית וחיצונית", "היפוך מילוי", "הכפלת מספר הצלעות", "הקטנה לחצי והוספת עותק"], 2)
        s = random.choice(SHAPES_[6:9])
        rules.add(("S5", "אנלוגיה צורנית 2×2 – שתי טרנספורמציות", "%s וגם %s; הצורה בדוגמה לא סימטרית (%s)" % (t[0], t[1], s)))
    while len(rules) < 72:  # body + corner mark
        body = random.choice(["משושה מתחלף פסים/משבצות", "עיגול גדל קטן→בינוני→גדול ושוב", "ריבוע מסתובב 45° עם כיוון השעון"])
        mark = random.choice(["משולש קטן בפינה עובר פינה עם כיוון השעון", "כוכב קטן מתחלף שחור/לבן", "חץ קטן בפינה מסתובב 90° נגד כיוון השעון"])
        rules.add(("S6", "שורה – גוף + סימן בפינה (שתי סדרות נפרדות)", "%s; %s" % (body, mark)))
    while len(rules) < 80:  # counting rules / grid motion
        r = random.choice(["מספר הנקודות במשבצת 3 = משבצת 1 × משבצת 2", "מספר הצלעות במשבצת 3 = משבצת 1 + משבצת 2 (עד 8)", "מספר הקווים בכל שורה סכומו 6",
                           "2 משבצות ברשת 4×4: שחורה צעד ימינה בשורה, אפורה צעד למטה בעמודה – בלי עטיפה ובלי חפיפה",
                           "משבצת ברשת 4×4 זזה באלכסון ונתקלת בקיר תחתון ואז בקיר צדדי (שתי הקפיצות מוצגות)",
                           "צורת L של 3 משבצות ברשת 3×3 מסתובבת 90° עם כיוון השעון סביב המרכז",
                           "מספר הנקודות השחורות פחות הלבנות במשבצת 3 = ההפרש של משבצות 1 ו-2",
                           "בכל שורה: משבצת 3 = משבצת 1 בתוספת הצורה של משבצת 2 בפנים",
                           "נחש של 4 משבצות ברשת 4×4 מתקדם משבצת אחת לאורך השוליים עם כיוון השעון (הזנב נעלם)"])
        rules.add(("S7", "ספירה / תנועה ברשת", r))
    return sorted(rules)


def positions(n):
    pos = ([1, 2, 3, 4] * ((n + 3) // 4))[:n]
    for _ in range(200):
        random.shuffle(pos)
        if all(not (pos[i] == pos[i + 1] == pos[i + 2]) for i in range(n - 2)):
            break
    return pos


used = set()
def fresh(lo, hi, ns):
    pool = [x for x in range(lo, hi + 1) if (ns, x) not in used]
    a = random.choice(pool)
    used.add((ns, a))
    return a

def time_answer():
    while True:
        h, m = random.randint(13, 22), random.choice([5, 10, 20, 25, 35, 40, 50, 55])
        if ("T", h, m) not in used:
            used.add(("T", h, m))
            return "%d:%02d" % (h, m)


# deal series: each test gets 10 of the 13 types, each series value unique
series_by_test = []
seen_series = set()
for t in range(N):
    gens = random.sample(SERIES_GENS, PER_PART)
    items = []
    for g in gens:
        while True:
            desc, shown, ans = g()
            if shown not in seen_series:
                seen_series.add(shown)
                break
        items.append((desc, shown, ans))
    series_by_test.append(items)

shape_all = shape_rules()
by_kind = collections.defaultdict(list)
for r in shape_all:
    by_kind[r[0]].append(r)
for k in by_kind:
    random.shuffle(by_kind[k])
shape_tests = [[] for _ in range(N)]
order = [r for k in sorted(by_kind) for r in by_kind[k]]
for i, r in enumerate(order):
    shape_tests[i % N].append(r)
assert all(len(x) == PER_PART for x in shape_tests), [len(x) for x in shape_tests]

lines = ["# תוכנית ל-8 מבחני תרגול – כיתה ו' (מבחן קבלה לתוכניות למחוננים בחטיבה)", "",
         "נוצר ע\"י `scripts/make_plan_g6.py` (seed קבוע). **מחייב** – כל שיבוץ הוא החלטה.", "",
         "## מבנה כל מבחן (60 שאלות + דוגמה פתורה בכל פרק), 90 דקות",
         "| פרק | נושא | שאלות | אופן מענה |", "|---|---|---|---|",
         "| 1 | הקשר מילולי (השלמת משפטים, מילת תפל, המשפט הבא) | 10 | בחירה מ-4 |",
         "| 2 | סדרות | 10 | **הקלדת מספר** (אין אפשרויות) |",
         "| 3 | אנלוגיות | 10 | בחירה מ-4 |",
         "| 4 | היגיון | 10 | בחירה מ-4 |",
         "| 5 | בעיות בחשבון | 10 | הקלדה, חוץ מ-A1/A5 (בחירה מ-4) |",
         "| 6 | צורות | 10 | בחירה מ-4 |", ""]

for t in range(N):
    T = t + 1
    lines += [f"## מבחן ו{T}", ""]
    # part 1: 6 completions (C1-C6) + N1 x2 + S1 x2, shuffled, easier first
    codes = ["C1", "C2", "C3", "C4", "C5", "C6", "N1", "N1", "S1", "S1"]
    random.shuffle(codes)
    pos = positions(PER_PART)
    lines += ["**פרק 1 – הקשר מילולי**", "", "| # | קוד | סוג | טריק | נושא | מיקום |", "|---|---|---|---|---|---|"]
    for i, c in enumerate(codes):
        v = next(x for x in VERBAL if x[0] == c)
        lines.append(f"| {i+1} | {c} | {v[1]} | {v[2]} | {VERBAL_THEMES[(t*5 + i*3) % len(VERBAL_THEMES)]} | {pos[i]} |")
    # part 2
    lines += ["", "**פרק 2 – סדרות** (הקלדה; הסדרה והתשובה קבועות)", "", "| # | סוג | מה מוצג | תשובה |", "|---|---|---|---|"]
    for i, (desc, shown, ans) in enumerate(series_by_test[t]):
        lines.append(f"| {i+1} | {desc} | {shown} | **{ans}** |")
    # part 3
    rels = random.sample(ANALOGY, PER_PART)
    pos = positions(PER_PART)
    lines += ["", "**פרק 3 – אנלוגיות** (הזוגות – לבחירת הסוכן, ייבדקו מול כל המבחנים)", "", "| # | קוד | קשר | תחום | מיקום |", "|---|---|---|---|---|"]
    for i, (c, r) in enumerate(rels):
        lines.append(f"| {i+1} | {c} | {r} | {ANALOGY_DOMAINS[(t*3 + i*5) % len(ANALOGY_DOMAINS)]} | {pos[i]} |")
    # part 4
    logic = LOGIC[:]
    random.shuffle(logic)
    pos = positions(PER_PART)
    lines += ["", "**פרק 4 – היגיון**", "", "| # | קוד | סוג | טריק | מיקום |", "|---|---|---|---|---|"]
    for i, (c, d, tr) in enumerate(logic):
        lines.append(f"| {i+1} | {c} | {d} | {tr} | {pos[i]} |")
    # part 5
    ar = random.sample(ARITH, PER_PART)
    mcpos = iter(positions(PER_PART))
    lines += ["", "**פרק 5 – בעיות בחשבון**", "", "| # | קוד | סוג | טריק | תשובה / מיקום |", "|---|---|---|---|---|"]
    for i, (c, d, tr, kind, rng) in enumerate(ar):
        if kind == "mc":
            cell = f"בחירה – מיקום {next(mcpos)}"
        elif kind == "time":
            cell = f"הקלדה – **{time_answer()}**"
        else:
            cell = f"הקלדה – **{fresh(rng[0], rng[1], c)}**"
        lines.append(f"| {i+1} | {c} | {d} | {tr} | {cell} |")
    # part 6
    pos = positions(PER_PART)
    lines += ["", "**פרק 6 – צורות** (הדוגמה הפתורה: כלל קל משלך שלא מופיע בתוכנית)", "", "| # | קוד | מבנה | כלל מדויק | מיקום |", "|---|---|---|---|---|"]
    for i, (c, kind, rule) in enumerate(shape_tests[t]):
        lines.append(f"| {i+1} | {c} | {kind} | {rule} | {pos[i]} |")
    lines.append("")

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", OUT, "series", len(seen_series), "shape rules", len(shape_all))
