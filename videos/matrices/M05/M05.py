# -*- coding: utf-8 -*-
"""M05 · מטריצה כפרמטר לפונקציה — video script (build: tools/video/vid.py M05).

Source: courses/matrices/C05.js (goal: write a correct signature for a function that takes a matrix, understand why
the number of columns is required, and remember that the function changes the caller's matrix). Exam anchor: none;
the exam scene is an original "בסגנון מבחן" question (bank={}), as VIDEO_PLAN.md assigns (which signature is right):
int h[6][2] passed as f(h, 6); m[][2] is right, m[6][] and m[][] do not compile, m[2][6] compiles with a warning but
reads the wrong cell (m[1][0] is h[3][0]).
Avoided on purpose: every quiz item of the course. C05: g[5][7] and its signatures, a[4][5] / a[2][3] -> 13,
clearDiag on 1..9, countPositive with m[][6], the column sums of {{1,2,3},{4,5,6}}.
Worked examples (own): g = {{5,2,8,1},{7,3,6,4},{9,0,2,5}} (3x4). g[2][1] is position 2*4 + 1 = 9 (value 0); a
signature with 5 columns reads position 11 instead (value 5, really g[2][3]). zeroRow(g, 1) zeroes the caller's row 1:
the sum drops from 52 to 32.
Every value is computed by a Python mirror and, where a C compiler exists, by compiling and running the exact code.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- data (verified)
G = [[5, 2, 8, 1], [7, 3, 6, 4], [9, 0, 2, 5]]
GDECL = "int g[3][4] = {{5, 2, 8, 1}, {7, 3, 6, 4}, {9, 0, 2, 5}};"
FLAT = [v for r in G for v in r]
assert 2 * 4 + 1 == 9 and FLAT[9] == G[2][1] == 0
assert 2 * 5 + 1 == 11 and FLAT[11] == G[2][3] == 5         # read with 5 columns: another cell
SIG_SRC = """int get(int m[][4], int i, int j) {
    return m[i][j];
}"""
w_c.check(SIG_SRC, GDECL + ' printf("%d", get(g, 2, 1));', "0")
WRONG_SRC = SIG_SRC.replace("[4]", "[5]")
w_c.check(WRONG_SRC, GDECL + ' printf("%d", get(g, 2, 1));', "5")
if w_c.CC:
    assert w_c.run(w_c.main_of("int get(int m[][], int i, int j) { return m[i][j]; }", "")) == "COMPILE_ERROR"

Z_SRC = """void zeroRow(int m[][4], int r) {
    for (int c = 0; c < 4; c++)
        m[r][c] = 0;
}"""
MAIN_SRC = """int g[3][4] = {{5, 2, 8, 1},
               {7, 3, 6, 4},
               {9, 0, 2, 5}};
