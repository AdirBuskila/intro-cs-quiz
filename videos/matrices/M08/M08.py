# -*- coding: utf-8 -*-
"""M08 · מבחן גמר: מטריצות — boss walkthrough (build: tools/video/vid.py M08).

Source: courses/matrices/C08.js (boss: real exam questions on matrices). Exam anchors: 25A-B-Q4 (count the 3x3
sub-squares that are all 1 in an N x N binary matrix, O(N*N)), an open question (bank key None) that no guided quiz
uses, and one original "בסגנון מבחן" question (saddle points: a cell that is the minimum of its row and the maximum of
its column, counted in O(R*C) with rowMin / colMax arrays).
Avoided on purpose: the boss quiz items 22A-B-Q1a/b (row / column sum vs the diagonal), 20A-A-Q5a/b (Sudoku 3x3
windows with a count array: the all-ones check here has no count array and no Sudoku rule), 25A-A-Q4 (perfect
symmetry); and every level quiz of the course.
25A-B-Q4: the printed 6x6 example (bank context 25A-B-c4) has the all-ones squares with corners (1,0), (1,1), (1,2),
(3,3): 4, as the question says. The solution shown is the bank's solver solution with the comments dropped.
Saddle example (own): {{4,7,4,9},{2,8,1,6},{5,9,5,7}}: row minima 4 1 5, column maxima 5 9 5 9: saddles (2,0), (2,2).
Every value is computed by a Python mirror and, where a C compiler exists, by running the exact code with clang.
"""
import random
from vid import P, Scene, Video, show, hide, BANK, _bank
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- 25A-B-Q4 (verified)
Q = BANK["25A-B-Q4"]
CTX = _bank["contexts"][Q["contextId"]]["code"]
assert "number_squares" in Q["question"] and "`4`" in Q["question"] and "i + 2 < N" in Q["solution"]
IMG = [[0, 0, 1, 0, 1, 1], [1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 0], [1, 1, 1, 1, 1, 1], [1, 1, 0, 1, 1, 1],
       [1, 1, 1, 1, 1, 1]]
assert CTX.replace(" ", "").count("{1,1,1,1,1,1}") == 3 and "{0,0,1,0,1,1}" in CTX.replace(" ", "")
for k, row in enumerate(IMG):
    assert "{" + ",".join(map(str, row)) + "}" in CTX.replace(" ", ""), k
N = 6


def squares(M):
    n = len(M)
    return [(i, j) for i in range(n) if i + 2 < n for j in range(n) if j + 2 < n
            if all(M[a][b] for a in range(i, i + 3) for b in range(j, j + 3))]


SQ = squares(IMG)
assert SQ == [(1, 0), (1, 1), (1, 2), (3, 3)]
CORN = [(i, j) for i in range(4) for j in range(4)]
assert len(CORN) == 16
BAD = {(i, j): next((a, b) for a in range(i, i + 3) for b in range(j, j + 3) if IMG[a][b] == 0)
       for i, j in CORN if (i, j) not in SQ}
S_SRC = """int number_squares(int matrix[N][N]) {
    int i, j, a, b, all_ones, count = 0;
    for (i = 0; i + 2 < N; i++)
        for (j = 0; j + 2 < N; j++) {
            all_ones = 1;
            for (a = i; a < i + 3; a++)
                for (b = j; b < j + 3; b++)
                    if (matrix[a][b] == 0)
                        all_ones = 0;
            count += all_ones;
        }
    return count;
}"""
IDECL = "int image[N][N] = {" + ",".join("{" + ",".join(map(str, r)) + "}" for r in IMG) + "};"
w_c.check("#define N 6\n" + S_SRC, IDECL + ' printf("%d", number_squares(image));', "4")
rng = random.Random(25)
if w_c.CC:
    cases = [[[int(rng.random() < 0.8) for _ in range(6)] for _ in range(6)] for _ in range(150)]
    body = ("int t[150][N][N] = {" + ",".join("{" + ",".join("{" + ",".join(map(str, r)) + "}" for r in M) + "}"
                                             for M in cases) + '}; for (int k = 0; k < 150; k++) printf("%d,", number_squares(t[k]));')
    assert w_c.run(w_c.main_of("#define N 6\n" + S_SRC, body)) == "".join(f"{len(squares(M))}," for M in cases)
