# -*- coding: utf-8 -*-
"""M06 · שכנים וגבולות — video script (build: tools/video/vid.py M06).

Source: courses/matrices/C06.js (goal: check a cell and its neighbours without leaving the matrix, and walk over 3x3
windows). Exam anchor: 19A-B-Q6 (return 1 if every two neighbouring cells differ, efficiently), an open question
(bank key None) that no guided quiz uses.
Avoided on purpose: every quiz item of the course. C06: the 6x5 window count, the right-neighbour condition options,
the 3x3 {{1,1,2},{3,3,3},{2,1,1}} pairs, equalBelow, the eight-neighbour sum of 1..9, count[9] of {{9,1,9},...}.
Boss 20A-A-Q5a/b (Sudoku windows) is not touched.
Worked examples (own): the 4x5 g below: the corner (0,0) has 3 neighbours, the edge cell (0,2) 5, the inner (2,2) 8,
counted by a loop over di, dj with a bounds check; its 3x3 windows have corners r in 0..1, c in 0..2: 6 windows.
Exam: the two printed matrices (1 and 0: the 33s at (0,1) and (1,0) are diagonal neighbours) and the solver's
solution from the bank (each cell vs right, down, down-right, down-left; comments dropped), checked against the
definition on random matrices.
Every value is computed by a Python mirror and, where a C compiler exists, by running the exact code with clang.
"""
import itertools
import random
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- data (verified)
G = [[3, 7, 1, 9, 4], [6, 2, 8, 5, 0], [1, 4, 7, 3, 6], [8, 5, 2, 9, 1]]
R, C = 4, 5


def nbrs(i, j, R=R, C=C):
    return [(i + di, j + dj) for di in (-1, 0, 1) for dj in (-1, 0, 1)
            if (di, dj) != (0, 0) and 0 <= i + di < R and 0 <= j + dj < C]


assert len(nbrs(0, 0)) == 3 and len(nbrs(0, 2)) == 5 and len(nbrs(2, 2)) == 8
CNT_SRC = """int cnt = 0;
for (int di = -1; di <= 1; di++)
    for (int dj = -1; dj <= 1; dj++) {
        int r = i + di, c = j + dj;
        if ((di != 0 || dj != 0) && r >= 0 && r < R
                                 && c >= 0 && c < C)
            cnt++;
    }"""
if w_c.CC:
    out = w_c.run(w_c.main_of("#define R 4\n#define C 5\n", "int pts[3][2] = {{0, 0}, {0, 2}, {2, 2}};"
                              " for (int t = 0; t < 3; t++) { int i = pts[t][0], j = pts[t][1]; " + CNT_SRC +
                              ' printf("%d ", cnt); }'))
    assert out == "3 5 8 ", out
CORNERS = [(r, c) for r in range(R) if r + 2 < R for c in range(C) if c + 2 < C]
assert CORNERS == [(r, c) for r in (0, 1) for c in (0, 1, 2)] and len(CORNERS) == 6

# exam 19A-B-Q6
Q = BANK["19A-B-Q6"]
assert "11 10 11" in Q["question"] and "11 33 11" in Q["question"] and "neighbors_differ" in Q["solution"]
E1 = [[11, 10, 11], [17, -5, 13], [10, 11, 10]]
E2 = [[11, 33, 11], [33, 15, 13], [10, 11, 10]]


def differ_def(M):                                          # the definition: every two neighbours differ
    n = len(M)
    return int(all(M[i][j] != M[k][l] for i, j in itertools.product(range(n), repeat=2)
                   for k, l in nbrs(i, j, n, n)))


S_SRC = """int neighbors_differ(int A[N][N]) {
    int i, j;
    for (i = 0; i < N; i++)
        for (j = 0; j < N; j++) {
            if (j + 1 < N && A[i][j] == A[i][j + 1])
                return 0;
            if (i + 1 < N && A[i][j] == A[i + 1][j])
                return 0;
            if (i + 1 < N && j + 1 < N && A[i][j] == A[i + 1][j + 1])
                return 0;
            if (i + 1 < N && j > 0 && A[i][j] == A[i + 1][j - 1])
                return 0;
        }
    return 1;
}"""


def differ_fast(M):                                         # Python mirror of S_SRC
    n = len(M)
    for i in range(n):
        for j in range(n):
            for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1)):
                k, l = i + di, j + dj
                if 0 <= k < n and 0 <= l < n and M[i][j] == M[k][l]:
                    return 0
    return 1


