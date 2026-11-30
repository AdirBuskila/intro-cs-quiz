# -*- coding: utf-8 -*-
"""A02 · לולאות מקוננות ולולאות שמחצות — video script (build: tools/video/vid.py A02).

Source: courses/array_algos/C02.js (goal: the order of a loop inside a loop, of a loop that multiplies or divides its
counter, and of a combination). Exam anchor: none from the bank; the plan assigns an original "בסגנון מבחן" question
(bank={}): an outer loop that doubles i and an inner loop up to i. The inner counts are 1 + 2 + 4 + ... < 2n, so the
total is O(n), not O(n log n) (the trap: multiplying log n outer iterations by "up to n").
Avoided on purpose: every quiz item of the course. C02: j < i with n = 10 (45, Q1) and its order (Q2), i *= 2 up to
n = 1024 (10, Q3), an inner loop up to 5 (Q4), n*n + n (Q5). The closed form n(n-1)/2 is never shown; the triangle
example here starts the inner loop at j = i (n + (n-1) + ... + 1, 21 for n = 6) and is counted cell by cell.
Worked examples (own): count_greater over all pairs (n*n, 16 for n = 4); the triangle j = i..n-1 for n = 6 (21);
halving i = n, n/2, ... for n = 100 (7) and n = 200 (8); n times a halving loop for n = 8 (32).
Every count comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

# ---------------------------------------------------------------- functions (verified)
SQ_SRC = """int count_greater(int* a, int n)
{
    int i, j, c = 0;
    for (i = 0; i < n; i++)
        for (j = 0; j < n; j++)
            if (a[i] > a[j])
                c++;
    return c;
}"""
SQ_CNT = SQ_SRC.replace("if (a[i] > a[j])", "if (++it && a[i] > a[j])")


def sq(n):
    return sum(1 for i in range(n) for j in range(n))


assert sq(4) == 16 and sq(1000) == 1_000_000 and sq(2000) == 4_000_000
w_c.check("int it = 0;\n" + SQ_CNT, "int a[4] = {6, 2, 9, 4}; int c = count_greater(a, 4); printf(\"%d %d\", c, it);",
          "6 16")
assert sum(1 for x in [6, 2, 9, 4] for y in [6, 2, 9, 4] if x > y) == 6

TRI_SRC = """int c = 0;
void tri(int n)
{
    int i, j;
    for (i = 0; i < n; i++)
        for (j = i; j < n; j++)
            c++;
}"""


def tri(n):
    return sum(1 for i in range(n) for j in range(i, n))


ROWS6 = [len(range(i, 6)) for i in range(6)]
assert ROWS6 == [6, 5, 4, 3, 2, 1] and tri(6) == 21 == sum(ROWS6)
assert tri(1000) == 500500 and tri(2000) == 2001000
assert 3.99 < tri(2000) / tri(1000) < 4.01 and 2 * tri(1000) > 1000 ** 2      # about half of n*n, x4 when n doubles
w_c.check(TRI_SRC, "tri(6); printf(\"%d \", c); c = 0; tri(1000); printf(\"%d\", c);", "21 500500")

HALF_SRC = """int c = 0;
void halve(int n)
{
    int i;
    for (i = n; i > 0; i /= 2)
        c++;
}"""


def halve_vals(n):
    out, i = [], n
    while i > 0:
        out.append(i)
        i //= 2
    return out


assert halve_vals(100) == [100, 50, 25, 12, 6, 3, 1] and len(halve_vals(200)) == 8
assert len(halve_vals(1_000_000)) == 20 and len(halve_vals(2_000_000)) == 21
w_c.check(HALF_SRC, "halve(100); printf(\"%d \", c); c = 0; halve(200); printf(\"%d \", c);"
          " c = 0; halve(1000000); printf(\"%d\", c);", "7 8 20")

NLOG_SRC = """int c = 0;
void mix(int n)
{
    int i, j;
    for (i = 0; i < n; i++)
        for (j = n; j > 0; j /= 2)
            c++;
}"""
assert halve_vals(8) == [8, 4, 2, 1] and 8 * len(halve_vals(8)) == 32
assert 1000 * len(halve_vals(1000)) == 10000
w_c.check(NLOG_SRC, "mix(8); printf(\"%d \", c); c = 0; mix(1000); printf(\"%d\", c);", "32 10000")

# exam (original, in exam style): outer doubling, inner up to i
EX_SRC = """int f(int n)
{
    int i, j, c = 0;
    for (i = 1; i < n; i *= 2)
        for (j = 0; j < i; j++)
            c++;
    return c;
}"""


def f_py(n):
    c, i, inner = 0, 1, []
    while i < n:
        inner.append(i)
        c += len(range(i))
        i *= 2
    return c, inner


assert f_py(16) == (15, [1, 2, 4, 8])
assert f_py(1000)[0] == 1023 and f_py(2000)[0] == 2047
for n in range(2, 5000):
    assert n / 2 <= f_py(n)[0] < 2 * n                       # linear: between n/2 and 2n for every n
w_c.check(EX_SRC, "printf(\"%d %d %d\", f(16), f(1000), f(2000));", "15 1023 2047")
OPTS = [("olog", m("O(log n)")), ("on", m("O(n)")), ("onlog", m("O(n log n)")), ("on2", m("O(n^2)"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור לולאה בתוך לולאה, ולולאה שהמונה שלה מוכפל או נחצה."),
    P("נראה מתי מכפילים, מתי מחברים, ומאיפה מגיע הלוגריתם."),
    P("ובסוף נפתור שאלה בסגנון מבחן, שבה התשובה המתבקשת היא דווקא הלא נכונה.", hold=0.4),
], stage='<div class="kicker">A02 · אלגוריתמי מערכים יעילים</div><h1>לולאות מקוננות ולולאות שמחצות</h1>'
         '<p>סדר גודל של לולאה בתוך לולאה, של לולאה שמכפילה או מחצה את המונה, ושל שילוב ביניהן.</p>', layout="title")

idea = Scene("idea", "לולאה בתוך לולאה", [
    P("הפונקציה הזו משווה כל איבר לכל איבר, וסופרת כמה פעמים הראשון גדול מהשני.", do=show("i-code")),
    P(f"החיצונית רצה {m('n')} פעמים. ובכל אחת מהן, הפנימית רצה מההתחלה, עוד {m('n')} פעמים.",
      do=show("ic-m3", "ic-m4"),
      say="החיצונית רצה אֶן פעמים. ובכל אחת מהן, הפנימית רצה מההתחלה, עוד אֶן פעמים."),
    P(f"נצייר טבלה: שורה לכל {m('i')}, ועמודה לכל {m('j')}. כל משבצת היא ריצה אחת של הגוף.",
      do=hide("ic-m3", "ic-m4") + show("g1"), say="נצייר טבלה: שורה לכל אַיי, ועמודה לכל גֵ'יי. כל משבצת היא ריצה אחת של הגוף."),
    P(f"עבור {m('n')} שווה ארבע: ארבע שורות של ארבע. שש עשרה ריצות.",
      do=show(*[f"g1-{r}-{c}" for r in range(4) for c in range(4)]) + show("i-c1"),
      say="עבור אֶן שווה ארבע: ארבע שורות של ארבע. שש עשרה ריצות."),
    P(f"באופן כללי {m('n')} כפול {m('n')}: לולאה **בתוך** לולאה, מכפילים.", do=show("i-c2"),
      say="באופן כללי אֶן כפול אֶן: לולאה בתוך לולאה, מכפילים. זה אוֹ של אֶן בריבוע."),
    P("עבור אלף איברים זה מיליון השוואות. ועבור אלפיים, ארבעה מיליון.", do=show("i-c3")),
    P("הכפלנו את גודל הקלט, והעבודה גדלה פי ארבע. זה הסימן של סדר גודל ריבועי.", hold=0.5),
], stage='<div class="aa-row2">'
         f'<div id="i-code" class="h">{w_c.code("ic", SQ_SRC, size=25)}</div>'
         + wa.grid("g1", 4, 4, size=40, hidden=True) + '</div>',
   panel=st.card("i-c1", "ex", m("4 · 4 = 16") + " ריצות")
         + st.card("i-c2", "rule", f"🔑 בתוך: מכפילים. {m('n · n')} הוא {m('O(n^2)')}")
         + st.card("i-c3", "ex", f"{m('n = 1000')}: מיליון<br>{m('n = 2000')}: ארבעה מיליון"))

TRI_CELLS = [f"g2-{r}-{c}" for r in range(6) for c in range(r, 6)]
ex1 = Scene("ex1", "פנימית שתלויה ב-i", [
    P(f"עכשיו הפנימית לא מתחילה מאפס, אלא מ-{m('i')}. אז בכל שורה היא רצה פחות.", do=show("e1-m5"),
      say="עכשיו הפנימית לא מתחילה מאפס, אלא מאַיי. אז בכל שורה היא רצה פחות."),
    P(f"כש-{m('i')} שווה אפס, {m('j')} עובר על כל שש העמודות.", do=show(*TRI_CELLS[:6]),
      say="כשאַיי שווה אפס, גֵ'יי עובר על כל שש העמודות."),
    P(f"כש-{m('i')} שווה אחת, {m('j')} מתחיל מאחת: חמש ריצות.", do=show(*TRI_CELLS[6:11]),
      say="כשאַיי שווה אחת, גֵ'יי מתחיל מאחת: חמש ריצות."),
    P("וכך הלאה: ארבע, שלוש, שתיים, ובשורה האחרונה ריצה אחת.", do=show(*TRI_CELLS[11:])),
    P("נקבל משולש: שש ועוד חמש ועוד ארבע ועוד שלוש ועוד שתיים ועוד אחת. עשרים ואחת.", do=show("e1-c1")),
    P("מתוך שלושים ושש משבצות, המשולש ממלא קצת יותר מחצי.", do=show("e1-c2")),
    P("ואם נכפיל את גודל הקלט, גם המשולש יגדל פי ארבע בערך. אז זה עדיין **ריבועי**.", do=show("e1-c3"),
      say="ואם נכפיל את גודל הקלט, גם המשולש יגדל פי ארבע בערך. אז זה עדיין ריבועי, אוֹ של אֶן בריבוע."),
    P("כשהפנימית תלויה במונה של החיצונית, סוכמים שורה אחרי שורה. חצי ריבוע, זה עדיין ריבוע.", hold=0.5),
], stage='<div class="aa-row2">' + w_c.code("e1", TRI_SRC, size=25) + wa.grid("g2", 6, 6, size=34) + '</div>',
   panel=st.card("e1-c1", "ex", m("6 + 5 + 4 + 3 + 2 + 1 = 21"))
         + st.card("e1-c2", "ex", m("21") + " מתוך " + m("6 · 6 = 36") + ": בערך חצי")
         + st.card("e1-c3", "rule", f"🔑 חצי מ-{m('n^2')} הוא עדיין {m('O(n^2)')}"))

HT = wa.tab("ht", ["<code>n</code>", "איטרציות"], [[100, 7], [200, 8], ["1000000", 20], ["2000000", 21]], size=28)
ex2 = Scene("ex2", "לולאה שמחצה", [
    P(f"לולאה מסוג אחר: {m('i')} מתחיל ב-{m('n')}, ובכל צעד **נחצה** בשתיים.", do=show("e2-m4"),
      say="לולאה מסוג אחר: אַיי מתחיל באֶן, ובכל צעד נחצה בשתיים."),
    P(f"עבור מאה: מאה, חמישים, עשרים וחמש, שתים עשרה, שש, שלוש, אחת.", do=show("hv"),
      say="עבור מאה: מאה, חמישים, עשרים וחמש, שתים עשרה, שש, שלוש, אחת."),
    P(f"אחר כך אחת חלקי שתיים בחלוקת שלמים זה אפס, והלולאה נעצרת. שבע איטרציות.", do=show("ht-r0"),
      say="אחר כך, אחת חלקי שתיים בחלוקה של שלמים זה אפס, והלולאה נעצרת. שבע איטרציות."),
    P("עבור מאתיים: רק שמונה. הכפלה של הקלט הוסיפה איטרציה **אחת**.", do=show("ht-r1")),
    P("ועבור מיליון: עשרים בלבד. כמה פעמים אפשר לחצות את המספר עד שמגיעים לאחת.", do=show("ht-r2", "ht-r3")),
    P("זה הלוגריתם בבסיס שתיים. לולאה שמחצה, או שמכפילה, היא לוגריתמית.", do=show("e2-c1"),
      say="זה הלוגריתם בבסיס שתיים. לולאה שמחצה, או שמכפילה, היא אוֹ של לוֹג אֶן."),
    P(f"ועכשיו נשים לולאה כזו **בתוך** לולאה רגילה עד {m('n')}.", do=hide("e2-m4") + show("e2b", "e2b-m5"),
      say="ועכשיו נשים לולאה כזו בתוך לולאה רגילה עד אֶן."),
    P("עבור שמונה, הפנימית רצה ארבע פעמים: שמונה, ארבע, שתיים, אחת. וזה קורה שמונה פעמים.", do=show("e2-c2")),
    P(f"שמונה כפול ארבע, שלושים ושתיים. באופן כללי {m('n')} כפול לוג {m('n')}.", do=show("e2-c3"), hold=0.5,
      say="שמונה כפול ארבע, שלושים ושתיים. באופן כללי, אֶן כפול לוֹג אֶן. זה אוֹ של אֶן לוֹג אֶן."),
], stage='<div class="cc-stack">'
         '<div class="aa-row2">' + w_c.code("e2", HALF_SRC, size=24)
         + f'<div id="e2b" class="h">{w_c.code("e2b", NLOG_SRC, size=24)}</div></div>'
         + wa.arr("hv", [100, 50, 25, 12, 6, 3, 1], size=30, idx=False, hidden=True) + HT + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 חוצים בכל צעד: {m('O(log n)')}")
         + st.card("e2-c2", "ex", m("8, 4, 2, 1") + ": ארבע ריצות, שמונה פעמים")
         + st.card("e2-c3", "rule", f"🔑 {m('n')} פעמים {m('log n')}: {m('O(n log n)')}"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה סדר הגודל של הפונקציה? בחרו ונמקו.", do=show("x-code")),
    P(f"החיצונית מכפילה את {m('i')}: אחת, שתיים, ארבע, שמונה. היא רצה בערך לוג {m('n')} פעמים.",
      do=show("xc-m3"), say="החיצונית מכפילה את אַיי: אחת, שתיים, ארבע, שמונה. היא רצה בערך לוֹג אֶן פעמים."),
    P(f"והפנימית רצה עד {m('i')}, ו-{m('i')} יכול להגיע כמעט ל-{m('n')}.", do=hide("xc-m3") + show("xc-m4"),
      say="והפנימית רצה עד אַיי, ואַיי יכול להגיע כמעט עד אֶן."),
    P("אז מתפתים לכפול את שתי הלולאות, ולענות את התשובה הזו.", do=show("q-n-onlog"),
      say="אז מתפתה לכפול: לוֹג אֶן כפול אֶן, ולענות אוֹ של אֶן לוֹג אֶן."),
    P("אבל הפנימית לא רצה כל פעם עד הסוף. בואו נספור, עבור שש עשרה.", do=hide("xc-m4") + show("xt")),
    P("החיצונית רצה ארבע פעמים, והפנימית רצה אחת, שתיים, ארבע, ושמונה.", do=show(*[f"xr-g{k}" for k in range(4)])),
    P("סך הכול חמש עשרה ריצות. פחות משש עשרה.", do=show("x-c1")),
    P(f"וזה תמיד כך: כל איבר בסכום הוא חצי מהבא אחריו. כל הסכום קטן מפעמיים {m('n')}.", do=show("x-c2"),
      say="וזה תמיד כך: כל איבר בסכום הוא חצי מהבא אחריו. כל הסכום קטן מפעמיים אֶן."),
    P("בהרצה: עבור אלף, אלף עשרים ושלוש ריצות. ועבור אלפיים, אלפיים ארבעים ושבע. גדל פי שתיים.", do=show("x-c3")),
    P("אז התשובה: סדר גודל לינארי.", do=show("q-ok-on"), hold=0.3, say="אז התשובה: אוֹ של אֶן, לינארי."),
    P("המלכודת: לכפול את מספר הריצות של החיצונית במקסימום של הפנימית. כשהפנימית משתנה, **סוכמים**.",
      do=show("q-x-onlog", "q-x-on2", "q-x-olog"), hold=0.6),
], stage='<div class="cc-stack">'
         f'<div id="x-code" class="h">{w_c.code("xc", EX_SRC, size=26)}</div>'
         + f'<div id="xt" class="h">' + wa.arr("xr", [1, 2, 4, 8], size=34, idx=False) + '</div>'
         + st.card("x-c2", "rule", f"🔑 {m('1 + 2 + 4 + ... < 2n')}")
         + st.card("x-c3", "ex", m("f(1000) = 1023, f(2000) = 2047")) + '</div>',
   panel=w_c.stem(None, f"מה סדר הגודל של {m('f(n)')}? בחרו ונמקו.")
         + st.options("q", OPTS, notes={"onlog": "המלכודת"})
         + st.card("x-c1", "ex", m("1 + 2 + 4 + 8 = 15")))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: לולאה בתוך לולאה, שתיהן עד {m('n')}: מכפילים, וזה ריבועי.", do=show("r-1"),
      say="לסיכום: לולאה בתוך לולאה, שתיהן עד אֶן: מכפילים, וזה אוֹ של אֶן בריבוע."),
    P("פנימית שתלויה במונה של החיצונית: סוכמים שורה אחרי שורה.", do=show("r-2")),
    P(f"מונה שנחצה או מוכפל בכל צעד: לוגריתמי. ובתוך לולאה רגילה, {m('n log n')}.", do=show("r-3"),
      say="מונה שנחצה או מוכפל בכל צעד: אוֹ של לוֹג אֶן. ובתוך לולאה רגילה, אֶן לוֹג אֶן."),
    P("ולפני שמכפילים, בודקים עד כמה הפנימית באמת רצה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + wa.tab("rt", ["מבנה", "ריצות", "סדר גודל"],
                                           [["בתוך, שתיהן עד <code>n</code>", "<code>n · n</code>", "<code>O(n^2)</code>"],
                                            ["פנימית מ-<code>i</code>", "<code>n + ... + 1</code>", "<code>O(n^2)</code>"],
                                            ["<code>i /= 2</code>", "<code>log n</code>", "<code>O(log n)</code>"],
                                            ["<code>n</code> פעמים <code>i /= 2</code>", "<code>n · log n</code>", "<code>O(n log n)</code>"]],
                                           size=29, hidden=False, raw=True) + '</div>',
   panel=st.card("r-1", "rule", "🔑 בתוך: מכפילים")
         + st.card("r-2", "ex", "פנימית משתנה: סוכמים")
         + st.card("r-3", "ex", f"חוצים: {m('log n')}")
         + st.card("r-4", "trap", "⚠️ כמה הפנימית <b>באמת</b> רצה?"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A02", "array_algos", "לולאות מקוננות ולולאות שמחצות", SCENES, bank={})