# trap: all_ones set once, before the loops (a bad square spoils every later one)
spoiled = 0
flag = 1
for i, j in CORN:
    if any(IMG[a][b] == 0 for a in range(i, i + 3) for b in range(j, j + 3)):
        flag = 0
    spoiled += flag
assert spoiled == 0                                          # corner (0,0) already has a 0: the count stays 0

# ---------------------------------------------------------------- saddle points (original)
D = [[4, 7, 4, 9], [2, 8, 1, 6], [5, 9, 5, 7]]
RMIN = [min(r) for r in D]
CMAX = [max(D[i][j] for i in range(3)) for j in range(4)]
assert RMIN == [4, 1, 5] and CMAX == [5, 9, 5, 9]
SAD = [(i, j) for i in range(3) for j in range(4) if D[i][j] == RMIN[i] == CMAX[j]]
assert SAD == [(2, 0), (2, 2)]
D_SRC = """int saddles(int a[R][C]) {
    int rowMin[R], colMax[C], i, j, cnt = 0;
    for (i = 0; i < R; i++) rowMin[i] = a[i][0];
    for (j = 0; j < C; j++) colMax[j] = a[0][j];
    for (i = 0; i < R; i++)
        for (j = 0; j < C; j++) {
            if (a[i][j] < rowMin[i]) rowMin[i] = a[i][j];
            if (a[i][j] > colMax[j]) colMax[j] = a[i][j];
        }
    for (i = 0; i < R; i++)
        for (j = 0; j < C; j++)
            if (a[i][j] == rowMin[i] && a[i][j] == colMax[j])
                cnt++;
    return cnt;
}"""
w_c.check("#define R 3\n#define C 4\n" + D_SRC, "int d[R][C] = {{4, 7, 4, 9}, {2, 8, 1, 6}, {5, 9, 5, 7}};"
          ' printf("%d", saddles(d));', "2")
if w_c.CC:
    cases = [[[rng.randint(0, 3) for _ in range(4)] for _ in range(3)] for _ in range(200)]
    ref = lambda M: sum(1 for i in range(3) for j in range(4)
                        if M[i][j] == min(M[i]) and M[i][j] == max(M[k][j] for k in range(3)))
    body = ("int t[200][R][C] = {" + ",".join("{" + ",".join("{" + ",".join(map(str, r)) + "}" for r in M) + "}"
                                             for M in cases) + '}; for (int k = 0; k < 200; k++) printf("%d,", saddles(t[k]));')
    assert w_c.run(w_c.main_of("#define R 3\n#define C 4\n" + D_SRC, body)) == "".join(f"{ref(M)}," for M in cases)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון הגמר של מטריצות. נפתור יחד שתי שאלות במלואן."),
    P("שאלה אמיתית ממבחן על ריבועים של שלוש על שלוש, ושאלה בסגנון מבחן על נקודות אוכף."),
    P("בכל אחת נשאל: מה קבוע, מה זז, ועד איפה כל לולאה רצה.", hold=0.4),
], stage='<div class="kicker">M08 · מטריצות</div><h1>מבחן גמר: מטריצות</h1>'
         '<p>שאלות מטריצות מהמבחנים, צעד אחרי צעד.</p>', layout="title")

q1 = Scene("q1", "שאלה 1: ריבועים של אחדות", [
    P("שאלה ממבחן. המטריצה מכילה רק אפסים ואחדות. כמה ריבועים של שלוש על שלוש מלאים כולם באחדות?",
      do=show("ig")),
    P("בדוגמה מהשאלה, התשובה היא ארבע. נמצא אותם.", hold=0.3),
    P("כמו בכל חלון, מזהים ריבוע לפי הפינה השמאלית העליונה שלו.", do=show("ig-w1-0", "ig-h1-0")),
    P("הפינה צריכה להשאיר מקום לעוד שתי שורות ושתי עמודות, אז היא רצה מאפס עד שלוש.", do=show("q1-c1")),
    P("ארבע אפשרויות לשורה, כפול ארבע לעמודה: שש עשרה פינות לבדוק.", hold=0.3),
    P("הריבוע שמתחיל בשורה אחת ועמודה אפס, מלא אחדות. וגם שני השכנים שלו מימין.",
      do=show("ig-w1-1", "ig-w1-2", "ig-h1-1", "ig-h1-2")),
    P("ובשורה שלוש, עמודה שלוש, יש עוד אחד, בפינה הימנית התחתונה.", do=show("ig-w3-3", "ig-h3-3")),
    P("כל שאר הפינות נופלות, כי בריבוע שלהן יש לפחות אפס אחד.",
      do=show(*sorted({f"ig-x{a}-{b}" for a, b in BAD.values()}), "q1-c2"), hold=0.5),
], stage=wm.grid("ig", IMG, cell=88, size=34, windows=CORN, hidden=True),
   panel=w_c.stem(Q["id"], f"כמה תת-מערכים 3x3 מלאים ב-1? {m('number_squares')}, בזמן {m('N*N')}.")
         + st.card("q1-c1", "rule", f"🔑 פינה: {m('i + 2 < N')} וגם {m('j + 2 < N')}")
         + st.card("q1-c2", "ex", "4 ריבועים: הפינות (1,0), (1,1), (1,2), (3,3)"))

