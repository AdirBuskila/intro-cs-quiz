# -*- coding: utf-8 -*-
"""M02 · לעבור על כל התאים — video script (build: tools/video/vid.py M02).

Source: courses/matrices/C02.js (goal: visit every cell with two nested loops, and compute a sum, a count and a
maximum). Exam anchor: none; the exam scene is an original "בסגנון מבחן" question (bank={}), as VIDEO_PLAN.md assigns:
the output of a count of negatives whose counter is reset inside the outer loop (prints the last row's count, 1).
Avoided on purpose: every quiz item of the course. C02: the 3x3 {{3,8,1},{6,2,9},{4,7,6}} (sum 46, count > 4),
the column-first print of {{1,2,3},{4,5,6}}, the all-negative max example, countPositive with j < ROWS.
Worked examples (own): a = {{4,-2,7},{-5,3,-1},{6,0,-8}}: sum 4 (row by row 9, 6, 4), 4 negatives, max 7.
Every value is computed by a Python mirror and, where a C compiler exists, by running the exact code with clang.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- data (verified)
A = [[4, -2, 7], [-5, 3, -1], [6, 0, -8]]
DECL = "int a[3][3] = {{4, -2, 7}, {-5, 3, -1}, {6, 0, -8}};"
ORDER = [(i, j) for i in range(3) for j in range(3)]       # the order the nested loops visit the cells
assert len(ORDER) == 9
RUN = []
s = 0
for i in range(3):
    s += sum(A[i])
    RUN.append(s)
assert RUN == [9, 6, 4] and sum(map(sum, A)) == 4
NEG = [(i, j) for i, j in ORDER if A[i][j] < 0]
assert len(NEG) == 4 and NEG == [(0, 1), (1, 0), (1, 2), (2, 2)]
MX = A[0][0]
CHANGES = []
for i, j in ORDER:
    if A[i][j] > MX:
        MX = A[i][j]
        CHANGES.append((i, j))
assert MX == 7 and CHANGES == [(0, 2)]

LOOP_SRC = """for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
        visit(a[i][j]);"""
SUM_SRC = """int s = 0;
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
        s += a[i][j];"""
w_c.check("", DECL + SUM_SRC + ' printf("%d", s);', "4")
CNT_SRC = """int neg = 0, max = a[0][0];
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++) {
        if (a[i][j] < 0)
            neg++;
        if (a[i][j] > max)
            max = a[i][j];
    }"""
w_c.check("", DECL + CNT_SRC + ' printf("%d %d", neg, max);', "4 7")

# exam (original): the counter is reset inside the outer loop
X = [[2, -3, 5, -1], [-4, 6, -2, 0], [1, -7, 3, 8]]
X_SRC = """int a[3][4] = {{2, -3, 5, -1},
               {-4, 6, -2, 0},
               {1, -7, 3, 8}};
