# -*- coding: utf-8 -*-
"""R02 · עוקבים אחרי ערכים מוחזרים — video script (build: tools/video/vid.py R02).

Source: courses/recursion/C02.js (goal: trace a recursion in a table, and understand what a recursive function
computes). Exam part: an original question "בסגנון מבחן" (VIDEO_PLAN: no free bank anchor for R02), in the style of
19A-x-Q1 ("מה מחזירה הפונקציה? בחרו ונמקו"): r(a, b) that subtracts b until a < b and returns a, i.e. the remainder
a % b. bank={}.
Avoided on purpose: every quiz function of the course (C02: a+f(a,b-1) = 12, s(n) = squares, 2*g(n-1)+1 = 31,
r(n-2)+n = 16; C01: factorial, h with base 5, ...) and the lesson's t(n-1)+n. 19A-A-Q1 / 19A-B-Q1 (product / sum)
are not shown.
Worked examples (own): t(n) = t(n-1) + 3 with t(0) = 1 -> t(4) = 13 in a trace table; m(a, b) = m(a-b, b) + 1 with
base a < b -> 0, i.e. the integer quotient a / b (m(7,2) = 3, m(9,3) = 3, m(4,5) = 0, checked on m(17,5) = 3).
Every value is computed by a Python mirror (w_recursion.trace) and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr


def ttable(pfx, head, rows, size=30):
    """trace table, LTR: rows [(cells...)]; ids {pfx}-r<k> row (hidden), {pfx}-c<k>-<j> cell content (hidden),
    {pfx}-h<k> highlight of row k"""
    th = "".join(f'<th dir="rtl">{h}</th>' for h in head)
    out = []
    for k, cells in enumerate(rows):
        tds = []
        for j, c in enumerate(cells):
            hl = f'<i id="{pfx}-h{k}" class="cell-hi h"></i>' if j == 0 else ""
            tds.append(f'<td>{hl}<span id="{pfx}-c{k}-{j}" class="h" style="position:relative">{c}</span></td>')
        out.append(f'<tr id="{pfx}-r{k}">{"".join(tds)}</tr>')
    return (f'<table class="delta" id="{pfx}" dir="ltr" style="font-size:{size}px;font-family:Consolas,monospace">'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(out)}</tbody></table>')


def ids(pfx, k, cols):
    return [f"{pfx}-c{k}-{j}" for j in cols]


# ---------------------------------------------------------------- example 1: t(n) = t(n-1) + 3, t(0) = 1
T_SRC = """int t(int n) {
    if (n == 0)
        return 1;
    return t(n - 1) + 3;
}"""
RT, CT = wr.trace(lambda rec, n: 1 if n == 0 else rec(n - 1) + 3, 4)
assert RT == 13 and [c[0][0] for c in CT] == [4, 3, 2, 1, 0] and [c[1] for c in CT] == [13, 10, 7, 4, 1]
w_c.check(T_SRC, 'printf("%d", t(4));', "13")
T_ROWS = [(f"t({n})", f"t({n - 1}) + 3" if n else "בסיס", str(v)) for (n,), v in CT]
assert T_ROWS[-1] == ("t(0)", "בסיס", "1") and T_ROWS[0] == ("t(4)", "t(3) + 3", "13")
T_CELLS = [(esc(a), '<span style="font-family:Segoe UI">בסיס</span>' if b == "בסיס" else esc(b), c) for a, b, c in T_ROWS]
T_HTML = ttable("tt", ["קריאה", "תלויה ב-", "מחזירה"], T_CELLS)


# ---------------------------------------------------------------- example 2: m(a, b) = quotient
M_SRC = """int m(int a, int b) {
    if (a < b)
        return 0;
    return m(a - b, b) + 1;
}"""


def m_py(rec, a, b):
    return 0 if a < b else rec(a - b, b) + 1


RM, CM = wr.trace(m_py, 7, 2)
assert RM == 3 and [c[0][0] for c in CM] == [7, 5, 3, 1] and [c[1] for c in CM] == [3, 2, 1, 0]
SMALL = [(7, 2), (9, 3), (4, 5)]
VALS = [wr.trace(m_py, a, b)[0] for a, b in SMALL]
assert VALS == [3, 3, 0] and all(v == a // b for v, (a, b) in zip(VALS, SMALL))
assert wr.trace(m_py, 17, 5)[0] == 3 == 17 // 5
for a in range(0, 40):                                     # the rule, for every a >= 0 and b > 0
    for b in range(1, 9):
        assert wr.trace(m_py, a, b)[0] == a // b
w_c.check(M_SRC, 'printf("%d %d %d %d", m(7, 2), m(9, 3), m(4, 5), m(17, 5));', "3 3 0 3")
M_FR = [("m(7,2)", "m(5,2) + 1", "3"), ("m(5,2)", "m(3,2) + 1", "2"), ("m(3,2)", "m(1,2) + 1", "1"),
        ("m(1,2)", None, "0")]
assert [int(v) for *_, v in M_FR] == [c[1] for c in CM]
M_TAB = ttable("mt", ["קריאה", "מחזירה"], [("m(7,2)", "3"), ("m(9,3)", "3"), ("m(4,5)", "0"), ("m(17,5)", "3")],
               size=30)
assert [3, 3, 0, 3] == VALS + [wr.trace(m_py, 17, 5)[0]]


# ---------------------------------------------------------------- exam-style: r(a, b) = a % b
R_SRC = """int r(int a, int b) {
    if (a < b)
        return a;
    return r(a - b, b);
}"""


def r_py(rec, a, b):
    return a if a < b else rec(a - b, b)


RR, CR = wr.trace(r_py, 17, 5)
assert RR == 2 and [c[0][0] for c in CR] == [17, 12, 7, 2] and [c[1] for c in CR] == [2, 2, 2, 2]
assert wr.trace(r_py, 9, 3)[0] == 0 and wr.trace(r_py, 4, 5)[0] == 4
for a in range(0, 40):
    for b in range(1, 9):
        assert wr.trace(r_py, a, b)[0] == a % b
assert wr.trace(r_py, 17, 5)[0] != 17 // 5                  # the trap answer (quotient) is wrong on the example
w_c.check(R_SRC, 'printf("%d %d %d", r(17, 5), r(9, 3), r(4, 5));', "2 0 4")
R_FR = [("r(17,5)", "r(12,5)", "2"), ("r(12,5)", "r(7,5)", "2"), ("r(7,5)", "r(2,5)", "2"), ("r(2,5)", None, "2")]
assert [int(v) for *_, v in R_FR] == [c[1] for c in CR]
OPTS = [("a", "המנה " + m("a / b")), ("b", "השארית " + m("a % b")), ("c", "ההפרש " + m("a - b")),
        ("d", "המכפלה " + m("a * b")), ("e", "אף אחת מהתשובות")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לעקוב אחרי רקורסיה בעזרת טבלה."),
    P("ונלמד להבין מה פונקציה רקורסיבית מחשבת, ולא רק מה היא מחזירה על קלט אחד."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R02 · רקורסיה</div><h1>עוקבים אחרי ערכים מוחזרים</h1>'
         '<p>לעקוב אחרי רקורסיה בטבלה, ולהבין מה פונקציה רקורסיבית מחשבת בכלל.</p>', layout="title")

ex1 = Scene("table", "טבלת מעקב", [
    P(f"הנה פונקציה קטנה: {m('t')}. מה מחזירה {m('t(4)')}?", do=show("t-code"),
      say="הנה פונקציה קטנה: טִי. מה מחזירה טִי של ארבע?"),
    P("עוקבים בטבלה, בשני שלבים. **שלב ראשון: יורדים.**", do=show("c-1")),
    P(f"כותבים את {m('t(4)')} בשורה הראשונה. היא לא בסיס, אז היא תלויה ב-{m('t(3)')} ועוד שלוש.",
      do=show(*ids("tt", 0, [0, 1]), "tt-h0", "tc-m3"),
      say="כותבים את טִי של ארבע בשורה הראשונה. היא לא בסיס, אז היא תלויה בטִי של שלוש, ועוד שלוש."),
    P(f"בשורה הבאה {m('t(3)')}, שתלויה ב-{m('t(2)')}. וכך עד {m('t(1)')}.",
      do=hide("tt-h0") + show(*ids("tt", 1, [0, 1]), *ids("tt", 2, [0, 1]), *ids("tt", 3, [0, 1]), "tt-h3"),
      say="בשורה הבאה טִי של שלוש, שתלויה בטִי של שתיים. וכך עד טִי של אחת."),
    P(f"השורה האחרונה היא {m('t(0)')}: מקרה הבסיס. כאן כבר יודעים את הערך: אחת.",
      do=hide("tt-h3", "tc-m3") + show(*ids("tt", 4, [0, 1, 2]), "tt-h4", "tc-m1", "tc-m2"),
      say="השורה האחרונה היא טִי של אפס: מקרה הבסיס. כאן כבר יודעים את הערך: אחת."),
    P("**שלב שני: עולים.** ממלאים את עמודת הערכים מלמטה למעלה.", do=hide("tc-m1", "tc-m2") + show("c-2")),
    P(f"{m('t(1)')} היא {m('t(0)')} ועוד שלוש: ארבע. {m('t(2)')} היא ארבע ועוד שלוש: שבע.",
      do=hide("tt-h4") + show("tt-c3-2", "tt-c2-2", "tt-h2"),
      say="טִי של אחת היא טִי של אפס ועוד שלוש: ארבע. טִי של שתיים היא ארבע ועוד שלוש: שבע."),
    P(f"{m('t(3)')} מחזירה עשר, ו-{m('t(4)')} מחזירה שלוש עשרה.",
      do=hide("tt-h2") + show("tt-c1-2", "tt-c0-2", "tt-h0", "c-3"), hold=0.4,
      say="טִי של שלוש מחזירה עשר, וטִי של ארבע מחזירה שלוש עשרה."),
    P("שימו לב: כל שורה משתמשת רק בשורה שמתחתיה. לכן ממלאים מהבסיס כלפי מעלה, ולא מנחשים.", hold=0.5),
], stage='<div class="cc-stack">'
         f'<div id="t-code" class="h">{w_c.code("tc", T_SRC, size=30)}</div>{T_HTML}</div>',
   panel=st.card("c-1", "rule", "🔑 <b>יורדים</b>: כותבים כל קריאה ובמה היא תלויה, עד הבסיס")
         + st.card("c-2", "rule", "🔑 <b>עולים</b>: ממלאים ערכים מהבסיס למעלה")
         + st.card("c-3", "ex", m("t(4) = 1 + 3 + 3 + 3 + 3 = 13")))

ex2 = Scene("what", "מה היא מחשבת?", [
    P(f"עכשיו שאלה אחרת: לא מה מחזירה קריאה אחת, אלא מה הפונקציה {m('m')} מחשבת **בכלל**.", do=show("m-code"),
      say="עכשיו שאלה אחרת: לא מה מחזירה קריאה אחת, אלא מה הפונקציה אֶם מחשבת בכלל."),
    P(f"נעקוב אחרי {m('m(7,2)')}. בכל קריאה מורידים שתיים: שבע, חמש, שלוש, אחת.",
      do=show("sm-f0", "sm-f1", "sm-f2", "sm-f3", "sm-a3"),
      say="נעקוב אחרי אֶם של שבע ושתיים. בכל קריאה מורידים שתיים: שבע, חמש, שלוש, אחת."),
    P("אחת קטן משתיים, וזה הבסיס: מחזירים אפס.", do=show("mc-m1", "mc-m2", "sm-v3")),
    P("בדרך חזרה כל קריאה מוסיפה אחת: אחת, שתיים, שלוש.",
      do=hide("sm-a3", "mc-m1", "mc-m2") + show("sm-v2", "sm-v1", "sm-v0", "sm-a0", "mt-c0-0", "mt-c0-1")),
    P("קריאה אחת לא מספיקה כדי להבין. מציבים עוד כמה ערכים קטנים.", do=hide("sm-a0") + show("w-c1")),
    P(f"{m('m(9,3)')} מחזירה שלוש, ו-{m('m(4,5)')} מחזירה אפס, כי ארבע קטן מחמש כבר בהתחלה.",
      do=show("mt-c1-0", "mt-c1-1", "mt-c2-0", "mt-c2-1"),
      say="אֶם של תשע ושלוש מחזירה שלוש, ואֶם של ארבע וחמש מחזירה אפס, כי ארבע קטן מחמש כבר בהתחלה."),
    P(f"מה הכלל? הפונקציה סופרת כמה פעמים אפשר להוריד את {m('b')} מ-{m('a')}.", do=show("w-c2"),
      say="מה הכלל? הפונקציה סופרת כמה פעמים אפשר להוריד את בִּי מאֵיי."),
    P(f"כלומר: המנה בחילוק שלמים, {m('a / b')}.", do=show("w-c3"), say="כלומר: המנה בחילוק שלמים, אֵיי חלקי בִּי."),
    P(f"ובודקים את הכלל על ערך חדש: {m('m(17,5)')}. שבע עשרה חלקי חמש זה שלוש, והפונקציה מחזירה שלוש.",
      do=show("mt-c3-0", "mt-c3-1", "mt-h3"), hold=0.4,
      say="ובודקים את הכלל על ערך חדש: אֶם של שבע עשרה וחמש. שבע עשרה חלקי חמש זה שלוש, והפונקציה מחזירה שלוש."),
    P("הכלל מסתדר עם כל הדוגמאות. ואם ערך אחד לא היה מסתדר, היינו מחפשים כלל אחר.", do=show("w-c4"), hold=0.5),
], stage='<div class="cc-stack">'
         f'<div id="m-code" class="h">{w_c.code("mc", M_SRC, size=28)}</div>'
         '<div style="display:flex;gap:40px;align-items:center">' + wr.stack("sm", M_FR, size=26, indent=26)
         + M_TAB + '</div></div>',
   panel=st.card("w-c1", "rule", "🔑 מציבים כמה ערכים קטנים, ומחפשים כלל")
         + st.card("w-c2", "ex", f"סופרת כמה פעמים {m('b')} נכנס ב-{m('a')}")
         + st.card("w-c3", "ex", f"{m('m(a, b) = a / b')} (חילוק שלמים)")
         + st.card("w-c4", "rule", "🔑 בודקים את הכלל על ערך <b>חדש</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: מה מחזירה הפונקציה {m('r')}, עבור {m('a')} אי-שלילי ו-{m('b')} חיובי?", do=show("x-code"),
      say="שאלה בסגנון מבחן: מה מחזירה הפונקציה אָר, עבור אֵיי אי-שלילי ובִּי חיובי?"),
    P(f"היא נראית כמעט כמו {m('m')}. אבל הבדלים קטנים משנים את התשובה, אז עוקבים.",
      say="היא נראית כמעט כמו אֶם. אבל הבדלים קטנים משנים את התשובה, אז עוקבים."),
    P(f"נריץ את {m('r(17,5)')}. מורידים חמש בכל קריאה: שבע עשרה, שתים עשרה, שבע, שתיים.",
      do=show("sr-f0", "sr-f1", "sr-f2", "sr-f3", "sr-a3"),
      say="נריץ את אָר של שבע עשרה וחמש. מורידים חמש בכל קריאה: שבע עשרה, שתים עשרה, שבע, שתיים."),
    P(f"שתיים קטן מחמש. הבסיס מחזיר את {m('a')} עצמו: שתיים.", do=show("xc-m1", "xc-m2", "sr-v3"),
      say="שתיים קטן מחמש. הבסיס מחזיר את אֵיי עצמו: שתיים."),
    P("והצעד לא מוסיף כלום: כל קריאה מחזירה בדיוק את מה שחזר אליה. שתיים, עד למעלה.",
      do=hide("sr-a3", "xc-m1", "xc-m2") + show("xc-m3", "sr-v2", "sr-v1", "sr-v0", "sr-a0")),
    P("שבע עשרה חלקי חמש: שלוש, ונשארים שתיים. אז קיבלנו את השארית.", do=hide("xc-m3")),
    P(f"נבדוק על ערכים נוספים: {m('r(9,3)')} מחזירה אפס, ו-{m('r(4,5)')} מחזירה ארבע. שוב שארית.",
      do=show("x-more"),
      say="נבדוק על ערכים נוספים: אָר של תשע ושלוש מחזירה אפס, ואָר של ארבע וחמש מחזירה ארבע. שוב שארית."),
    P("התשובה: השארית בחילוק. ", do=show("q-ok-b"), hold=0.3, say="התשובה: השארית בחילוק."),
    P(f"הנימוק: כל קריאה מורידה {m('b')} עד שנשאר פחות מ-{m('b')}, ומחזירה את מה שנשאר, בלי לספור.",
      say="הנימוק: כל קריאה מורידה בִּי, עד שנשאר פחות מבִּי, ומחזירה את מה שנשאר, בלי לספור."),
    P(f"המלכודת: לזהות את המבנה של {m('m')} ולענות מנה. אבל כאן אין ועוד אחת, והבסיס מחזיר את {m('a')}.",
      do=show("q-x-a", "q-n-a"), hold=0.6,
      say="המלכודת: לזהות את המבנה של אֶם ולענות מנה. אבל כאן אין ועוד אחת, והבסיס מחזיר את אֵיי."),
], stage='<div class="cc-stack">'
         f'<div id="x-code" class="h">{w_c.code("xc", R_SRC, size=30)}</div>'
         + wr.stack("sr", R_FR, size=28, indent=34)
         + f'<div id="x-more" class="card h" dir="ltr" style="font-size:30px;direction:ltr">{m("r(9,3) = 0")}&nbsp;&nbsp;&nbsp;{m("r(4,5) = 4")}</div>'
         + '</div>',
   panel=w_c.stem(None, f"מה מחזירה הפונקציה {m('r')} עבור {m('a >= 0')} ו-{m('b > 0')}? בחרו ונמקו.")
         + st.options("q", OPTS, notes={"a": "המלכודת"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי לעקוב אחרי רקורסיה, יורדים וכותבים את הקריאות עד הבסיס.", do=show("r-1")),
    P("ואז עולים, וממלאים את הערכים מהבסיס למעלה. כל שורה משתמשת בשורה שמתחתיה.", do=show("r-2")),
    P("כדי להבין מה פונקציה מחשבת, מציבים כמה ערכים קטנים ומחפשים כלל.", do=show("r-3")),
    P("ובודקים את הכלל על ערך חדש לפני שעונים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + ttable("rt", ["קריאה", "תלויה ב-", "מחזירה"], T_CELLS).replace(' class="h" style="position:relative"', ' style="position:relative"')
         + '</div>',
   panel=st.card("r-1", "rule", "🔑 <b>יורדים</b>: קריאות עד הבסיס")
         + st.card("r-2", "rule", "🔑 <b>עולים</b>: ערכים מהבסיס למעלה")
         + st.card("r-3", "ex", "מה היא מחשבת? מציבים ערכים קטנים ומחפשים כלל")
         + st.card("r-4", "trap", "⚠️ בודקים את הכלל על ערך חדש, ולא סומכים על מבנה שנראה מוכר"))

SCENES = [title, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R02", "recursion", "עוקבים אחרי ערכים מוחזרים", SCENES, bank={})