zeroRow(g, 1);"""
H = [r[:] for r in G]
H[1] = [0, 0, 0, 0]
assert sum(map(sum, G)) == 52 and sum(map(sum, H)) == 32 and sum(G[1]) == 20
w_c.check(Z_SRC, MAIN_SRC + ' int s = 0; for (int i = 0; i < 3; i++) for (int j = 0; j < 4; j++) s += g[i][j];'
          ' printf("%d %d", g[1][2], s);', "0 32")

# exam (original): which signature for int h[6][2], called f(h, 6), reading m[1][0]
HB = [[10 * i + j for j in range(2)] for i in range(6)]
HFLAT = [v for r in HB for v in r]
assert HB[1][0] == 10 and HFLAT[1 * 6 + 0] == HB[3][0] == 30      # m[2][6]: a row is 6 cells, m[1][0] is position 6
SIGS = {"a": "void f(int m[][2], int rows)", "b": "void f(int m[6][], int rows)",
        "c": "void f(int m[][], int rows, int cols)", "d": "void f(int m[2][6], int rows)"}
EXPECT = {"a": "10", "b": "COMPILE_ERROR", "c": "COMPILE_ERROR", "d": "30"}
H_FILL = "int h[6][2]; for (int i = 0; i < 6; i++) for (int j = 0; j < 2; j++) h[i][j] = 10 * i + j;"
if w_c.CC:
    for k, sig in SIGS.items():
        call = "f(h, 6, 2);" if "cols" in sig else "f(h, 6);"
        got = w_c.run(w_c.main_of(sig + ' { printf("%d", m[1][0]); }', H_FILL + " " + call))
        assert got == EXPECT[k], (k, got)
OPTS = [(k, m(v)) for k, v in SIGS.items()]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעביר מטריצה לפונקציה."),
    P("נכתוב חתימה נכונה, נבין למה חייבים בה את מספר העמודות, ונראה שהפונקציה משנה את המטריצה המקורית."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">M05 · מטריצות</div><h1>מטריצה כפרמטר לפונקציה</h1>'
         '<p>חתימה נכונה, למה חייבים את מספר העמודות, והפונקציה משנה את המקור.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P(f"הנה פונקציה קטנה שמקבלת מטריצה עם ארבע עמודות, ומחזירה את התא {m('m[i][j]')}.", do=show("ic"),
      say="הנה פונקציה קטנה שמקבלת מטריצה עם ארבע עמודות, ומחזירה את התא אֶם של אַיי, גֵ'יי."),
    P(f"בחתימה כתוב {m('int m[][4]')}: הסוגריים הראשונים ריקים, ובשניים כתוב ארבע.", do=show("ic-m0"),
      say="בחתימה כתוב אִינְט אֶם, סוגריים ריקים, ואז ארבע: הסוגריים הראשונים ריקים, ובשניים כתוב ארבע."),
    P("את מספר השורות מותר להשמיט. אם צריך אותו, מעבירים אותו כפרמטר נפרד.", do=show("i-c1")),
    P(f"אבל את מספר העמודות **חובה** לכתוב. חתימה עם {m('m[][]')} לא מתקמפלת בכלל.", do=show("i-c2"),
      say="אבל את מספר העמודות חובה לכתוב. חתימה עם אֶם וזוג סוגריים ריקים פעמיים, לא מתקמפלת בכלל."),
    P("למה דווקא העמודות? בשביל זה צריך לזכור איך המטריצה שמורה בזיכרון.", hold=0.5),
], stage=w_c.code("ic", SIG_SRC, size=40, hidden=True),
   panel=st.card("i-c1", "rule", f"🔑 {m('int m[][4]')}: השורות אפשר להשמיט")
         + st.card("i-c2", "trap", f"⚠️ {m('int m[][]')}: שגיאת קומפילציה"))

ex1 = Scene("ex1", "למה חייבים את העמודות", [
    P("המטריצה שמורה שורה אחרי שורה, ברצף אחד. כאן שלוש שורות של ארבעה תאים.", do=show("eg", "es")),
    P(f"כדי להגיע ל-{m('m[2][1]')}, המחשב מדלג על שתי שורות שלמות, ועוד תא אחד.", do=show("eg-h2-1"),
      say="כדי להגיע לאֶם של שתיים, אחת, המחשב מדלג על שתי שורות שלמות, ועוד תא אחד."),
    P("שתי שורות של ארבעה תאים הן שמונה תאים, ועוד אחד: המקום תשע. ושם יש אפס.", do=show("es-k9", "e1-c1")),
    P("כדי לדלג על שורה שלמה, הוא חייב לדעת כמה תאים יש בשורה. זה בדיוק מספר העמודות.", do=show("e1-c2"),
      hold=0.3),
    P("ומספר השורות? הוא לא נכנס לחישוב בכלל, ולכן אפשר להשמיט אותו.", hold=0.3),
    P(f"ומה אם כותבים בחתימה {m('m[][5]')}, כשבמטריצה יש ארבע עמודות? הקוד עדיין מתקמפל.",
      say="ומה אם כותבים בחתימה חמש עמודות, כשבמטריצה יש ארבע עמודות? הקוד עדיין מתקמפל."),
    P("אבל עכשיו שתי שורות הן עשרה תאים, ועוד אחד: המקום אחת עשרה. שם יושב חמש, תא אחר לגמרי.",
      do=hide("e1-c1") + show("es-k11", "eg-x2-3", "e1-c3"), hold=0.5),
], stage='<div class="cc-stack">' + wm.grid("eg", G, cell=70, size=30, hidden=True)
         + wm.strip("es", FLAT, 4, cell=70, size=28, hidden=True) + '</div>',
   panel=st.card("e1-c1", "ex", f"{m('m[2][1]')}: {m('2 * 4 + 1 = 9')}")
         + st.card("e1-c2", "rule", "🔑 בשביל לדלג על שורה צריך את <b>מספר העמודות</b>")
         + st.card("e1-c3", "trap", f"⚠️ עם 5 עמודות: {m('2 * 5 + 1 = 11')}, התא הלא נכון"))

ex2 = Scene("ex2", "הפונקציה משנה את המקור", [
    P(f"עכשיו פונקציה שכותבת: {m('zeroRow')} מאפסת שורה שלמה.", do=show("e2f"),
      say="עכשיו פונקציה שכותבת: זִירוֹ רוֹאוּ מאפסת שורה שלמה."),
    P(f"ב-{m('main')} יש מטריצה {m('g')}, וקוראים לפונקציה עם שורה מספר אחת.", do=show("e2m", "e2g", "e2m-m3"),
      say="במֵיין יש מטריצה גִ'י, וקוראים לפונקציה עם שורה מספר אחת."),
    P("האם הפונקציה עובדת על עותק? לא. מערך לא מועתק כשמעבירים אותו לפונקציה.", hold=0.3),
    P(f"הפונקציה מקבלת את המטריצה עצמה, ולכן כל השמה ל-{m('m[r][c]')} כותבת ישר לתוך {m('g')}.",
      do=hide("e2m-m3") + show("e2f-m2", "e2g-R1"),
      say="הפונקציה מקבלת את המטריצה עצמה, ולכן כל השמה לאֶם של אָר, סִי, כותבת ישר לתוך גִ'י."),
    P("אחרי הקריאה, השורה השנייה של המטריצה המקורית מלאה אפסים.",
      do=hide("e2g-o1-0", "e2g-o1-1", "e2g-o1-2", "e2g-o1-3") + show("e2g-n1-0", "e2g-n1-1", "e2g-n1-2", "e2g-n1-3")),
    P("הסכום של כל המטריצה היה חמישים ושתיים, ועכשיו הוא שלושים ושתיים: השורה הזו נתנה עשרים.",
      do=show("e2-c1"), hold=0.3),
    P("מי שחושב שהפונקציה עובדת על עותק, יחשוב שהמטריצה לא השתנתה.", do=show("e2-c2"), hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("e2f", Z_SRC, size=28, hidden=True)
         + '<div style="display:flex;gap:40px;align-items:center">' + w_c.code("e2m", MAIN_SRC, size=24, hidden=True)
         + wm.grid("e2g", G, cell=62, size=28, alt={(1, c): 0 for c in range(4)}, hidden=True) + '</div></div>',
   panel=st.card("e2-c1", "ex", f"סכום {m('g')}: 52 לפני, 32 אחרי")
         + st.card("e2-c2", "rule", "🔑 הפונקציה מקבלת את המטריצה עצמה, לא עותק"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: המטריצה {m('h')} היא שש על שתיים, וקוראים לפונקציה {m('f')} עם {m('h')} ועם שש.",
      do=show("x-code"),
      say="שאלה בסגנון מבחן: המטריצה אֵייץ' היא שש על שתיים, וקוראים לפונקציה אֶף עם אֵייץ' ועם שש."),
    P(f"הפונקציה קוראת את {m('m[1][0]')}. איזו חתימה נכונה?",
      say="הפונקציה קוראת את אֶם של אחת, אפס. איזו חתימה נכונה?"),
    P("שתי חתימות נופלות מיד: בשתיהן הסוגריים של העמודות ריקים, וזה לא מתקמפל.",
      do=show("q-x-b", "q-x-c", "q-n-b", "q-n-c")),
    P("נשארו שתיים, ושתיהן מתקמפלות. אז מה ההבדל?", hold=0.3),
    P("במטריצה יש שתי עמודות. בחתימה עם השש, הפונקציה חושבת שבכל שורה יש שישה תאים.", do=show("q-n-d")),
    P(f"אז {m('m[1][0]')} מדלג על שישה תאים, ומגיע לשורה שלוש של {m('h')}: תא אחר.",
      do=show("q-x-d", "x-c1"),
      say="אז אֶם של אחת, אפס, מדלג על שישה תאים, ומגיע לשורה שלוש של אֵייץ': תא אחר."),
    P(f"הנכונה: {m('int m[][2]')}, עם שתי העמודות האמיתיות, ומספר השורות כפרמטר נפרד.", do=show("q-ok-a"),
      say="הנכונה: אִינְט אֶם, סוגריים ריקים, ושתיים, עם שתי העמודות האמיתיות, ומספר השורות כפרמטר נפרד."),
    P("המלכודת: לחשוב שאם זה מתקמפל, זה נכון. מספר העמודות בחתימה חייב להיות זהה להצהרה.", do=show("x-c2"),
      hold=0.6),
], stage=f'<div id="x-code" class="h" style="width:100%">'
         + st.options("q", OPTS, notes={"b": "לא מתקמפל", "c": "לא מתקמפל", "d": "תא לא נכון"}) + '</div>',
   panel=w_c.stem(None, f"{m('int h[6][2]')}, הקריאה {m('f(h, 6)')}, והפונקציה קוראת {m('m[1][0]')}. איזו חתימה נכונה?")
         + st.card("x-c1", "trap", f"⚠️ עם 6 עמודות {m('m[1][0]')} הוא {m('h[3][0]')}")
         + st.card("x-c2", "rule", "🔑 העמודות בחתימה = העמודות בהצהרה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בחתימה של פונקציה שמקבלת מטריצה, חובה לכתוב את מספר העמודות.", do=show("r-1")),
    P("את מספר השורות אפשר להשמיט, ומעבירים אותו כפרמטר נפרד.", do=show("r-2")),
    P("מספר העמודות קובע כמה תאים מדלגים בכל שורה, ולכן הוא חייב להיות זהה להצהרה.", do=show("r-3")),
    P("והפונקציה עובדת על המטריצה המקורית, לא על עותק. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=w_c.code("rc", Z_SRC, size=36),
   panel=st.card("r-1", "rule", f"🔑 {m('int m[][COLS], int rows')}")
         + st.card("r-2", "ex", "מספר השורות: פרמטר נפרד")
         + st.card("r-3", "trap", "⚠️ מספר עמודות שגוי: מתקמפל, וקורא תאים לא נכונים")
         + st.card("r-4", "rule", "🔑 הפונקציה משנה את המטריצה של הקורא"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M05", "matrices", "מטריצה כפרמטר לפונקציה", SCENES, bank={})
