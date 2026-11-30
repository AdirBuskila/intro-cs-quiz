# -*- coding: utf-8 -*-
"""M03 · סכום שורה וסכום עמודה — video script (build: tools/video/vid.py M03).

Source: courses/matrices/C03.js (goal: sum one row or one column, and compare all the rows to a reference sum).
Exam anchor: none; the exam scene is an original "בסגנון מבחן" question (bank={}), as VIDEO_PLAN.md assigns (all column
sums equal): a sameCols function whose sum is reset outside the outer loop, so it returns 0 on a matrix whose three
columns all sum to 9.
Avoided on purpose: every quiz item of the course. C03: the 3x3 {{1,4,2},{6,0,3},{5,5,1}} (column 2, best row),
the colSum blank, the equalRows bug line (the reference built from column 0: the video's equal-rows check is written
with a rowSum helper, not as that function), the O(N^2) question. Boss 22A-B-Q1a/b (row/column sum vs the diagonal)
is not touched.
Worked examples (own): a = {{5,1,4,2},{3,6,0,3},{2,2,7,1}}: row 1 sums to 12, column 2 to 11; every row sums to 12, so
allRowsEqual returns 1; with the last cell 4 instead of 1, row 2 sums to 15 and it returns 0.
Every value is computed by a Python mirror and, where a C compiler exists, by running the exact code with clang.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- data (verified)
A = [[5, 1, 4, 2], [3, 6, 0, 3], [2, 2, 7, 1]]
DECL = "int a[3][4] = {{5, 1, 4, 2}, {3, 6, 0, 3}, {2, 2, 7, 1}};"
ROWS = [sum(r) for r in A]
COLS = [sum(A[i][j] for i in range(3)) for j in range(4)]
assert ROWS == [12, 12, 12] and COLS == [10, 9, 11, 6]
ROW_SRC = """int s = 0;
for (int c = 0; c < 4; c++)
    s += a[1][c];"""
COL_SRC = """int s = 0;
for (int r = 0; r < 3; r++)
    s += a[r][2];"""
w_c.check("", DECL + ROW_SRC + ' printf("%d", s);', "12")
w_c.check("", DECL + COL_SRC + ' printf("%d", s);', "11")

EQ_SRC = """int rowSum(int a[][4], int r) {
    int s = 0;
    for (int c = 0; c < 4; c++)
        s += a[r][c];
    return s;
}
int allRowsEqual(int a[][4], int rows) {
    int ref = rowSum(a, 0);
    for (int r = 1; r < rows; r++)
        if (rowSum(a, r) != ref)
            return 0;
    return 1;
}"""
B = [row[:] for row in A]
B[2][3] = 4
assert [sum(r) for r in B] == [12, 12, 15]


def all_rows_equal(M):
    ref = sum(M[0])
    for r in range(1, len(M)):
        if sum(M[r]) != ref:
            return 0
    return 1


assert all_rows_equal(A) == 1 and all_rows_equal(B) == 0
w_c.check(EQ_SRC, DECL + ' int b[3][4] = {{5, 1, 4, 2}, {3, 6, 0, 3}, {2, 2, 7, 4}};'
          ' printf("%d %d", allRowsEqual(a, 3), allRowsEqual(b, 3));', "1 0")

# exam (original): all column sums equal, with the sum reset outside the loops
X = [[2, 4, 3], [5, 1, 2], [2, 4, 4]]
X_SRC = """int sameCols(int m[][3]) {
    int ref = 0, s = 0;
    for (int r = 0; r < 3; r++)
        ref += m[r][0];
    for (int c = 1; c < 3; c++) {
        for (int r = 0; r < 3; r++)
            s += m[r][c];
        if (s != ref)
            return 0;
    }
    return 1;
}"""
XCOLS = [sum(X[r][c] for r in range(3)) for c in range(3)]
assert XCOLS == [9, 9, 9] and [sum(r) for r in X] == [9, 8, 10]    # the columns are equal, the rows are not


def same_cols_buggy(M):
    ref = sum(M[r][0] for r in range(3))
    s, seen = 0, []
    for c in range(1, 3):
        for r in range(3):
            s += M[r][c]
        seen.append(s)
        if s != ref:
            return 0, seen
    return 1, seen


assert same_cols_buggy(X) == (0, [9, 18])
X_MAIN = ' int m[3][3] = {{2, 4, 3}, {5, 1, 2}, {2, 4, 4}}; printf("%d", sameCols(m));'
w_c.check(X_SRC, X_MAIN, "0")
X_FIX = X_SRC.replace("int ref = 0, s = 0;", "int ref = 0;").replace(
    "    for (int c = 1; c < 3; c++) {\n", "    for (int c = 1; c < 3; c++) {\n        int s = 0;\n")
assert X_FIX != X_SRC and X_FIX.count("int s = 0;") == 1
w_c.check(X_FIX, X_MAIN, "1")
OPTS = [("a", m("0")), ("b", m("1"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נסכום שורה אחת, או עמודה אחת, של מטריצה."),
    P("ונבדוק אם לכל השורות אותו סכום, בעזרת סכום ייחוס."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">M03 · מטריצות</div><h1>סכום שורה וסכום עמודה</h1>'
         '<p>סכום של שורה או עמודה, והשוואת השורות לסכום ייחוס.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("כשצריך רק שורה אחת, לא צריך שתי לולאות. מקבעים אינדקס אחד, ורק השני רץ.", do=show("i-g")),
    P(f"שורה מספר אחת: האינדקס הראשון תקוע על אחת, והעמודה {m('c')} רצה מאפס עד שלוש.",
      do=show("i-g-R1", "ir"), say="שורה מספר אחת: האינדקס הראשון תקוע על אחת, והעמודה סִי רצה מאפס עד שלוש."),
    P("שלוש ועוד שש ועוד אפס ועוד שלוש: שתים עשרה.", do=show("i-g-rs1", "ir-m2")),
    P(f"עמודה מספר שתיים: עכשיו האינדקס **השני** תקוע, והשורה {m('r')} רצה מאפס עד שתיים.",
      do=hide("i-g-R1", "ir-m2") + show("i-g-C2", "icl"),
      say="עמודה מספר שתיים: עכשיו האינדקס השני תקוע, והשורה אָר רצה מאפס עד שתיים."),
    P("ארבע ועוד אפס ועוד שבע: אחת עשרה.", do=show("i-g-cs2", "icl-m2", "i-c1"), hold=0.3),
    P("איך לא מתבלבלים? שואלים מה זז. בשורה זזה העמודה, ובעמודה זזה השורה.", do=show("i-c2"), hold=0.5),
], stage='<div class="cc-stack">' + wm.grid("i-g", A, cell=80, size=34, rsum=[None, "= 12", None],
                                            csum=[None, None, "= 11", None], hidden=True)
         + '<div style="display:flex;gap:28px">' + w_c.code("ir", ROW_SRC, size=26, hidden=True)
         + w_c.code("icl", COL_SRC, size=26, hidden=True) + '</div></div>',
   panel=st.card("i-c1", "ex", f"שורה 1: {m('a[1][c]')}<br>עמודה 2: {m('a[r][2]')}")
         + st.card("i-c2", "rule", "🔑 בשורה האינדקס הראשון קבוע, בעמודה השני קבוע"))

ex1 = Scene("ex1", "כל השורות שוות?", [
    P("שאלה נפוצה: האם לכל השורות של המטריצה יש אותו סכום?", do=show("e1-g")),
    P(f"נכתוב קודם פונקציית עזר, {m('rowSum')}: היא מחזירה את הסכום של שורה {m('r')}.", do=show("e1", "e1-m3"),
      say="נכתוב קודם פונקציית עזר, רוֹאוּ סָאם: היא מחזירה את הסכום של שורה אָר."),
    P("עכשיו הרעיון: מחשבים פעם אחת את סכום שורה אפס. זה **סכום הייחוס**.",
      do=hide("e1-m3") + show("e1-m7", "e1-g-R0", "e1-g-rs0", "e1-c3")),
    P("כאן הוא שתים עשרה.", hold=0.2),
    P("ואז משווים אליו כל שורה אחרת, מהשורה הבאה והלאה.", do=hide("e1-m7") + show("e1-m8", "e1-m9")),
    P("שורה מספר אחת: שתים עשרה. שווה, ממשיכים.", do=hide("e1-g-R0") + show("e1-g-R1", "e1-g-rs1")),
    P("שורה מספר שתיים: גם שתים עשרה. סיימנו את כל השורות בלי הבדל, ולכן מחזירים אחת.",
      do=hide("e1-g-R1", "e1-m8", "e1-m9") + show("e1-g-R2", "e1-g-rs2", "e1-m12", "e1-c1"), hold=0.3),
    P("ואם התא האחרון היה ארבע במקום אחת? השורה האחרונה הייתה נותנת חמש עשרה.",
      do=hide("e1-m12", "e1-g-rs2", "e1-g-o2-3") + show("e1-g-n2-3", "e1-g-x2-3", "e1-g-rs2b")),
    P("זה שונה משתים עשרה, אז הפונקציה מחזירה אפס מיד, בלי להמשיך.", do=show("e1-m10", "e1-c2"), hold=0.3),
    P("למה מיד? כי שורה אחת שונה כבר מספיקה כדי שהתשובה תהיה לא. אין טעם לסכום את השאר.", hold=0.5),
], stage='<div class="cc-stack">'
         + wm.grid("e1-g", A, cell=68, size=30, alt={(2, 3): 4}, rsum=["= 12", "= 12", "= 12"], hidden=True,
                   side=[("rs2b", 2, "= 15", "var(--bad)")])
         + w_c.code("e1", EQ_SRC, size=24, hidden=True) + '</div>',
   panel=st.card("e1-c1", "ex", "ייחוס 12: שורה 1 נותנת 12, שורה 2 נותנת 12. מחזירים 1")
         + st.card("e1-c2", "trap", "⚠️ שורה אחת שונה מספיקה: מחזירים 0 מיד")
         + st.card("e1-c3", "rule", "🔑 הייחוס מחושב פעם אחת, משורה 0"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: הפונקציה {m('sameCols')} אמורה לבדוק אם לכל העמודות אותו סכום. מה היא מחזירה כאן?",
      do=show("x-code", "x-g"),
      say="שאלה בסגנון מבחן: הפונקציה סֵיים קוֹלְס אמורה לבדוק אם לכל העמודות אותו סכום. מה היא מחזירה כאן?"),
    P("קודם נבדוק את המטריצה עצמה. כל עמודה כאן נותנת תשע.", do=show("x-g-cs0", "x-g-cs1", "x-g-cs2")),
    P("השורות לא שוות, אבל זה לא משנה: השאלה היא על העמודות. אז התשובה הנכונה היא אחת.", hold=0.3),
    P("עכשיו נריץ את הקוד. הייחוס הוא סכום עמודה אפס: תשע.", do=show("xc-m2", "xc-m3", "x-g-C0")),
    P(f"עמודה מספר אחת: {m('s')} צובר ארבע, אחת וארבע, ומגיע לתשע. שווה לייחוס.",
      do=hide("xc-m2", "xc-m3", "x-g-C0") + show("xc-m5", "xc-m6", "x-g-C1", "x-c1"),
      say="עמודה מספר אחת: אֶס צובר ארבע, אחת וארבע, ומגיע לתשע. שווה לייחוס."),
    P(f"עמודה מספר שתיים: אבל {m('s')} לא התאפס! הוא ממשיך מתשע, ומגיע לשמונה עשרה.",
      do=hide("x-g-C1") + show("x-g-C2", "xc-x1", "x-c2"),
      say="עמודה מספר שתיים: אבל אֶס לא התאפס! הוא ממשיך מתשע, ומגיע לשמונה עשרה."),
    P("שמונה עשרה שונה מתשע, והפונקציה מחזירה אפס, למרות שכל העמודות שוות.",
      do=hide("xc-m5", "xc-m6") + show("xc-m8", "q-ok-a", "q-x-b", "q-n-b"), hold=0.4),
    P(f"הבאג: {m('s')} מאופס פעם אחת, למעלה, ולא בתחילת כל עמודה. אז הסכומים מצטברים מעמודה לעמודה.",
      say="הבאג: אֶס מאופס פעם אחת, למעלה, ולא בתחילת כל עמודה. אז הסכומים מצטברים מעמודה לעמודה."),
    P(f"התיקון: מאפסים את {m('s')} בתוך הלולאה על העמודות, לפני שסוכמים את העמודה.", do=show("x-c3"), hold=0.3,
      say="התיקון: מאפסים את אֶס בתוך הלולאה על העמודות, לפני שסוכמים את העמודה."),
    P("אחרי התיקון, עמודה אחת נותנת תשע, וגם עמודה שתיים נותנת תשע. הפונקציה מחזירה אחת."),
    P("ושימו לב: השורות כאן נותנות תשע, שמונה ועשר. בדיקת שורות ובדיקת עמודות הן שתי בדיקות שונות.", hold=0.6),
], stage='<div class="cc-stack">' + wm.grid("x-g", X, cell=62, size=28, csum=["9", "9", "9"], hidden=True)
         + f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=24)}</div></div>',
   panel=w_c.stem(None, f"מה מחזירה {m('sameCols')} על המטריצה?")
         + st.options("q", OPTS, notes={"b": "התשובה שהייתה צריכה לצאת"})
         + st.card("x-c1", "ex", f"עמודה 1: {m('s = 9')}, שווה לייחוס")
         + st.card("x-c2", "trap", f"⚠️ עמודה 2: {m('s = 9 + 9 = 18')}")
         + st.card("x-c3", "rule", f"🔑 {m('s = 0')} בתחילת <b>כל</b> עמודה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בסכום של שורה, האינדקס הראשון קבוע והעמודה רצה.", do=show("r-1")),
    P("בסכום של עמודה, האינדקס השני קבוע והשורה רצה.", do=show("r-2")),
    P("כדי להשוות שורות, מחשבים סכום ייחוס משורה אפס, ומחזירים אפס בהבדל הראשון.", do=show("r-3")),
    P("וסכום של כל שורה או עמודה מתחיל מאפס מחדש. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wm.grid("rc", A, cell=84, size=36, rsum=["= 12", "= 12", "= 12"], csum=["10", "9", "11", "6"])
         .replace('mx-note h', 'mx-note').replace('mx-note mx-cn h', 'mx-note mx-cn'),
   panel=st.card("r-1", "rule", f"🔑 שורה {m('i')}: {m('a[i][c]')}, העמודה רצה")
         + st.card("r-2", "rule", f"🔑 עמודה {m('j')}: {m('a[r][j]')}, השורה רצה")
         + st.card("r-3", "ex", "ייחוס = סכום שורה 0, ובהבדל הראשון מחזירים 0")
         + st.card("r-4", "trap", "⚠️ הסכום מתאפס בתחילת כל שורה או עמודה"))

SCENES = [title, idea, ex1, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M03", "matrices", "סכום שורה וסכום עמודה", SCENES, bank={})