assert differ_def(E1) == differ_fast(E1) == 1 and differ_def(E2) == differ_fast(E2) == 0
assert E2[0][1] == E2[1][0] == 33 and (1, 0) in nbrs(0, 1, 3, 3)
assert len(nbrs(1, 1, 3, 3)) == 8                           # the -5 of the first example has 8 neighbours
rng = random.Random(19)
for _ in range(4000):
    n = rng.randint(1, 4)
    M = [[rng.randint(0, 3) for _ in range(n)] for _ in range(n)]
    assert differ_fast(M) == differ_def(M)
# the trap: rows and columns only (no diagonals) says 1 on E2
no_diag = lambda M: int(all(M[i][j] != M[k][l] for i in range(3) for j in range(3) for k, l in ((i, j + 1), (i + 1, j))
                            if k < 3 and l < 3))
assert no_diag(E2) == 1
w_c.check("#define N 3\n" + S_SRC, "int a[N][N] = {{11, 10, 11}, {17, -5, 13}, {10, 11, 10}};"
          " int b[N][N] = {{11, 33, 11}, {33, 15, 13}, {10, 11, 10}};"
          ' printf("%d %d", neighbors_differ(a), neighbors_differ(b));', "1 0")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבדוק תא יחד עם השכנים שלו."),
    P("נלמד לא לחרוג מהמטריצה בקצוות, ונעבור על חלונות של שלוש על שלוש."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M06 · מטריצות</div><h1>שכנים וגבולות</h1>'
         '<p>לבדוק תא ושכניו בלי לחרוג, ולעבור על חלונות 3x3.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("לתא באמצע המטריצה יש שמונה שכנים: מעליו, מתחתיו, משני הצדדים, ובארבעת האלכסונים.",
      do=show("ig-h2-2") + [("show", f"ig-g{r}-{c}") for r, c in nbrs(2, 2)]),
    P("כל שכן רחוק לכל היותר צעד אחד בשורה, וצעד אחד בעמודה.", do=show("i-c1")),
    P("אבל לתא בפינה יש רק שלושה שכנים. השאר היו נופלים מחוץ למטריצה.",
      do=hide("ig-h2-2", *[f"ig-g{r}-{c}" for r, c in nbrs(2, 2)])
      + show("ig-h0-0", *[f"ig-g{r}-{c}" for r, c in nbrs(0, 0)])),
    P("ולתא על הקצה העליון, לא בפינה, יש חמישה.",
      do=hide("ig-h0-0", *[f"ig-g{r}-{c}" for r, c in nbrs(0, 0)])
      + show("ig-h0-2", *[f"ig-g{r}-{c}" for r, c in nbrs(0, 2)])),
    P("אז לפני שקוראים שכן, חייבים לבדוק שהוא בכלל קיים. אחרת קוראים מחוץ למטריצה.", do=show("i-c2"), hold=0.5),
], stage=wm.grid("ig", G, cell=96, size=38),
   panel=st.card("i-c1", "rule", "🔑 שכן: הפרש של עד 1 בשורה ועד 1 בעמודה")
         + st.card("i-c2", "trap", "⚠️ בקצה חלק מהשכנים לא קיימים: בודקים לפני שקוראים"))

