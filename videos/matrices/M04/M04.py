# -*- coding: utf-8 -*-
"""M04 · האלכסון הראשי והמשני — video script (build: tools/video/vid.py M04).

Source: courses/matrices/C04.js (goal: reach the main and the secondary diagonal with one loop, and tell from the
condition whether a cell is on a diagonal). Exam anchor: 19A-A-Q6 ("כמעט ריבוע קסם": every row, column and both
diagonals have the same sum, in O(N^2)), an open question (bank key None) that no guided quiz uses.
Avoided on purpose: every quiz item of the course. C04: the 4x4 e = {{2,0,5,1},{3,4,1,7},{6,2,9,0},{8,1,3,5}} and its
sums 20 / 12. Boss 22A-B-Q1a/b (row / column sum without the diagonal cell) is a different question and is not shown.
Worked examples (own): a = {{3,8,1,6},{5,2,9,4},{7,0,6,1},{2,5,3,8}}: main diagonal 19, secondary 17;
3x3 b = {{4,1,7},{2,5,3},{9,6,8}}: the X of both diagonals sums to 33 (17 + 21 - 5, the middle cell once).
Exam: the printed example (all sums 45) and a Latin square {{1,2,3},{2,3,1},{3,1,2}} whose rows, columns and main
diagonal sum to 6 but whose secondary diagonal sums to 9 (a check that skips that diagonal returns 1 by mistake).
The solution shown is a compact O(N^2) version of the official one (one loop over i sums row i and column i).
Every value is computed by a Python mirror and, where a C compiler exists, by running the exact code with clang.
"""
import random
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- data (verified)
A = [[3, 8, 1, 6], [5, 2, 9, 4], [7, 0, 6, 1], [2, 5, 3, 8]]
N = 4
D1 = [A[i][i] for i in range(N)]
D2 = [A[i][N - 1 - i] for i in range(N)]
assert D1 == [3, 2, 6, 8] and sum(D1) == 19 and D2 == [6, 9, 0, 2] and sum(D2) == 17
assert all(i + j == N - 1 for i in range(N) for j in range(N) if j == N - 1 - i)
DECL = "int a[N][N] = {{3, 8, 1, 6}, {5, 2, 9, 4}, {7, 0, 6, 1}, {2, 5, 3, 8}};"
D_SRC = """int d1 = 0, d2 = 0;
for (int i = 0; i < N; i++) {
    d1 += a[i][i];
    d2 += a[i][N - 1 - i];
}"""
w_c.check("#define N 4\n", DECL + D_SRC + ' printf("%d %d", d1, d2);', "19 17")
assert N - 0 == 4                                          # a[0][N - 0] is column 4: outside a 4-column matrix

B = [[4, 1, 7], [2, 5, 3], [9, 6, 8]]
NB = 3
XCELLS = {(i, i) for i in range(NB)} | {(i, NB - 1 - i) for i in range(NB)}
assert len(XCELLS) == 2 * NB - 1 == 5
S1, S2 = sum(B[i][i] for i in range(NB)), sum(B[i][NB - 1 - i] for i in range(NB))
assert (S1, S2) == (17, 21) and sum(B[i][j] for i, j in XCELLS) == 33 == S1 + S2 - B[1][1]
X_SRC = """int s = 0;
for (int i = 0; i < N; i++) {
    s += b[i][i];
    if (i != N - 1 - i)
        s += b[i][N - 1 - i];
}"""
w_c.check("#define N 3\n", "int b[N][N] = {{4, 1, 7}, {2, 5, 3}, {9, 6, 8}};" + X_SRC + ' printf("%d", s);', "33")

# exam 19A-A-Q6
Q = BANK["19A-A-Q6"]
assert "כמעט ריבוע קסם" in Q["question"] and "12 19 14" in Q["question"] and "A[i][N-i-1]" in Q["solution"]
EX = [[12, 19, 14], [17, 15, 13], [16, 11, 18]]


