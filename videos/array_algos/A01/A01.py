# -*- coding: utf-8 -*-
"""A01 · סופרים איטרציות — video script (build: tools/video/vid.py A01).

Source: courses/array_algos/C01.js (goal: count how many times a loop body runs, and tell O(1) from O(n)).
Exam anchor: none from the bank. The plan assigns an original "בסגנון מבחן" question: the order of a function with an
early return. Here the return sits inside the loop body on both branches, so the loop body runs at most once: O(1)
although the loop is written up to n (bank={}).
Avoided on purpose: every quiz item of the course. C01: find() with x missing (Q1), i += 3 with n = 30 (Q2), the two
loops sum + max (Q3), i++ then i += 2 with n = 40 (Q4), a[0] + a[n-1] and the other options of Q5. The fixed
version of the exam function (scan for a negative) is not analysed, since that is option d of C01-Q5.
Worked examples (own): sum_all (n iterations), mid() = a[n/2] (O(1)); sum_even_idx with i += 2 for n = 10, 11, 1000;
show_twice: a forward and a backward loop (2n prints).
Every count comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

# ---------------------------------------------------------------- functions (verified)
SUM_SRC = """int sum_all(int* a, int n)
{
    int i, s = 0;
    for (i = 0; i < n; i++)
        s += a[i];
    return s;
}"""
MID_SRC = """int mid(int* a, int n)
{
    return a[n / 2];
}"""


def iters(start, stop, step):
    return len(range(start, stop, step))


assert [iters(0, n, 1) for n in (10, 1000, 2000)] == [10, 1000, 2000]
w_c.check(SUM_SRC, "int a[5] = {4, 1, 3, 2, 5}; printf(\"%d\", sum_all(a, 5));", "15")
w_c.check(MID_SRC, "int a[5] = {4, 1, 3, 2, 5}; printf(\"%d\", mid(a, 5));", "3")

EVEN_SRC = """int sum_even_idx(int* a, int n)
{
    int i, s = 0;
    for (i = 0; i < n; i += 2)
        s += a[i];
    return s;
}"""
EVEN_CNT = EVEN_SRC.replace("s += a[i];", "{ s += a[i]; it++; }")
A1 = [5, 2, 7, 1, 9, 4, 3, 8, 6, 0]
I1 = list(range(0, 10, 2))
assert I1 == [0, 2, 4, 6, 8] and sum(A1[i] for i in I1) == 30
assert iters(0, 10, 2) == 5 and iters(0, 11, 2) == 6 and iters(0, 1000, 2) == 500 and iters(0, 2000, 2) == 1000
w_c.check("int it = 0;\n" + EVEN_CNT,
          "int a[10] = {5, 2, 7, 1, 9, 4, 3, 8, 6, 0}; int s = sum_even_idx(a, 10); printf(\"%d %d\", s, it);", "30 5")
w_c.check("int it = 0;\n" + EVEN_CNT,
          "int a[1000] = {0}; sum_even_idx(a, 1000); int k = it; it = 0; sum_even_idx(a, 11); printf(\"%d %d\", k, it);",
          "500 6")
SUMS = [sum(A1[:i + 1:2]) for i in I1]
assert SUMS == [5, 12, 21, 24, 30]

TWICE_SRC = """void show_twice(int* a, int n)
{
    int i;
    for (i = 0; i < n; i++)
        printf("%d ", a[i]);
    for (i = n - 1; i >= 0; i--)
        printf("%d ", a[i]);
}"""
A2 = [3, 8, 1, 6, 2]
OUT2 = " ".join(map(str, A2 + A2[::-1])) + " "
w_c.check(TWICE_SRC, "int a[5] = {3, 8, 1, 6, 2}; show_twice(a, 5);", OUT2)
assert OUT2.split() == ["3", "8", "1", "6", "2", "2", "6", "1", "8", "3"] and len(OUT2.split()) == 2 * 5
assert [2 * n for n in (5, 1000, 2000)] == [10, 2000, 4000]

# exam (original, in exam style): the return is inside the loop on both branches
EX_SRC = """int has_neg(int* a, int n)
{
    int i;
    for (i = 0; i < n; i++) {
        if (a[i] < 0)
            return 1;
        else
            return 0;
    }
    return 0;
}"""


def has_neg_py(a):
    it = 0
    for i in range(len(a)):
        it += 1
        if a[i] < 0:
            return 1, it
        else:
            return 0, it
    return 0, it


for case in ([4, -1, 7], [-2, 5], [1] * 1000, list(range(-500, 500)), [3, 9, 2, -8]):
    assert has_neg_py(case)[1] == 1                          # the body runs exactly once, whatever n is
assert has_neg_py([])[1] == 0
assert has_neg_py([5, -1])[0] == 0                         # and it does not even find the -1 in {5, -1}
EX_CNT = EX_SRC.replace("if (a[i] < 0)", "it++;\n        if (a[i] < 0)")
w_c.check("int it = 0;\n" + EX_CNT,
          "int a[1000]; int k; for (k = 0; k < 1000; k++) a[k] = k + 1; has_neg(a, 1000); printf(\"%d \", it);"
          " it = 0; int b[2] = {5, -1}; int r = has_neg(b, 2); printf(\"%d %d\", r, it);", "1 0 1")
OPTS = [("o1", m("O(1)")), ("on", m("O(n)")), ("on2", m("O(n^2)")), ("olog", m("O(log n)"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לספור כמה פעמים רצה לולאה."),
    P("ככה נדע אם זמן הריצה קבוע, או שהוא גדל יחד עם גודל המערך."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם מלכודת קטנה.", hold=0.4),
], stage='<div class="kicker">A01 · אלגוריתמי מערכים יעילים</div><h1>סופרים איטרציות</h1>'
         '<p>לספור כמה פעמים רץ גוף של לולאה, ולקבוע אם זמן הריצה קבוע או לינארי.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("סיבוכיות זמן לא נמדדת בשניות. **סופרים פעולות**, כתלות בגודל הקלט.", do=show("i-c1")),
    P(f"במערך, גודל הקלט הוא מספר האיברים, ומסמנים אותו {m('n')}.", do=show("i-sum"),
      say="במערך, גודל הקלט הוא מספר האיברים, ומסמנים אותו באות אֶן."),
    P(f"כאן גוף הלולאה רץ פעם אחת לכל {m('i')} מאפס עד {m('n - 1')}: בדיוק {m('n')} פעמים.",
      do=show("is-m4", "it-r0", "it-r1", "it-r2"),
      say="כאן גוף הלולאה רץ פעם אחת לכל אַיי, מאפס עד אֶן פחות אחת: בדיוק אֶן פעמים."),
    P("כשמכפילים את גודל המערך, גם מספר הפעולות מוכפל. זה **סדר גודל לינארי**.", do=show("i-c2"),
      say="כשמכפילים את גודל המערך, גם מספר הפעולות מוכפל. זה סדר גודל לינארי, אוֹ של אֶן."),
    P(f"לעומת זאת, {m('mid')} ניגשת לתא אחד באמצע. בלי לולאה בכלל.", do=hide("is-m4") + show("i-mid"),
      say="לעומת זאת, הפונקציה מִיד ניגשת לתא אחד באמצע. בלי לולאה בכלל."),
    P("גם במערך של עשרה איברים, וגם במערך של מיליון: פעולה אחת.", do=show("i-c3"),
      say="גם במערך של עשרה איברים, וגם במערך של מיליון: פעולה אחת. זה אוֹ של אחת, זמן קבוע."),
    P("השאלה תמיד: **מה קורה למספר הפעולות כשמכפילים את גודל הקלט?**", do=show("i-c4"), hold=0.5),
], stage='<div class="cc-stack">'
         f'<div id="i-sum" class="h">{w_c.code("is", SUM_SRC, size=28)}</div>'
         + wa.tab("it", ["<code>n</code>", "איטרציות"], [[10, 10], [1000, 1000], [2000, 2000]], size=28)
         + f'<div id="i-mid" class="h">{w_c.code("im", MID_SRC, size=28)}</div></div>',
   panel=st.card("i-c1", "rule", "🔑 סופרים <b>פעולות</b>, לא שניות")
         + st.card("i-c2", "ex", f"{m('n')} איטרציות: {m('O(n)')}, לינארי")
         + st.card("i-c3", "ex", f"מספר קבוע של פעולות: {m('O(1)')}")
         + st.card("i-c4", "rule", f"🔑 מכפילים את {m('n')}: מה קורה לכמות?"))

E1_TAB = wa.tab("et", ["<code>n</code>", "ערכי <code>i</code>", "איטרציות"],
                [[10, "0, 2, 4, 6, 8", 5], [11, "0, 2, ..., 10", 6], [1000, "0, 2, ..., 998", 500],
                 [2000, "0, 2, ..., 1998", 1000]], size=26)
ex1 = Scene("ex1", "קפיצה של שתיים", [
    P(f"הלולאה הזו מתקדמת בקפיצות של שתיים: {m('i += 2')}. היא סוכמת את האיברים במקומות הזוגיים.",
      do=show("e1-m3"), say="הלולאה הזו מתקדמת בקפיצות של שתיים. היא סוכמת את האיברים במקומות הזוגיים."),
    P(f"ניקח מערך של עשרה איברים. בהתחלה {m('i')} שווה אפס.", do=show("a1-h0", "a1-i0"),
      say="ניקח מערך של עשרה איברים. בהתחלה אַיי שווה אפס."),
    P(f"אחרי כל איטרציה {m('i')} גדל בשתיים: שתיים, ארבע, שש, שמונה.",
      do=hide("a1-i0") + show("a1-h2", "a1-h4", "a1-h6", "a1-h8", "a1-i8"),
      say="אחרי כל איטרציה אַיי גדל בשתיים: שתיים, ארבע, שש, שמונה."),
    P(f"אחר כך {m('i')} שווה עשר, והתנאי {m('i < n')} כבר לא מתקיים. הלולאה נעצרת.",
      do=show("e1-c1"), say="אחר כך אַיי שווה עשר, והתנאי אַיי קטן מאֶן כבר לא מתקיים. הלולאה נעצרת."),
    P("ספרנו חמש איטרציות. חצי מגודל המערך.", do=show("et-r0")),
    P(f"זהירות כש-{m('n')} אי-זוגי: עבור אחת עשרה, גם {m('i')} שווה עשר נכנס. שש איטרציות.",
      do=show("et-r1"), say="זהירות כשאֶן אי-זוגי: עבור אחת עשרה, גם אַיי שווה עשר נכנס ללולאה. שש איטרציות."),
    P("עבור אלף איברים, חמש מאות איטרציות. ועבור אלפיים, אלף.", do=show("et-r2", "et-r3")),
    P(f"הכפלנו את {m('n')}, ומספר האיטרציות הוכפל. אז זה עדיין **לינארי**.", do=show("e1-c2"),
      say="הכפלנו את אֶן, ומספר האיטרציות הוכפל. אז זה עדיין לינארי, אוֹ של אֶן."),
    P("הקפיצה חוסכת חצי מהעבודה, אבל חצי הוא רק קבוע. וקבועים **לא משנים** את סדר הגודל.",
      do=show("e1-c3"), hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("e1", EVEN_SRC, size=26)
         + wa.arr("a1", A1, ptrs=[("i", "bot")], size=32) + E1_TAB + '</div>',
   panel=st.card("e1-c1", "ex", f"{m('i = 0, 2, 4, 6, 8')}: חמש איטרציות")
         + st.card("e1-c2", "ex", f"בערך {m('n / 2')} איטרציות: {m('O(n)')}")
         + st.card("e1-c3", "rule", "🔑 קבועים נופלים: חצי, פי שתיים, פי שלוש"))

ex2 = Scene("ex2", "שתי לולאות ברצף", [
    P("עכשיו שתי לולאות, אחת אחרי השנייה. הראשונה מדפיסה את המערך מההתחלה לסוף.", do=show("e2-m3", "e2-m4")),
    P("השנייה מתחילה אחרי שהראשונה נגמרה, ומדפיסה אותו מהסוף להתחלה.",
      do=hide("e2-m3", "e2-m4") + show("e2-m5", "e2-m6")),
    P("על מערך של חמישה איברים, כל לולאה מדפיסה חמישה מספרים.", do=hide("e2-m5", "e2-m6") + show("a2", "o2")),
    P("סך הכול עשר הדפסות: חמש ועוד חמש.", do=show("e2-c1")),
    P(f"באופן כללי: {m('n')} ועוד {m('n')}, כלומר {m('2n')}. לולאות **ברצף** מחברים.", do=show("e2-c2"),
      say="באופן כללי: אֶן ועוד אֶן, כלומר שתיים אֶן. לולאות ברצף, מחברים."),
    P(f"והשתיים שלפני ה-{m('n')} הוא שוב קבוע. אז גם הפונקציה הזו לינארית.", do=show("e2-c3"),
      say="והשתיים שלפני האֶן הוא שוב קבוע. אז גם הפונקציה הזו לינארית, אוֹ של אֶן."),
    P("שימו לב: לולאה אחרי לולאה זה לא לולאה בתוך לולאה. שם כבר מכפילים, ונראה את זה בשלב הבא.", hold=0.5),
], stage='<div class="cc-stack">' + w_c.code("e2", TWICE_SRC, size=27)
         + wa.arr("a2", A2, size=34, hidden=True) + w_c.out("o2", OUT2.strip(), size=32) + '</div>',
   panel=st.card("e2-c1", "ex", m("5 + 5 = 10") + " הדפסות")
         + st.card("e2-c2", "rule", f"🔑 לולאות ברצף: {m('n + n = 2n')}")
         + st.card("e2-c3", "ex", f"{m('2n')} הוא {m('O(n)')}"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה סדר הגודל של זמן הריצה, במקרה הגרוע?", do=show("x-code")),
    P(f"במבט ראשון רואים לולאה עד {m('n')}, ורוצים לענות לינארי.", do=show("xc-m3", "q-n-on"),
      say="במבט ראשון רואים לולאה עד אֶן, ורוצים לענות לינארי."),
    P("אבל בואו נעקוב אחרי האיטרציה הראשונה, כש-" + m("i") + " שווה אפס.", do=hide("xc-m3") + show("xa-h0"),
      say="אבל בואו נעקוב אחרי האיטרציה הראשונה, כשאַיי שווה אפס."),
    P(f"אם {m('a[0]')} שלילי, הפונקציה מחזירה אחת. ואם לא, כמו כאן, נכנסים ל-{m('else')}, ומחזירים אפס.",
      do=show("xc-m4", "xc-m5", "xc-m6", "xc-m7"),
      say="אם האיבר הראשון שלילי, הפונקציה מחזירה אחת. ואם לא, כמו כאן, נכנסים לאֶלְס, ומחזירים אפס."),
    P(f"בשני המקרים יש {m('return')}. הפונקציה יוצאת כבר באיטרציה הראשונה.", do=show("xc-x5", "xc-x7"),
      say="בשני המקרים יש רִיטֶרְן. הפונקציה יוצאת כבר באיטרציה הראשונה."),
    P(f"ה-{m('i++')} לא מגיע אף פעם. גוף הלולאה רץ לכל היותר פעם אחת, בכל גודל מערך.",
      do=hide("xc-m4", "xc-m5", "xc-m6", "xc-m7") + show("xa-r1", "xa-r2", "xa-r3", "xa-r4", "xa-r5"),
      say="הקידום של אַיי לא מגיע אף פעם. גוף הלולאה רץ לכל היותר פעם אחת, בכל גודל מערך."),
    P("ובדקנו בהרצה: גם על מערך של אלף איברים, איטרציה אחת בלבד.", do=show("x-c1")),
    P("אז אין קלט שגורם לה לעבוד יותר. התשובה: זמן קבוע.", do=show("q-ok-o1"), hold=0.3,
      say="אז אין קלט שגורם לה לעבוד יותר. התשובה: אוֹ של אחת, זמן קבוע."),
    P("ריבועי ולוגריתמי לא מתאימים: אין כאן לולאה מקוננת, ואין חלוקה בשתיים.",
      do=show("q-x-on2", "q-x-olog", "q-x-on")),
    P("והערה צדדית: בגלל זה הפונקציה גם לא עושה את מה ששמה מבטיח. היא בודקת רק את האיבר הראשון.",
      do=show("x-c2")),
    P(f"המלכודת: לקבוע סדר גודל לפי הכותרת של הלולאה. סופרים כמה פעמים הגוף **באמת** רץ.", do=show("x-c3"),
      hold=0.6),
], stage='<div class="cc-stack">'
         f'<div id="x-code" class="h">{w_c.code("xc", EX_SRC, size=25)}</div>'
         + wa.arr("xa", [4, 7, 2, -5, 8, 1], size=30)
         + st.card("x-c3", "rule", "🔑 סופרים ריצות של הגוף, לא את הכותרת") + '</div>',
   panel=w_c.stem(None, f"מה סדר הגודל של זמן הריצה של {m('has_neg')} במקרה הגרוע?")
         + st.options("q", OPTS, notes={"on": "המלכודת"})
         + st.card("x-c1", "ex", "הרצה על 1000 איברים: איטרציה אחת")
         + st.card("x-c2", "trap", f"⚠️ על {m('{5, -1}')} היא מחזירה 0"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: סדר גודל עונה על השאלה כמה פעולות, כשהקלט גדל.", do=show("r-1")),
    P(f"לולאה שרצה עד {m('n')}, גם בקפיצות קבועות, היא לינארית. וקבועים נופלים.", do=show("r-2"),
      say="לולאה שרצה עד אֶן, גם בקפיצות קבועות, היא לינארית. וקבועים נופלים."),
    P("לולאות ברצף מחברים, ושוב מקבלים לינארי.", do=show("r-3")),
    P("ותמיד בודקים כמה פעמים הגוף באמת רץ, במקרה הגרוע. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + wa.tab("rt", ["קוד", "פעולות", "סדר גודל"],
                                           [["<code>a[n / 2]</code>", "1", "<code>O(1)</code>"],
                                            ["<code>i++</code> עד <code>n</code>", "<code>n</code>", "<code>O(n)</code>"],
                                            ["<code>i += 2</code> עד <code>n</code>", "<code>n / 2</code>", "<code>O(n)</code>"],
                                            ["שתי לולאות ברצף", "<code>2n</code>", "<code>O(n)</code>"]],
                                           size=30, hidden=False, raw=True) + '</div>',
   panel=st.card("r-1", "rule", "🔑 סופרים פעולות כתלות ב-" + m("n"))
         + st.card("r-2", "ex", f"קפיצה קבועה: עדיין {m('O(n)')}")
         + st.card("r-3", "ex", f"ברצף: {m('n + n')}, מחברים")
         + st.card("r-4", "trap", "⚠️ גוף הלולאה, במקרה הגרוע"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A01", "array_algos", "סופרים איטרציות", SCENES, bank={})