q1b = Scene("q1b", "שאלה 1: הקוד", [
    P("בקוד: שתי לולאות חיצוניות על הפינה, עד שהפינה ועוד שתיים מגיעה לקצה.", do=show("s", "s-m2", "s-m3")),
    P(f"לכל פינה מניחים שהריבוע טוב: {m('all_ones')} שווה אחת.", do=hide("s-m2", "s-m3") + show("s-m4"),
      say="לכל פינה מניחים שהריבוע טוב: אוֹל וואנְס שווה אחת."),
    P("שתי לולאות פנימיות עוברות על תשעת התאים. אפס אחד מספיק, והריבוע נפסל.",
      do=hide("s-m4") + show("s-m5", "s-m6", "s-m7", "s-m8")),
    P("ובסוף מוסיפים למונה אחת או אפס.", do=hide("s-m5", "s-m6", "s-m7", "s-m8") + show("s-m9")),
    P("הזמן: פחות מ-N בריבוע פינות, ולכל אחת תשע בדיקות. אז זה N בריבוע, כמו שנדרש.",
      say="הזמן: פחות מאֶן בריבוע פינות, ולכל אחת תשע בדיקות קבועות. אז זה אֶן בריבוע, כמו שנדרש.", do=show("b-c1"),
      hold=0.3),
    P(f"המלכודת: לאפס את {m('all_ones')} פעם אחת, לפני הלולאות. כאן כבר בפינה הראשונה יש אפס.",
      do=hide("s-m9") + show("s-x4", "b-c2"),
      say="המלכודת: לקבוע את אוֹל וואנְס פעם אחת, לפני הלולאות. כאן כבר בפינה הראשונה יש אפס."),
    P("הדגל נשאר אפס לתמיד, וכל ריבוע טוב אחר כך לא נספר. הפונקציה הייתה מחזירה אפס במקום ארבע.", hold=0.3),
    P("ועוד מלכודת: לבדוק רק את הפינה, או רק את האמצע. צריך את כל תשעת התאים.", do=show("b-c3"), hold=0.6),
], stage=w_c.code("s", S_SRC, size=27, hidden=True),
   panel=st.card("b-c1", "ex", "פינות × 9 בדיקות: O(N²)")
         + st.card("b-c2", "trap", f"⚠️ {m('all_ones = 1')} מחוץ ללולאות: מחזירים 0")
         + st.card("b-c3", "trap", "⚠️ בודקים את כל 9 התאים, לא רק פינה"))