def sums(M):
    n = len(M)
    return ([sum(r) for r in M], [sum(M[i][j] for i in range(n)) for j in range(n)],
            sum(M[i][i] for i in range(n)), sum(M[i][n - 1 - i] for i in range(n)))


def magic(M):
    rs, cs, d1, d2 = sums(M)
    return int(len(set(rs + cs + [d1, d2])) == 1)


assert sums(EX) == ([45, 45, 45], [45, 45, 45], 45, 45) and magic(EX) == 1
LAT = [[1, 2, 3], [2, 3, 1], [3, 1, 2]]
assert sums(LAT) == ([6, 6, 6], [6, 6, 6], 6, 9) and magic(LAT) == 0
S_SRC = """int CheckMagic(int A[N][N]) {
    int i, j, sum = 0, d1 = 0, d2 = 0;
    for (j = 0; j < N; j++)
        sum += A[0][j];
    for (i = 0; i < N; i++) {
        int row = 0, col = 0;
        for (j = 0; j < N; j++) {
            row += A[i][j];
            col += A[j][i];
        }
        if (row != sum || col != sum)
            return 0;
        d1 += A[i][i];
        d2 += A[i][N - 1 - i];
    }
    return d1 == sum && d2 == sum;
}"""


def check_magic(M):                                         # Python mirror of S_SRC
    n = len(M)
    s = sum(M[0])
    d1 = d2 = 0
    for i in range(n):
        if sum(M[i]) != s or sum(M[j][i] for j in range(n)) != s:
            return 0
        d1 += M[i][i]
        d2 += M[i][n - 1 - i]
    return int(d1 == s and d2 == s)


rng = random.Random(6)
for _ in range(3000):                                       # the mirror agrees with the definition
    n = rng.randint(1, 4)
    M = [[rng.randint(0, 2) for _ in range(n)] for _ in range(n)]
    assert check_magic(M) == magic(M)
assert check_magic(EX) == 1 and check_magic(LAT) == 0
w_c.check("#define N 3\n" + S_SRC, "int e[N][N] = {{12, 19, 14}, {17, 15, 13}, {16, 11, 18}};"
          " int l[N][N] = {{1, 2, 3}, {2, 3, 1}, {3, 1, 2}};"
          ' printf("%d %d", CheckMagic(e), CheckMagic(l));', "1 0")
if w_c.CC:                                                  # the same 3000 random cases through clang
    rng = random.Random(9)
    cases = [[[rng.randint(0, 2) for _ in range(3)] for _ in range(3)] for _ in range(300)]
    body = "int t[300][N][N] = {" + ",".join("{" + ",".join("{" + ",".join(map(str, r)) + "}" for r in M) + "}"
                                            for M in cases) + "}; for (int k = 0; k < 300; k++) printf(\"%d\", CheckMagic(t[k]));"
    assert w_c.run(w_c.main_of("#define N 3\n" + S_SRC, body)) == "".join(str(magic(M)) for M in cases)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את שני האלכסונים של מטריצה ריבועית."),
    P("נגיע לכל אחד מהם בלולאה אחת, ונזהה לפי תנאי אם תא נמצא על אלכסון."),
    P("ובסוף נפתור שאלה אמיתית ממבחן: כמעט ריבוע קסם.", hold=0.4),
], stage='<div class="kicker">M04 · מטריצות</div><h1>האלכסון הראשי והמשני</h1>'
         '<p>לגשת לאלכסונים בלולאה אחת, ולזהות לפי התנאי אם תא על אלכסון.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("במטריצה ריבועית, ארבע על ארבע, יש שני אלכסונים.", do=show("ig")),
    P("**האלכסון הראשי** יורד מהפינה השמאלית העליונה לפינה הימנית התחתונה.", do=show("ig-D0")),
    P(f"בכל התאים שלו, מספר השורה שווה למספר העמודה: {m('i == j')}. אפס אפס, אחת אחת, וכן הלאה.",
      do=show("i-c1"), say="בכל התאים שלו, מספר השורה שווה למספר העמודה: אַיי שווה לגֵ'יי. אפס אפס, אחת אחת, וכן הלאה."),
    P("**האלכסון המשני** יורד מהפינה הימנית העליונה לפינה השמאלית התחתונה.", do=show("ig-D1")),
    P("כאן השורה עולה כשהעמודה יורדת, ולכן הסכום שלהן קבוע: שלוש, כלומר הגודל פחות אחת.", do=show("i-c2")),
    P(f"אפס ושלוש, אחת ושתיים, שתיים ואחת, שלוש ואפס. בשורה {m('i')}, העמודה היא {m('N - 1 - i')}.",
      do=show("i-c3"), hold=0.5,
      say="אפס ושלוש, אחת ושתיים, שתיים ואחת, שלוש ואפס. בשורה אַיי, העמודה היא אֶן פחות אחת פחות אַיי."),
], stage=wm.grid("ig", A, cell=104, size=42, diag=True, hidden=True),
   panel=st.card("i-c1", "rule", f"🔑 ראשי: {m('i == j')}")
         + st.card("i-c2", "rule", f"🔑 משני: {m('i + j == N - 1')}")
         + st.card("i-c3", "ex", f"בשורה {m('i')}: ראשי {m('a[i][i]')}, משני {m('a[i][N-1-i]')}"))

