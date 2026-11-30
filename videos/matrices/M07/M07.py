# -*- coding: utf-8 -*-
"""M07 · הזזה, סימטריה וחיפוש — video script (build: tools/video/vid.py M07).

Source: courses/matrices/C07.js (goal: move and swap rows without overwriting, check symmetry without counting a pair
twice, and search a sorted matrix from the corner). Exam anchor: none; the exam scene is an original "בסגנון מבחן"
question (bank={}), as VIDEO_PLAN.md assigns: the staircase search in an own sorted 4x4, how many cells are checked
for key 7 (7 cells, found) and for key 17 (4 cells, returns 0), and why the time is O(R+C).
Avoided on purpose: every quiz item of the course. C07: the shift of 1 2 3 4, the 4x4 symmetry matrix with
violations 2 / 4, the swap with r1 / r2 (the video swaps fixed rows 0 and 2 of its own matrix), the search for 6 in
{{1,4,7},{2,5,8},{3,6,9}}. Boss 25A-A-Q4 (perfect symmetry: rows AND columns, counting violations) is not shown: the
video checks columns only, on its own 3x5 matrix.
Worked examples (own): shift row 1 of the same matrix one step LEFT (9 4 7 3 -> 4 7 3 9; the loop run backwards
gives 3 3 3 9); swap rows 0 and 2 of {{1,6,2,8},{9,4,7,3},{5,0,5,2}} with a temp (without it, both rows end as
5 0 5 2); column symmetry of {{1,4,7,4,1},{2,5,0,5,3},{6,8,9,8,6}}: 1 violation with j < C/2, 2 with j < C.
Every value is computed by a Python mirror and, where a C compiler exists, by running the exact code with clang.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_matrices as wm

# ---------------------------------------------------------------- data (verified)
S = [[1, 6, 2, 8], [9, 4, 7, 3], [5, 0, 5, 2]]
SDECL = "int m[3][4] = {{1, 6, 2, 8}, {9, 4, 7, 3}, {5, 0, 5, 2}};"
PRINT = ' for (int i = 0; i < 3; i++) for (int c = 0; c < 4; c++) printf("%d ", m[i][c]);'
SW_SRC = """for (int c = 0; c < 4; c++) {
    int t = m[0][c];
    m[0][c] = m[2][c];
    m[2][c] = t;
}"""
BAD_SRC = """for (int c = 0; c < 4; c++) {
    m[0][c] = m[2][c];
    m[2][c] = m[0][c];
}"""
good = [S[2][:], S[1][:], S[0][:]]
bad = [r[:] for r in S]
for c in range(4):
    bad[0][c] = bad[2][c]
    bad[2][c] = bad[0][c]
assert bad == [[5, 0, 5, 2], [9, 4, 7, 3], [5, 0, 5, 2]]
fmt = lambda M: "".join(f"{v} " for r in M for v in r)
w_c.check("", SDECL + SW_SRC + PRINT, fmt(good))
w_c.check("", SDECL + BAD_SRC + PRINT, fmt(bad))
SWAPPED = {(0, c): S[2][c] for c in range(4)} | {(2, c): S[0][c] for c in range(4)}

# shift row 1 one step LEFT (cyclic): own direction and data (the quiz shifts right)
SH_SRC = """int first = m[1][0];
for (int c = 0; c < 3; c++)
    m[1][c] = m[1][c + 1];