int neg;
for (int i = 0; i < 3; i++) {
    neg = 0;
    for (int j = 0; j < 4; j++)
        if (a[i][j] < 0)
            neg++;
}
printf("%d", neg);"""
PER_ROW = [sum(1 for v in row if v < 0) for row in X]
assert PER_ROW == [2, 2, 1] and sum(PER_ROW) == 5
w_c.check("", X_SRC, "1")                                  # only the last row survives the reset
w_c.check("", X_SRC.replace("int neg;", "int neg = 0;").replace("    neg = 0;\n", ""), "5")   # the fix
OPTS = [("a", m("1")), ("b", m("5")), ("c", m("2")), ("d", m("0"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על כל התאים של מטריצה, אחד אחד."),
    P("נשתמש בשתי לולאות מקוננות, ונחשב סכום, ספירה ומקסימום."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם מלכודת קטנה.", hold=0.4),
], stage='<div class="kicker">M02 · מטריצות</div><h1>לעבור על כל התאים</h1>'
         '<p>שתי לולאות מקוננות: סכום, ספירה ומקסימום.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כדי להגיע לכל תא צריך שני אינדקסים, ולכן שתי לולאות, אחת בתוך השנייה.", do=show("ic")),
    P(f"הלולאה החיצונית מריצה את {m('i')} על השורות.", do=show("ic-m0"),
      say="הלולאה החיצונית מריצה את אַיי על השורות."),
    P(f"ולכל ערך של {m('i')}, הלולאה הפנימית מריצה את {m('j')} על כל העמודות.",
      do=hide("ic-m0") + show("ic-m1"), say="ולכל ערך של אַיי, הלולאה הפנימית מריצה את גֵ'יי על כל העמודות."),
    P(f"כש-{m('i')} שווה אפס, עוברים על שורה אפס משמאל לימין.", do=show("ig-h0-0", "ig-h0-1", "ig-h0-2"),
      say="כשאַיי שווה אפס, עוברים על שורה אפס משמאל לימין."),
    P(f"רק כשהפנימית מסיימת, {m('i')} גדל לאחת, ועוברים על השורה הבאה.",
      do=show("ig-h1-0", "ig-h1-1", "ig-h1-2"), say="רק כשהפנימית מסיימת, אַיי גדל לאחת, ועוברים על השורה הבאה."),
    P("ואז על השורה האחרונה. כך מקבלים את התאים שורה אחרי שורה.", do=show("ig-h2-0", "ig-h2-1", "ig-h2-2", "i-c1")),
    P("הגוף של הלולאה הפנימית רץ פעם אחת לכל תא: שלוש כפול שלוש, תשע פעמים.", do=hide("ic-m1") + show("ic-m2", "i-c2"),
      hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("ic", LOOP_SRC, size=32, hidden=True) + wm.grid("ig", A, cell=92, size=38)
         + '</div>',
   panel=st.card("i-c1", "rule", f"🔑 {m('i')} בחוץ על השורות, {m('j')} בפנים על העמודות")
         + st.card("i-c2", "ex", "הגוף רץ פעם אחת לכל תא: 9 פעמים"))

ex1 = Scene("ex1", "דוגמה: סכום", [
    P(f"התבנית הראשונה: סכום. מאפסים את {m('s')} לפני הלולאות, ובכל תא מוסיפים אליו.", do=show("e1-m0", "e1-m3"),
      say="התבנית הראשונה: סכום. מאפסים את אֶס לפני הלולאות, ובכל תא מוסיפים אליו."),
    P("בשורה אפס: ארבע, מינוס שתיים ושבע. הסכום הוא תשע.", do=hide("e1-m0") + show("e1-g-R0", "e1-g-rs0")),
    P("בשורה אחת: מינוס חמש, שלוש ומינוס אחת. זה מינוס שלוש, והסכום יורד לשש.",
      do=hide("e1-g-R0") + show("e1-g-R1", "e1-g-rs1")),
    P("ובשורה האחרונה: שש, אפס ומינוס שמונה. זה מינוס שתיים, ונשארים עם ארבע.",
      do=hide("e1-g-R1") + show("e1-g-R2", "e1-g-rs2")),
    P(f"אז בסוף הלולאות {m('s')} שווה ארבע.", do=hide("e1-g-R2") + show("e1-c1"), hold=0.3,
      say="אז בסוף הלולאות אֶס שווה ארבע."),
    P(f"שימו לב: {m('s')} מאופס פעם אחת, לפני שתי הלולאות. כך הוא צובר את כל התאים.", do=show("e1-c2"), hold=0.4,
      say="שימו לב: אֶס מאופס פעם אחת, לפני שתי הלולאות. כך הוא צובר את כל התאים."),
], stage='<div class="cc-stack">' + w_c.code("e1", SUM_SRC, size=30)
         + wm.grid("e1-g", A, cell=84, size=36, rsum=["→ 9", "→ 6", "→ 4"]) + '</div>',
   panel=st.card("e1-c1", "ex", f"{m('s')} = 9, אחר כך 6, ובסוף <b>4</b>")
         + st.card("e1-c2", "rule", f"🔑 מאפסים את {m('s')} <b>לפני</b> הלולאות"))

ex2 = Scene("ex2", "ספירה ומקסימום", [
    P("עכשיו שתי תבניות יחד, באותו מעבר: ספירה של התאים השליליים, והמקסימום.", do=show("e2")),
    P(f"ספירה: {m('neg')} מתחיל מאפס, וגדל באחת רק כשהתנאי מתקיים.", do=show("e2-m3", "e2-m4"),
      say="ספירה: נֶג מתחיל מאפס, וגדל באחת רק כשהתנאי מתקיים."),
    P("השליליים כאן: מינוס שתיים, מינוס חמש, מינוס אחת ומינוס שמונה. ארבעה תאים.",
      do=show("e2-g-x0-1", "e2-g-x1-0", "e2-g-x1-2", "e2-g-x2-2", "e2-c1")),
    P("והאפס? הוא לא שלילי, כי התנאי הוא קטן ממש מאפס.", hold=0.3),
    P(f"מקסימום: מתחילים מתא אמיתי של המטריצה, {m('a[0][0]')}, כלומר ארבע.",
      do=hide("e2-m3", "e2-m4", "e2-g-x0-1", "e2-g-x1-0", "e2-g-x1-2", "e2-g-x2-2") + show("e2-m0", "e2-g-h0-0"),
      say="מקסימום: מתחילים מתא אמיתי של המטריצה, אֵיי של אפס, אפס, כלומר ארבע."),
    P("בכל תא שואלים: האם הוא גדול מהמקסימום עד עכשיו? אם כן, הוא המקסימום החדש.",
      do=hide("e2-m0") + show("e2-m5", "e2-m6")),
    P("שבע גדול מארבע, אז המקסימום הופך לשבע. אף תא אחר לא גדול משבע.",
      do=hide("e2-g-h0-0") + show("e2-g-g0-2", "e2-c2")),
    P("למה לא להתחיל מאפס? כי המקסימום צריך להיות ערך שבאמת נמצא במטריצה.", do=show("e2-c3"), hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("e2", CNT_SRC, size=27, hidden=True)
         + wm.grid("e2-g", A, cell=80, size=34) + '</div>',
   panel=st.card("e2-c1", "ex", m('neg = 4'))
         + st.card("e2-c2", "ex", m('max = 7'))
         + st.card("e2-c3", "rule", f"🔑 מקסימום מתחיל מתא של המטריצה, {m('a[0][0]')}"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ידפיס הקוד?", do=show("x-code")),
    P("במבט ראשון, הקוד סופר את התאים השליליים בכל המטריצה.", do=show("xc-m7", "xc-m8")),
    P("בשורה אפס יש שניים, בשורה אחת עוד שניים, ובשורה שתיים אחד. ביחד חמישה.",
      do=hide("xc-m7", "xc-m8")),
    P(f"אבל תסתכלו איפה מאפסים את {m('neg')}: בתוך הלולאה החיצונית.", do=show("xc-x5"),
      say="אבל תסתכלו איפה מאפסים את נֶג: בתוך הלולאה החיצונית."),
    P("זה אומר שבתחילת כל שורה המונה חוזר לאפס, והספירה של השורה הקודמת נמחקת.", hold=0.3),
    P(f"אחרי הלולאות נשארת רק הספירה של השורה האחרונה: מינוס שבע לבד. הקוד מדפיס אחת.",
      do=show("q-ok-a", "x-c2"), hold=0.4),
    P("חמש היא המלכודת: זה מה שהקוד היה מדפיס אילו האיפוס היה לפני הלולאות.", do=show("q-x-b", "q-n-b")),
    P("שתיים היא הספירה של שורה אחרת, ואפס לא יוצא בשום סדר.", do=show("q-x-c", "q-x-d")),
    P("התיקון: מאפסים פעם אחת, לפני הלולאה החיצונית. ומה שמאפסים בפנים, מתחיל מחדש בכל שורה.",
      hold=0.6),
], stage=f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=27)}</div>',
   panel=w_c.stem(None, "מה ידפיס הקוד?")
         + st.options("q", OPTS, notes={"b": "המלכודת"})
         + st.card("x-c2", "trap", f"⚠️ {m('neg = 0')} בתוך הלולאה החיצונית: רק השורה האחרונה")
.replace("", ""))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: שתי לולאות מקוננות, {m('i')} על השורות בחוץ ו-{m('j')} על העמודות בפנים.", do=show("r-1"),
      say="לסיכום: שתי לולאות מקוננות, אַיי על השורות בחוץ, וגֵ'יי על העמודות בפנים."),
    P("סכום וספירה מתחילים מאפס, לפני הלולאות, ומתעדכנים בכל תא.", do=show("r-2")),
    P("מקסימום מתחיל מתא אמיתי, ומתחלף רק כשמוצאים תא גדול ממנו.", do=show("r-3")),
    P("ומה שמאופס בתוך הלולאה החיצונית, מתחיל מחדש בכל שורה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=w_c.code("rc", SUM_SRC, size=34),
   panel=st.card("r-1", "rule", f"🔑 {m('i')} בחוץ על השורות, {m('j')} בפנים על העמודות")
         + st.card("r-2", "rule", "🔑 סכום וספירה: מאפסים לפני הלולאות")
         + st.card("r-3", "rule", f"🔑 מקסימום: מתחילים מ-{m('a[0][0]')}")
         + st.card("r-4", "trap", "⚠️ איפוס בתוך הלולאה החיצונית: מתחיל מחדש בכל שורה"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M02", "matrices", "לעבור על כל התאים", SCENES, bank={})