ex1 = Scene("ex1", "דוגמה: לספור שכנים", [
    P(f"נספור את השכנים של תא בשורה {m('i')} ועמודה {m('j')}. שתי לולאות קטנות עוברות על כל הצעדים.",
      do=show("e1", "e1-m1", "e1-m2"),
      say="נספור את השכנים של תא בשורה אַיי ועמודה גֵ'יי. שתי לולאות קטנות עוברות על כל הצעדים."),
    P(f"{m('di')} ו-{m('dj')} רצים על מינוס אחת, אפס ואחת: תשעה זוגות, כולל התא עצמו.",
      say="דִי אַיי, ודִי גֵ'יי, רצים על מינוס אחת, אפס ואחת: תשעה זוגות, כולל התא עצמו."),
    P("התנאי הראשון מדלג על התא עצמו: הזוג אפס ואפס.", do=hide("e1-m1", "e1-m2") + show("e1-m4")),
    P(f"והשאר בודקים שהשורה {m('r')} והעמודה {m('c')} של השכן בתוך הגבולות.", do=show("e1-m5"),
      say="והשאר בודקים שהשורה אָר והעמודה סִי של השכן בתוך הגבולות."),
    P("בפינה העליונה השמאלית, כל צעד עם מינוס אחת נופל החוצה. נשארים שלושה.",
      do=hide("e1-m4", "e1-m5") + show("eg-h0-0", *[f"eg-g{r}-{c}" for r, c in nbrs(0, 0)], "e1-c1")),
    P("בתא על הקצה העליון, רק השורה שמעליו חסרה. נשארים חמישה.",
      do=hide("eg-h0-0", *[f"eg-g{r}-{c}" for r, c in nbrs(0, 0)])
      + show("eg-h0-2", *[f"eg-g{r}-{c}" for r, c in nbrs(0, 2)])),
    P("ובתא הפנימי כל השמונה בפנים. שלושה, חמישה ושמונה: הקוד נותן בדיוק את זה.",
      do=hide("eg-h0-2", *[f"eg-g{r}-{c}" for r, c in nbrs(0, 2)])
      + show("eg-h2-2", *[f"eg-g{r}-{c}" for r, c in nbrs(2, 2)]), hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("e1", CNT_SRC, size=24, hidden=True) + wm.grid("eg", G, cell=62, size=28)
         + '</div>',
   panel=st.card("e1-c1", "ex", "פינה: 3, קצה: 5, פנים: 8"))

ex2 = Scene("ex2", "חלונות 3x3", [
    P("עכשיו חלון: ריבוע של שלוש על שלוש תאים בתוך המטריצה. מזהים אותו לפי הפינה השמאלית העליונה שלו.",
      do=show("wg-w0-0", "wg-h0-0")),
    P("החלון תופס עוד שתי שורות למטה, ועוד שתי עמודות ימינה.", do=show("w-c1")),
    P("אז הפינה יכולה לזוז ימינה עד עמודה שתיים. בעמודה שלוש, החלון כבר יוצא מהמטריצה.",
      do=hide("wg-w0-0", "wg-h0-0") + show("wg-w0-2", "wg-h0-2")),
    P("ולמטה עד שורה אחת. כאן יש רק ארבע שורות.", do=hide("wg-w0-2", "wg-h0-2") + show("wg-w1-2", "wg-h1-2")),
    P("שתי שורות אפשריות לפינה, כפול שלוש עמודות: שישה חלונות.", do=show("w-c2")),
    P("והכלל: הפינה צריכה לקיים, שהשורה ועוד שתיים, והעמודה ועוד שתיים, עדיין בתוך המטריצה.", do=show("w-c3"),
      hold=0.5),
], stage=wm.grid("wg", G, cell=92, size=36, windows=CORNERS),
   panel=st.card("w-c1", "rule", "🔑 חלון מזוהה לפי הפינה השמאלית העליונה")
         + st.card("w-c2", "ex", f"פינות: שורה 0 עד 1, עמודה 0 עד 2: {m('2 * 3 = 6')}")
         + st.card("w-c3", "rule", f"🔑 {m('r + 2 < R')} וגם {m('c + 2 < C')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. שני תאים הם שכנים, אם ההפרש ביניהם הוא לכל היותר אחד בשורה ובעמודה.", do=show("xa")),
    P("צריך לכתוב פונקציה יעילה, שמחזירה אחת אם כל שני שכנים שונים זה מזה, ואפס אחרת.", hold=0.3),
    P("בדוגמה הראשונה, למינוס חמש באמצע יש שמונה שכנים, וכולם שונים ממנו.",
      do=show("xa-h1-1", *[f"xa-g{r}-{c}" for r, c in nbrs(1, 1, 3, 3)])),
    P("שימו לב: אחת עשרה מופיע כמה פעמים, אבל אף פעם לא בשני תאים שכנים. לכן התשובה אחת.",
      do=hide("xa-h1-1", *[f"xa-g{r}-{c}" for r, c in nbrs(1, 1, 3, 3)]) + show("x-c1")),
    P("בדוגמה השנייה, שלושים ושלוש מופיע בשורה אפס עמודה אחת, ובשורה אחת עמודה אפס.",
      do=show("xb", "xb-x0-1", "xb-x1-0")),
    P("הם לא באותה שורה ולא באותה עמודה, אבל הם שכנים באלכסון. לכן התשובה אפס.", do=show("x-c2"), hold=0.3),
    P("מי שבודק רק שורות ועמודות, יחזיר כאן אחת. זו המלכודת הראשונה.", do=show("x-c3"), hold=0.5),
], stage='<div style="display:flex;gap:70px;align-items:center">' + wm.grid("xa", E1, cell=92, size=34, hidden=True)
         + wm.grid("xb", E2, cell=92, size=34, hidden=True) + '</div>',
   panel=w_c.stem(Q["id"], "החזירו 1 אם כל שני תאים שכנים שונים זה מזה, ו-0 אחרת. פונקציה יעילה.")
         + st.card("x-c1", "ex", "דוגמה ראשונה: 1")
         + st.card("x-c2", "ex", "דוגמה שנייה: 0, שני ה-33 שכנים באלכסון")
         + st.card("x-c3", "trap", "⚠️ לשכוח את האלכסונים: מחזירים 1 בטעות"))

exam2 = Scene("exam2", "הפתרון היעיל", [
    P("הדרך הישירה: לכל תא, להשוות אותו לכל שמונת השכנים. זה עובד, אבל כל זוג נבדק פעמיים.", do=show("s")),
    P("הרעיון היעיל: כל תא משווים רק לארבעה שכנים קדימה. מימין, מלמטה, ושני האלכסונים שלמטה.",
      do=show("pg-h1-1", "pg-g1-2", "pg-g2-1", "pg-g2-2", "pg-g2-0")),
    P("השכנים שמעליו ומשמאלו כבר השוו אליו, כשעברנו עליהם קודם. כך כל זוג נבדק פעם אחת בדיוק.",
      do=show("p-c1")),
    P("בקוד: ארבעה תנאים, אחד לכל כיוון. שכן אחד שווה, ומחזירים אפס מיד.",
      do=show("s-m4", "s-m6", "s-m8", "s-m10")),
    P(f"ובכל תנאי, הבדיקה שהשכן קיים באה **לפני** הקריאה שלו. למשל {m('j > 0')} לפני העמודה {m('j - 1')}.",
      do=hide("s-m4", "s-m6", "s-m8") + show("p-c2"),
      say="ובכל תנאי, הבדיקה שהשכן קיים באה לפני הקריאה שלו. למשל גֵ'יי גדול מאפס, לפני העמודה גֵ'יי פחות אחת."),
    P("והגם עוצר ברגע שהצד השמאלי שקרי, ולכן בקצה לא קוראים מחוץ למטריצה.", hold=0.3),
    P("ארבע השוואות לכל תא, כלומר זמן מסדר גודל של מספר התאים. אי אפשר פחות, כי צריך לקרוא כל תא.",
      do=hide("s-m10") + show("p-c3"), hold=0.6),
], stage=w_c.code("s", S_SRC, size=23, hidden=True),
   panel=wm.grid("pg", [["", "", ""], ["", "•", ""], ["", "", ""]], cell=70, size=30, labels=False)
         + st.card("p-c1", "rule", "🔑 ימין, למטה, ושני האלכסונים למטה: כל זוג פעם אחת")
         + st.card("p-c2", "rule", f"🔑 קודם הגבול, אחר כך הקריאה: {m('j > 0 && ...')}")
         + st.card("p-c3", "ex", "עד 4 השוואות לכל תא: O(N²)"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לתא פנימי יש שמונה שכנים, ובקצוות ובפינות פחות.", do=show("r-1")),
    P("לפני שקוראים שכן, בודקים שהוא בתוך המטריצה, ומשתמשים בגם כדי שהבדיקה תבוא קודם.", do=show("r-2")),
    P("חלון של שלוש על שלוש מזוהה לפי הפינה שלו, והפינה עוצרת שני צעדים לפני הסוף.", do=show("r-3")),
    P("וכדי לבדוק כל זוג פעם אחת, משווים רק קדימה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wm.grid("rc", G, cell=92, size=36, windows=[(1, 2)]).replace('mx-win h', 'mx-win'),
   panel=st.card("r-1", "rule", "🔑 פנים: 8 שכנים, קצה: 5, פינה: 3")
         + st.card("r-2", "trap", "⚠️ קודם בודקים גבול, אחר כך קוראים")
         + st.card("r-3", "ex", f"חלון 3x3: {m('r + 2 < R')}, {m('c + 2 < C')}")
         + st.card("r-4", "rule", "🔑 ימין, למטה ושני אלכסונים למטה: כל זוג פעם אחת"))

SCENES = [title, idea, ex1, ex2, exam, exam2, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M06", "matrices", "שכנים וגבולות", SCENES, bank={"19A-B-Q6": None})