q2 = Scene("q2", "שאלה 2: נקודות אוכף", [
    P("שאלה בסגנון מבחן. נקודת אוכף היא תא שהוא הקטן ביותר בשורה שלו, והגדול ביותר בעמודה שלו.",
      do=show("dg")),
    P("כתבו פונקציה יעילה, שסופרת כמה נקודות אוכף יש במטריצה.", hold=0.3),
    P("הדרך הישירה: לכל תא, לעבור על כל השורה שלו ועל כל העמודה שלו. זה יקר: כל תא נקרא שוב ושוב.",
      do=show("q2-c1")),
    P("הרעיון היעיל: מחשבים פעם אחת את המינימום של כל שורה. כאן: ארבע, אחת וחמש.",
      do=show("dg-rs0", "dg-rs1", "dg-rs2")),
    P("ואת המקסימום של כל עמודה: חמש, תשע, חמש ותשע.", do=show("dg-cs0", "dg-cs1", "dg-cs2", "dg-cs3")),
    P("עכשיו כל תא נבדק בשתי השוואות: האם הוא שווה למינימום של השורה, וגם למקסימום של העמודה.", hold=0.3),
    P("בשורה האחרונה, החמש בעמודה אפס עונה על שני התנאים. וגם החמש בעמודה שתיים.",
      do=show("dg-g2-0", "dg-g2-2", "q2-c2")),
    P("שימו לב: יש שתי נקודות, כי המינימום מופיע פעמיים בשורה. לכן משווים בשוויון, ולא מחפשים מקום אחד.",
      hold=0.5),
], stage=wm.grid("dg", D, cell=96, size=38, rsum=["min 4", "min 1", "min 5"], csum=["5", "9", "5", "9"], note_w=170,
                 hidden=True),
   panel=w_c.stem(None, "נקודת אוכף: הקטן בשורה והגדול בעמודה. כתבו פונקציה יעילה שסופרת אותן.")
         + st.card("q2-c1", "trap", "⚠️ לכל תא לסרוק שורה ועמודה: זמן מיותר")
         + st.card("q2-c2", "ex", "שתי נקודות אוכף: שתי החמישיות בשורה 2"))

q2b = Scene("q2b", "שאלה 2: הקוד", [
    P(f"בקוד שני מערכי עזר: {m('rowMin')} לכל שורה, ו-{m('colMax')} לכל עמודה.", do=show("d", "d-m1"),
      say="בקוד שני מערכי עזר: רוֹאוּ מִין לכל שורה, וקוֹל מַקְס לכל עמודה."),
    P("מאתחלים אותם בתאים אמיתיים: העמודה הראשונה והשורה הראשונה.", do=hide("d-m1") + show("d-m2", "d-m3")),
    P("מעבר אחד על כל התאים מעדכן את שניהם יחד.", do=hide("d-m2", "d-m3") + show("d-m6", "d-m7")),
    P("ומעבר שני סופר את התאים ששווים לשניהם.", do=hide("d-m6", "d-m7") + show("d-m11", "d-m12")),
    P("שני מעברים על המטריצה, כל אחד בזמן של מספר התאים. אז הזמן לינארי במספר התאים.", do=show("e-c1"), hold=0.3),
    P(f"המלכודת: לאתחל את המינימום באפס. אז {m('rowMin')} של שורה בלי אפס יישאר אפס, ערך שלא נמצא בה.",
      do=hide("d-m11", "d-m12") + show("d-x2", "e-c2"),
      say="המלכודת: לאתחל את המינימום באפס. אז המינימום של שורה בלי אפס יישאר אפס, ערך שלא נמצא בה."),
    P("ושימו לב לגדלים: המינימום הוא לפי שורה, אז המערך באורך מספר השורות, והמקסימום באורך מספר העמודות.",
      do=show("e-c3"), hold=0.6),
], stage=w_c.code("d", D_SRC, size=23, hidden=True),
   panel=st.card("e-c1", "ex", "שני מעברים: O(R·C)")
         + st.card("e-c2", "trap", "⚠️ מינימום מתחיל מתא אמיתי, לא מאפס")
         + st.card("e-c3", "rule", f"🔑 {m('rowMin[R]')}, {m('colMax[C]')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הקורס: לפני שכותבים קוד, שואלים מה קבוע ומה זז.", do=show("r-1")),
    P("חלונות וריבועים מזהים לפי הפינה, והפינה עוצרת לפני שהחלון יוצא מהמטריצה.", do=show("r-2")),
    P("דגל או מונה מאפסים בדיוק במקום שבו מתחילה בדיקה חדשה.", do=show("r-3")),
    P("ומה שמחשבים שוב ושוב, שומרים פעם אחת במערך עזר. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage=wm.grid("rc", IMG, cell=84, size=32, windows=SQ).replace('mx-win h', 'mx-win'),
   panel=st.card("r-1", "rule", "🔑 מה קבוע, מה זז, ועד איפה כל לולאה רצה")
         + st.card("r-2", "rule", f"🔑 פינת חלון: {m('i + 2 < N')}")
         + st.card("r-3", "trap", "⚠️ דגל ומונה מאפסים בתחילת כל בדיקה")
         + st.card("r-4", "ex", "מינימום ומקסימום: מערכי עזר, מעבר אחד"))

SCENES = [title, q1, q1b, q2, q2b, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M08", "matrices", "מבחן גמר: מטריצות", SCENES, bank={"25A-B-Q4": None})