m[1][3] = first;"""
SH_BAD = SH_SRC.replace("for (int c = 0; c < 3; c++)", "for (int c = 2; c >= 0; c--)")
row = S[1][:]
first = row[0]
for c in range(3):
    row[c] = row[c + 1]
row[3] = first
assert S[1] == [9, 4, 7, 3] and row == [4, 7, 3, 9]
brow = S[1][:]
first = brow[0]
for c in (2, 1, 0):
    brow[c] = brow[c + 1]
brow[3] = first
assert brow == [3, 3, 3, 9]
PR1 = ' for (int c = 0; c < 4; c++) printf("%d ", m[1][c]);'
w_c.check("", SDECL + SH_SRC + PR1, "4 7 3 9 ")
w_c.check("", SDECL + SH_BAD + PR1, "3 3 3 9 ")
SHIFTED = {(1, c): row[c] for c in range(4)}

Y = [[1, 4, 7, 4, 1], [2, 5, 0, 5, 3], [6, 8, 9, 8, 6]]
YC = 5
SYM_SRC = """int v = 0;
for (int i = 0; i < 3; i++)
    for (int j = 0; j < C / 2; j++)
        if (y[i][j] != y[i][C - 1 - j])
            v++;"""
YDECL = "int y[3][5] = {{1, 4, 7, 4, 1}, {2, 5, 0, 5, 3}, {6, 8, 9, 8, 6}};"
viol = lambda lim: sum(1 for i in range(3) for j in range(lim) if Y[i][j] != Y[i][YC - 1 - j])
assert YC // 2 == 2 and viol(YC // 2) == 1 and viol(YC) == 2
w_c.check("#define C 5\n", YDECL + SYM_SRC + ' printf("%d", v);', "1")
w_c.check("#define C 5\n", YDECL + SYM_SRC.replace("C / 2", "C") + ' printf("%d", v);', "2")

# exam (original): staircase search in a sorted 4x4
T = [[1, 3, 6, 10], [2, 5, 9, 12], [4, 8, 11, 14], [7, 13, 15, 16]]
assert all(T[i][j] < T[i][j + 1] for i in range(4) for j in range(3))
assert all(T[i][j] < T[i + 1][j] for i in range(3) for j in range(4))
X_SRC = """int find(int a[4][4], int key) {
    int i = 0, j = 3;
    while (i < 4 && j >= 0) {
        if (a[i][j] == key)
            return 1;
        if (a[i][j] > key)
            j--;
        else
            i++;
    }
    return 0;
}"""


def search(key):
    i, j, path = 0, 3, []
    while i < 4 and j >= 0:
        path.append((i, j))
        if T[i][j] == key:
            return 1, path
        if T[i][j] > key:
            j -= 1
        else:
            i += 1
    return 0, path


F7, P7 = search(7)
F17, P17 = search(17)
assert F7 == 1 and P7 == [(0, 3), (0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)]
assert F17 == 0 and P17 == [(0, 3), (1, 3), (2, 3), (3, 3)]
assert all(len(search(k)[1]) <= 4 + 4 - 1 for k in range(0, 18))
TDECL = "int t[4][4] = {{1, 3, 6, 10}, {2, 5, 9, 12}, {4, 8, 11, 14}, {7, 13, 15, 16}};"
w_c.check(X_SRC, TDECL + ' printf("%d %d %d", find(t, 7), find(t, 17), find(t, 9));', "1 0 1")
OPTS = [("a", "7 תאים, מחזירה 1"), ("b", "16 תאים, מחזירה 1"), ("c", "4 תאים, מחזירה 1")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נזיז ונחליף ערכים במטריצה, בלי לדרוס אותם בדרך."),
    P("נבדוק סימטריה בלי לספור כל זוג פעמיים, ונחפש במטריצה ממוינת מהפינה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">M07 · מטריצות</div><h1>הזזה, סימטריה וחיפוש</h1>'
         '<p>להחליף שורות בלי לדרוס, סימטריה בלי לספור פעמיים, חיפוש מהפינה.</p>', layout="title")

ex1 = Scene("ex1", "להחליף שתי שורות", [
    P("רוצים להחליף בין השורה הראשונה לשורה האחרונה, תא אחרי תא.", do=show("sg", "sg-R0", "sg-R2")),
    P("ננסה קודם בלי משתנה עזר: מעתיקים את התא מלמטה למעלה, ואז מלמעלה למטה.", do=show("sb")),
    P("אבל אחרי ההעתקה הראשונה, הערך שהיה למעלה כבר נמחק. ההעתקה השנייה מחזירה למטה את מה שכבר שם.",
      do=show("sb-x2")),
    P("התוצאה: שתי השורות יוצאות חמש, אפס, חמש, שתיים. השורה הראשונה אבדה.", do=show("s-c1"), hold=0.3),
    P(f"התיקון: לפני שדורסים, שומרים את הערך במשתנה זמני {m('t')}.", do=hide("sb") + show("sw", "sw-m1"),
      say="התיקון: לפני שדורסים, שומרים את הערך במשתנה זמני, טִי."),
    P(f"עכשיו מעתיקים מלמטה למעלה, ואת הערך השמור ב-{m('t')} שמים למטה.",
      do=hide("sw-m1") + show("sw-m2", "sw-m3"), say="עכשיו מעתיקים מלמטה למעלה, ואת הערך השמור בטִי שמים למטה."),
    P("ככה כל זוג תאים מתחלף, ואף ערך לא הולך לאיבוד.",
      do=hide("sw-m2", "sw-m3", *[f"sg-o{i}-{c}" for i in (0, 2) for c in range(4)])
      + show(*[f"sg-n{i}-{c}" for i in (0, 2) for c in range(4)], "s-c2"), hold=0.5),
], stage='<div class="cc-stack">' + wm.grid("sg", S, cell=76, size=32, alt=SWAPPED, hidden=True)
         + '<div class="swap" style="--swap-h:240px">'
         + f'<div>{w_c.code("sb", BAD_SRC, size=28, hidden=True)}</div>'
         + f'<div>{w_c.code("sw", SW_SRC, size=28, hidden=True)}</div></div></div>',
   panel=st.card("s-c1", "trap", "⚠️ בלי משתנה זמני: הערך הראשון נדרס")
         + st.card("s-c2", "rule", f"🔑 {m('t')} שומר את מה שעומד להידרס"))

shift = Scene("shift", "הזזה מחזורית", [
    P("עוד פעולה בלי לדרוס: הזזה מחזורית שמאלה. כל תא בשורה זז צעד שמאלה, והראשון עובר לסוף.",
      do=show("hg", "hg-R1")),
    P(f"הראשון יידרס מיד, ולכן שומרים אותו קודם במשתנה {m('first')}.", do=show("hc", "hc-m0"),
      say="הראשון ייָדרס מיד, ולכן שומרים אותו קודם במשתנה פֶרְסְט."),
    P("עכשיו מעתיקים כל תא מהשכן שמימינו, **משמאל לימין**. כל תא מועתק לפני שדורסים אותו.",
      do=hide("hc-m0") + show("hc-m1", "hc-m2")),
    P("ובסוף שמים את הערך השמור בתא האחרון. תשע, ארבע, שבע, שלוש הופכת לארבע, שבע, שלוש, תשע.",
      do=hide("hc-m1", "hc-m2", *[f"hg-o1-{c}" for c in range(4)]) + show("hc-m3", *[f"hg-n1-{c}" for c in range(4)], "h-c1")),
    P("ואם הלולאה רצה מהסוף להתחלה? כל תא מקבל ערך שכבר הועתק, והשורה מתמלאת בשלוש: שלוש, שלוש, שלוש, תשע.",
      do=show("h-c2"), hold=0.5),
], stage='<div class="cc-stack">' + wm.grid("hg", S, cell=76, size=32, alt=SHIFTED, hidden=True)
         + w_c.code("hc", SH_SRC, size=28, hidden=True) + '</div>',
   panel=st.card("h-c1", "ex", m("9 4 7 3  ->  4 7 3 9"))
         + st.card("h-c2", "trap", "⚠️ כיוון הפוך: " + m("3 3 3 9")))

ex2 = Scene("ex2", "סימטריה", [
    P("מטריצה סימטרית לפי עמודות, אם העמודה הראשונה זהה לאחרונה, השנייה לזו שלפני האחרונה, וכן הלאה.",
      do=show("yg", "yg-C0", "yg-C4")),
    P(f"משווים את {m('y[i][j]')} ל-{m('y[i][C - 1 - j]')}: התא המקביל מהצד השני.", do=show("yc"),
      say="משווים את וַואי של אַיי, גֵ'יי, לוַואי של אַיי, וסִי פחות אחת פחות גֵ'יי: התא המקביל מהצד השני."),
    P("כאן יש הפרה אחת: בשורה האמצעית, שתיים מול שלוש.", do=show("yg-x1-0", "yg-x1-4", "y-c1")),
    P(f"שימו לב ש-{m('j')} רץ רק עד חצי. כל זוג עמודות נבדק פעם אחת, משמאל.",
      do=hide("yg-C0", "yg-C4") + show("yc-m2", "y-c3"), say="שימו לב שגֵ'יי רץ רק עד חצי. כל זוג עמודות נבדק פעם אחת, משמאל."),
    P("אם הוא היה רץ עד הסוף, כל זוג היה נבדק פעמיים, וההפרה הייתה נספרת פעמיים: שתיים במקום אחת.",
      do=show("y-c2")),
    P("והעמודה האמצעית? בגודל אי-זוגי היא מקבילה לעצמה, ואין מה לבדוק בה.", do=show("yg-C2"), hold=0.5),
], stage='<div class="cc-stack">' + wm.grid("yg", Y, cell=78, size=32, hidden=True)
         + w_c.code("yc", SYM_SRC, size=26, hidden=True) + '</div>',
   panel=st.card("y-c1", "ex", "הפרה אחת: 2 מול 3")
         + st.card("y-c2", "trap", f"⚠️ {m('j < C')}: כל הפרה נספרת פעמיים")
         + st.card("y-c3", "rule", f"🔑 {m('j < C / 2')}: כל זוג פעם אחת"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. במטריצה כל שורה עולה משמאל לימין, וכל עמודה עולה מלמעלה למטה.", do=show("tg", "x-code")),
    P("הפונקציה מתחילה בפינה הימנית העליונה. כמה תאים היא בודקת כשמחפשים שבע?", hold=0.3),
    P("הכלל: אם התא גדול מהמפתח, זזים שמאלה. כל העמודה מתחתיו גדולה עוד יותר, אז היא נפסלת.",
      do=show("xc-m5", "xc-m6")),
    P("ואם התא קטן מהמפתח, זזים למטה. כל השורה משמאלו קטנה עוד יותר, אז היא נפסלת.",
      do=hide("xc-m5", "xc-m6") + show("xc-m7", "xc-m8")),
    P("עשר גדול משבע: שמאלה. שש קטן: למטה. תשע גדול: שמאלה.",
      do=hide("xc-m7", "xc-m8") + show(*[f"tg-h{i}-{j}" for i, j in P7[:3]])),
    P("חמש קטן: למטה. שמונה גדול: שמאלה. ארבע קטן: למטה. ושם שבע: נמצא.",
      do=show(*[f"tg-h{i}-{j}" for i, j in P7[3:6]], "tg-g3-0")),
    P("ספרנו שבעה תאים, והפונקציה מחזירה אחת.", do=show("q-ok-a", "x-c1"), hold=0.3),
    P("שש עשרה זה מי שחושב שעוברים על כל התאים. וארבעה זה מספר הצעדים בחיפוש של שבע עשרה, מפתח שלא קיים.",
      do=show("q-x-b", "q-x-c")),
    P("שם יורדים ארבע פעמים בעמודה האחרונה, יוצאים מהמטריצה, ומחזירים אפס.",
      do=hide(*[f"tg-h{i}-{j}" for i, j in P7[:6]], "tg-g3-0") + show(*[f"tg-x{i}-{j}" for i, j in P17], "x-c2")),
    P("בכל צעד נפסלת שורה או עמודה שלמה, ולכן יש לכל היותר שבעה צעדים: שורות ועוד עמודות פחות אחת.",
      do=show("x-c3"), hold=0.6),
], stage='<div style="display:flex;gap:40px;align-items:center">' + wm.grid("tg", T, cell=80, size=32, hidden=True)
         + f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=23)}</div></div>',
   panel=w_c.stem(None, "כמה תאים בודקת הפונקציה כשמחפשים 7, ומה היא מחזירה?")
         + st.options("q", OPTS)
         + st.card("x-c1", "ex", "10, 6, 9, 5, 8, 4, 7: שבעה תאים")
         + st.card("x-c2", "ex", f"מפתח 17: 4 תאים, מחזירה {m('0')}")
         + st.card("x-c3", "rule", "🔑 כל צעד פוסל שורה או עמודה: O(R+C)"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשמחליפים שני ערכים, שומרים קודם את מה שעומד להידרס במשתנה זמני.", do=show("r-1")),
    P("בבדיקת סימטריה משווים כל זוג פעם אחת, ולכן הלולאה רצה רק עד חצי.", do=show("r-2")),
    P("ובמטריצה ממוינת מתחילים מהפינה הימנית העליונה: גדול זזים שמאלה, קטן זזים למטה.", do=show("r-3")),
    P("כל צעד פוסל שורה או עמודה, ולכן החיפוש מהיר. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=wm.grid("rc", T, cell=96, size=38),
   panel=st.card("r-1", "rule", "🔑 החלפה: שומרים במשתנה זמני")
         + st.card("r-2", "rule", "🔑 סימטריה: עד חצי, כל זוג פעם אחת")
         + st.card("r-3", "ex", "ממוינת: מהפינה הימנית העליונה")
         + st.card("r-4", "rule", "🔑 שורה או עמודה נפסלת בכל צעד"))

SCENES = [title, ex1, shift, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("M07", "matrices", "הזזה, סימטריה וחיפוש", SCENES, bank={})