ex1 = Scene("ex1", "דוגמה: לולאה אחת", [
    P("כדי לסכום את האלכסונים לא צריך שתי לולאות: יש רק תא אחד בכל שורה, אז מספיקה לולאה אחת.", do=show("e1")),
    P(f"בראשי לוקחים את {m('a[i][i]')}: שלוש, שתיים, שש ושמונה. הסכום תשע עשרה.",
      do=show("e1-m2", "eg-D0", "e1-c1"), say="בראשי לוקחים את אֵיי של אַיי, אַיי: שלוש, שתיים, שש ושמונה. הסכום תשע עשרה."),
    P(f"במשני לוקחים את {m('a[i][N - 1 - i]')}: שש, תשע, אפס ושתיים. הסכום שבע עשרה.",
      do=hide("e1-m2") + show("e1-m3", "eg-D1", "e1-c2"),
      say="במשני לוקחים את אֵיי של אַיי, ואֶן פחות אחת פחות אַיי: שש, תשע, אפס ושתיים. הסכום שבע עשרה."),
    P(f"והמלכודת: לכתוב {m('N - i')} בלי להחסיר אחת. כש-{m('i')} שווה אפס, זו עמודה ארבע.",
      do=hide("e1-m3") + show("e1-x3", "e1-c3"),
      say="והמלכודת: לכתוב אֶן פחות אַיי, בלי להחסיר אחת. כשאַיי שווה אפס, זו עמודה ארבע."),
    P("אבל העמודות כאן הן אפס עד שלוש. עמודה ארבע לא קיימת, והקריאה חורגת מהמטריצה.", hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("e1", D_SRC, size=28, hidden=True)
         + wm.grid("eg", A, cell=74, size=32, diag=True) + '</div>',
   panel=st.card("e1-c1", "ex", f"ראשי: {m('3 + 2 + 6 + 8 = 19')}")
         + st.card("e1-c2", "ex", f"משני: {m('6 + 9 + 0 + 2 = 17')}")
         + st.card("e1-c3", "trap", f"⚠️ {m('a[0][N - 0]')} היא עמודה 4: מחוץ למטריצה"))

ex2 = Scene("ex2", "התא האמצעי", [
    P("עכשיו מטריצה בגודל אי-זוגי, שלוש על שלוש. רוצים את הסכום של כל התאים שעל איקס, על אחד האלכסונים.",
      do=show("e2g", "e2g-D0", "e2g-D1"),
      say="עכשיו מטריצה בגודל אי-זוגי, שלוש על שלוש. רוצים את הסכום של כל התאים שעל אחד האלכסונים, בצורת איקס."),
    P("הראשי נותן שבע עשרה, והמשני עשרים ואחת. אז שלושים ושמונה?", do=show("e2-c1")),
    P("לא. שני האלכסונים נפגשים בתא האמצעי, חמש, וחיברנו אותו פעמיים.", do=show("e2g-x1-1")),
    P("באיקס יש רק חמישה תאים, ולכן הסכום הוא שלושים ושלוש.", do=show("e2-c2"), hold=0.3),
    P(f"בקוד: מוסיפים את התא המשני רק כשהוא לא אותו תא כמו הראשי, כלומר כש-{m('i')} שונה מ-{m('N - 1 - i')}.",
      do=show("e2", "e2-m3", "e2-c3"), hold=0.5,
      say="בקוד: מוסיפים את התא המשני רק כשהוא לא אותו תא כמו הראשי, כלומר כשאַיי שונה מאֶן פחות אחת פחות אַיי."),
], stage='<div class="cc-stack">' + wm.grid("e2g", B, cell=84, size=36, diag=True, hidden=True)
         + w_c.code("e2", X_SRC, size=28, hidden=True) + '</div>',
   panel=st.card("e2-c1", "ex", f"{m('17 + 21 = 38')}?")
         + st.card("e2-c2", "trap", f"⚠️ התא האמצעי נספר פעמיים: {m('38 - 5 = 33')}")
         + st.card("e2-c3", "rule", "🔑 בגודל אי-זוגי האלכסונים נפגשים באמצע"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן. מטריצה היא כמעט ריבוע קסם, אם לכל שורה, לכל עמודה ולשני האלכסונים יש אותו סכום.",
      do=show("xg")),
    P("צריך לכתוב פונקציה יעילה שמחזירה אחת או אפס, בזמן מסדר גודל של N בריבוע.", do=show("x-c1"),
      say="צריך לכתוב פונקציה יעילה שמחזירה אחת או אפס, בזמן מסדר גודל של אֶן בריבוע."),
    P("נבדוק את הדוגמה מהשאלה. כל שורה נותנת ארבעים וחמש.", do=show("xg-rs0", "xg-rs1", "xg-rs2")),
    P("כל עמודה נותנת ארבעים וחמש.", do=show("xg-cs0", "xg-cs1", "xg-cs2")),
    P("והאלכסונים: שתים עשרה, חמש עשרה ושמונה עשרה, ובמשני ארבע עשרה, חמש עשרה ושש עשרה. גם ארבעים וחמש.",
      do=show("xg-D0", "xg-D1", "x-c2")),
    P("אז הדוגמה היא כמעט ריבוע קסם. איך בודקים את זה ביעילות?", hold=0.5),
], stage=wm.grid("xg", EX, cell=100, size=38, diag=True, rsum=["45", "45", "45"], csum=["45", "45", "45"],
                 hidden=True),
   panel=w_c.stem(Q["id"], "כמעט ריבוע קסם: אותו סכום בכל שורה, בכל עמודה ובשני האלכסונים. "
                           "כתבו פונקציה יעילה שמחזירה 1 או 0.")
         + st.card("x-c1", "rule", f"זמן: סדר גודל {m('N*N')}")
         + st.card("x-c2", "ex", "בדוגמה כל הסכומים 45: מחזירים 1"))

exam2 = Scene("exam2", "הפתרון", [
    P("הרעיון: סכום הייחוס הוא סכום השורה הראשונה. כל סכום אחר חייב להיות שווה לו.", do=show("s", "s-m2", "s-m3")),
    P(f"לולאה על {m('i')}, ובתוכה על {m('j')}, סוכמת יחד את שורה {m('i')} ואת עמודה {m('i')}.",
      do=hide("s-m2", "s-m3") + show("s-m7", "s-m8"),
      say="לולאה אחת על אַיי, ובתוכה לולאה על גֵ'יי, סוכמת בבת אחת את שורה אַיי ואת עמודה אַיי."),
    P("בשורה האינדקס הראשון קבוע, ובעמודה השני. אם אחד מהם שונה מהייחוס, מחזירים אפס מיד.",
      do=hide("s-m7", "s-m8") + show("s-m10", "s-m11")),
    P("ובאותה לולאה אוספים גם את שני האלכסונים, עם תא אחד בכל שורה.",
      do=hide("s-m10", "s-m11") + show("s-m12", "s-m13")),
    P("כל תא נקרא מספר קבוע של פעמים, אז הזמן הוא N בריבוע, כמו שנדרש.", say="כל תא נקרא מספר קבוע של פעמים, אז הזמן הוא אֶן בריבוע, כמו שנדרש.", do=show("s-c1"), hold=0.3),
    P(f"שתי מלכודות. הראשונה: לכתוב {m('N - i')} באלכסון המשני, וזה חורג מהמטריצה.", do=show("s-x13", "s-c2"),
      say="שתי מלכודות. הראשונה: לכתוב אֶן פחות אַיי באלכסון המשני, וזה חורג מהמטריצה."),
    P("השנייה: לשכוח אלכסון. במטריצה הזו כל השורות, העמודות והאלכסון הראשי נותנים שש.",
      do=hide("s-x13", "s-m12", "s-m13") + show("lg", "lg-D0")),
    P("אבל האלכסון המשני הוא שלוש ועוד שלוש ועוד שלוש: תשע. פונקציה ששכחה אותו מחזירה אחת, בטעות.",
      do=show("lg-D1", "s-c3"), hold=0.6),
], stage='<div style="display:flex;gap:34px;align-items:center">' + w_c.code("s", S_SRC, size=23, hidden=True)
         + wm.grid("lg", LAT, cell=62, size=28, diag=True, hidden=True) + '</div>',
   panel=st.card("s-c1", "ex", "ייחוס = שורה 0, שורה i ועמודה i באותה לולאה: O(N²)")
         + st.card("s-c2", "trap", f"⚠️ {m('A[i][N - i]')} חורג מהמטריצה")
         + st.card("s-c3", "trap", "⚠️ בלי האלכסון המשני: מחזירים 1 על מטריצה שאינה כזו"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: האלכסון הראשי הוא התאים שבהם {m('i == j')}.", do=show("r-1"),
      say="לסיכום: האלכסון הראשי הוא התאים שבהם אַיי שווה לגֵ'יי."),
    P(f"האלכסון המשני: {m('i + j == N - 1')}, ובשורה {m('i')} זה התא בעמודה {m('N - 1 - i')}.", do=show("r-2"),
      say="האלכסון המשני: אַיי ועוד גֵ'יי שווה לאֶן פחות אחת, ובשורה אַיי זה התא בעמודה אֶן פחות אחת פחות אַיי."),
    P("לכל אלכסון מספיקה לולאה אחת, ובגודל אי-זוגי התא האמצעי שייך לשניהם.", do=show("r-3")),
    P("ובבדיקה של כל הסכומים, לא שוכחים אף אלכסון. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wm.grid("rc", A, cell=96, size=40, diag=True).replace('mx-diag mx-d0 h', 'mx-diag mx-d0')
         .replace('mx-diag mx-d1 h', 'mx-diag mx-d1'),
   panel=st.card("r-1", "rule", f"🔑 ראשי: {m('a[i][i]')}")
         + st.card("r-2", "rule", f"🔑 משני: {m('a[i][N - 1 - i]')}")
         + st.card("r-3", "ex", "גודל אי-זוגי: התא האמצעי על שני האלכסונים")
         + st.card("r-4", "trap", f"⚠️ {m('N - i')} בלי 1: חריגה מהמטריצה"))

SCENES = [title, idea, ex1, ex2, exam, exam2, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M04", "matrices", "האלכסון הראשי והמשני", SCENES, bank={"19A-A-Q6": None})
