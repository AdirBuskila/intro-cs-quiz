# -*- coding: utf-8 -*-
"""A05 · שני מצביעים משני הקצוות — video script (build: tools/video/vid.py A05).

Source: courses/array_algos/C05.js (goal: walk an array with two indices that approach each other, and explain why
that is O(n)). Exam anchor: 19A-A-Q5 (is there x in a and y in b with x + y = d; O(n log n); the arrays may be
reordered), an open question (bank key None) no guided quiz uses. Solved here with two pointers after sorting both
arrays; the official solution (sort b, binary-search d - a[i] for every i) is named as the other valid way.
Avoided on purpose: every quiz item of the course. C05: {1,3,4,6,9,11} with k = 15 (Q1), {2,5,8,12,30} with k = 14 (Q2),
the is_pal bug size-2-i (Q4), the loop condition of has_pair (Q5: the pair-search code is never shown, so `<` vs `<=`
is not answered; the reverse loop works with either). C07-Q1/Q4 (choosing two pointers for one sorted array, n-1 steps)
are not discussed.
Worked examples (own): reverse {4,8,15,16,23,42} in place (3 swaps); pair with sum 10 in {1,2,3,5,8,13}
(14 > 10, 9 < 10, 10: found in 3 steps).
Every value comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

# ---------------------------------------------------------------- functions (verified)
REV_SRC = """void reverse(int* a, int n)
{
    int lo = 0, hi = n - 1, t;
    while (lo < hi) {
        t = a[lo];
        a[lo] = a[hi];
        a[hi] = t;
        lo++;
        hi--;
    }
}"""
A1 = [4, 8, 15, 16, 23, 42]


def rev(a):
    a, lo, hi, swaps = list(a), 0, len(a) - 1, []
    while lo < hi:
        a[lo], a[hi] = a[hi], a[lo]
        swaps.append((lo, hi))
        lo += 1
        hi -= 1
    return a, swaps


R1, S1 = rev(A1)
assert R1 == A1[::-1] and S1 == [(0, 5), (1, 4), (2, 3)]
assert len(rev(list(range(7)))[1]) == 3 and len(rev(list(range(1000)))[1]) == 500
w_c.check(REV_SRC, "int a[6] = {4, 8, 15, 16, 23, 42}; int i; reverse(a, 6); for (i = 0; i < 6; i++) printf(\"%d \", a[i]);",
          "42 23 16 15 8 4 ")
RV = [[A1[k], R1[k]] for k in range(6)]

A2, K2 = [1, 2, 3, 5, 8, 13], 10


def pair(a, k):
    lo, hi, log = 0, len(a) - 1, []
    while lo < hi:
        s = a[lo] + a[hi]
        log.append((lo, hi, s))
        if s == k:
            return 1, log
        if s < k:
            lo += 1
        else:
            hi -= 1
    return 0, log


F2, L2 = pair(A2, K2)
assert F2 == 1 and L2 == [(0, 5, 14), (0, 4, 9), (1, 4, 10)]
import random
rng = random.Random(5)
for _ in range(500):                                    # same answer as checking every pair, at most n-1 steps
    a = sorted(rng.randint(-15, 15) for _ in range(rng.randint(0, 9)))
    k = rng.randint(-20, 20)
    f, log = pair(a, k)
    assert f == int(any(a[i] + a[j] == k for i in range(len(a)) for j in range(i + 1, len(a))))
    assert len(log) <= max(0, len(a) - 1)

# exam 19A-A-Q5
Q = BANK["19A-A-Q5"]
assert "{12,2,14,2}" in Q["question"] and "{15,11,2,8}" in Q["question"] and "d=23" in Q["question"]
assert "n\\log n" in Q["question"] and "binary_search" in Q["solution"]
EX_SRC = """int is_sum(int* a, int* b, int n, int d)
{
    int i = 0, j = n - 1;
    merge_sort(a, 0, n - 1);
    merge_sort(b, 0, n - 1);
    while (i < n && j >= 0) {
        if (a[i] + b[j] == d)
            return 1;
        if (a[i] + b[j] < d)
            i++;
        else
            j--;
    }
    return 0;
}"""
MS = """void merge_sort(int* x, int lo, int hi)
{ int p, q, t; for (p = lo + 1; p <= hi; p++) for (q = p; q > lo && x[q - 1] > x[q]; q--) { t = x[q]; x[q] = x[q - 1]; x[q - 1] = t; } }
"""


def is_sum(a, b, d):
    a, b = sorted(a), sorted(b)
    i, j, log = 0, len(b) - 1, []
    while i < len(a) and j >= 0:
        s = a[i] + b[j]
        log.append((i, j, s))
        if s == d:
            return 1, log
        if s < d:
            i += 1
        else:
            j -= 1
    return 0, log


XA, XB = [12, 2, 14, 2], [15, 11, 2, 8]
assert sorted(XA) == [2, 2, 12, 14] and sorted(XB) == [2, 8, 11, 15]
R23, L23 = is_sum(XA, XB, 23)
assert R23 == 1 and L23 == [(0, 3, 17), (1, 3, 17), (2, 3, 27), (2, 2, 23)]
assert is_sum(XA, XB, 5)[0] == 0
for _ in range(500):
    n = rng.randint(1, 8)
    a, b = [rng.randint(-10, 10) for _ in range(n)], [rng.randint(-10, 10) for _ in range(n)]
    d = rng.randint(-20, 20)
    r, log = is_sum(a, b, d)
    assert r == int(any(x + y == d for x in a for y in b)) and len(log) <= 2 * n - 1
w_c.check(MS + EX_SRC, "int a[4] = {12, 2, 14, 2}; int b[4] = {15, 11, 2, 8}; int r1 = is_sum(a, b, 4, 23);"
          " int c[4] = {12, 2, 14, 2}; int e[4] = {15, 11, 2, 8}; int r2 = is_sum(c, e, 4, 5); printf(\"%d %d\", r1, r2);",
          "1 0")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על מערך עם שני אינדקסים: אחד מההתחלה, ואחד מהסוף."),
    P("נראה למה הם לא צריכים לולאה מקוננת, ולמה זה לינארי."),
    P("ובסוף נפתור שאלה אמיתית ממבחן, עם שני מערכים.", hold=0.4),
], stage='<div class="kicker">A05 · אלגוריתמי מערכים יעילים</div><h1>שני מצביעים משני הקצוות</h1>'
         '<p>שני אינדקסים שמתקרבים זה לזה, ולמה זה רץ בזמן לינארי.</p>', layout="title")

idea = Scene("idea", "היפוך במקום", [
    P(f"הרעיון: {m('lo')} מתחיל בתא הראשון, ו-{m('hi')} בתא האחרון.", do=show("ic", "ra-lo0", "ra-hi5"),
      say="הרעיון: לוֹ מתחיל בתא הראשון, והַיי בתא האחרון."),
    P("בכל צעד עושים משהו עם שני הקצוות, ומקרבים אותם פנימה.", do=show("ic-m3")),
    P("כאן הופכים את המערך: מחליפים ארבע וארבעים ושתיים.",
      do=hide("ic-m3") + show("ic-m4", "ic-m5", "ic-m6", "ra-v0-1", "ra-v5-1") + hide("ra-v0-0", "ra-v5-0")),
    P(f"ואז {m('lo')} עולה, {m('hi')} יורד, ומחליפים שמונה ועשרים ושלוש.",
      do=hide("ic-m4", "ic-m5", "ic-m6", "ra-lo0", "ra-hi5", "ra-v1-0", "ra-v4-0")
      + show("ic-m7", "ic-m8", "ra-lo1", "ra-hi4", "ra-v1-1", "ra-v4-1", "ra-g0", "ra-g5"),
      say="ואז לוֹ עולה, הַיי יורד, ומחליפים שמונה ועשרים ושלוש."),
    P("ואחר כך חמש עשרה ושש עשרה. עכשיו המצביעים נפגשו, והלולאה נעצרת.",
      do=hide("ic-m7", "ic-m8", "ra-lo1", "ra-hi4", "ra-v2-0", "ra-v3-0")
      + show("ra-lo3", "ra-hi2", "ra-v2-1", "ra-v3-1", "ra-g1", "ra-g4", "ra-g2", "ra-g3", "i-c1")),
    P(f"שלוש החלפות לשישה איברים. בכל צעד המרחק בין המצביעים קטן, ולכן יש לכל היותר {m('n')} צעדים.",
      do=show("i-c2"), say="שלוש החלפות לשישה איברים. בכל צעד המרחק בין המצביעים קטן, ולכן יש לכל היותר אֶן צעדים."),
    P("לינארי, בלי לולאה מקוננת, ובלי מערך עזר: רק משתנה אחד להחלפה.", do=show("i-c3"), hold=0.5,
      say="אוֹ של אֶן, בלי לולאה מקוננת, ובלי מערך עזר: רק משתנה אחד להחלפה."),
], stage='<div class="cc-stack">' + f'<div id="ic" class="h">{w_c.code("ic", REV_SRC, size=24)}</div>'
         + wa.arr("ra", RV, ptrs=[("lo", "bot"), ("hi", "top")], size=32) + '</div>',
   panel=st.card("i-c1", "ex", m("{42, 23, 16, 15, 8, 4}"))
         + st.card("i-c2", "rule", "🔑 המצביעים רק מתקרבים: לכל היותר " + m("n") + " צעדים")
         + st.card("i-c3", "ex", f"זמן {m('O(n)')}, זיכרון {m('O(1)')}"))

ex1 = Scene("ex1", "זוג עם סכום נתון", [
    P(f"עכשיו מערך **ממוין**, ומחפשים שני איברים שסכומם עשר.", do=show("pa", "pa-lo0", "pa-hi5")),
    P("הקצוות: אחת ועוד שלוש עשרה, ארבע עשרה. גדול מדי.", do=show("pa-h0", "pa-h5", "ps-1") + hide("ps-0")),
    P("שלוש עשרה הוא הגדול ביותר שנשאר, וגם עם הקטן ביותר הסכום גדול מדי. אז אין לו בן זוג.", do=show("p-c1")),
    P(f"זורקים אותו: {m('hi')} יורד.", do=hide("pa-h5", "pa-hi5") + show("pa-r5", "pa-hi4", "pa-h4"),
      say="זורקים אותו: הַיי יורד."),
    P("אחת ועוד שמונה, תשע. קטן מדי. עכשיו אחת היא הקטנה, וגם עם הגדול ביותר לא מגיעים לעשר.",
      do=show("ps-2", "p-c2") + hide("ps-1")),
    P(f"זורקים אותה: {m('lo')} עולה.", do=hide("pa-h0", "pa-lo0") + show("pa-r0", "pa-lo1", "pa-h1"),
      say="זורקים אותה: לוֹ עולה."),
    P("שתיים ועוד שמונה: עשר. מצאנו, אחרי שלושה צעדים.", do=show("ps-3", "pa-g1", "pa-g4") + hide("ps-2")),
    P("זה הסוד: בכל צעד זורקים איבר **שבוודאות** לא יכול להיות בזוג. לכן לא מפספסים תשובה.", do=show("p-c3")),
    P("וכל צעד מקרב את המצביעים, אז גם כאן לכל היותר בערך <code>n</code> צעדים, במקום לבדוק כל זוג.", hold=0.5,
      say="וכל צעד מקרב את המצביעים, אז גם כאן לכל היותר בערך אֶן צעדים, במקום לבדוק כל זוג."),
], stage='<div class="cc-stack">' + wa.arr("pa", A2, ptrs=[("lo", "bot"), ("hi", "top")], size=36, hidden=True)
         + wa.var("ps", "s", ["?", "1 + 13 = 14", "1 + 8 = 9", "2 + 8 = 10"], size=34) + '</div>',
   panel=st.card("p-c1", "rule", f"🔑 גדול מדי: {m('hi--')}")
         + st.card("p-c2", "rule", f"🔑 קטן מדי: {m('lo++')}")
         + st.card("p-c3", "ex", "כל צעד זורק איבר שלא ישתתף"))

SA, SB = sorted(XA), sorted(XB)
exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: שני מערכים. האם יש {m('x')} ב-{m('a')} ו-{m('y')} ב-{m('b')}, שסכומם {m('d')}?",
      do=show("xa0", "xb0"), say="שאלה ממבחן: שני מערכים. האם יש אִקְס במערך אֵיי, ווַואי במערך בִּי, שסכומם דִּי?"),
    P("הדרישה: <code>n log n</code>. ומותר לשנות את סדר האיברים.", do=show("x-c1"),
      say="הדרישה: סדר גודל של אֶן לוֹג אֶן. ומותר לשנות את סדר האיברים."),
    P("לבדוק כל זוג זה ריבועי, יותר מדי. אבל <code>n log n</code> הוא בדיוק המחיר של מיון.", do=show("x-c2"),
      say="לבדוק כל זוג זה אוֹ של אֶן בריבוע, יותר מדי. אבל אֶן לוֹג אֶן הוא בדיוק המחיר של מיון."),
    P("אז ממיינים את שני המערכים, ומפעילים שני מצביעים: אחד מתחילת הראשון, ואחד מסוף השני.",
      do=hide("xa0", "xb0") + show("x-code", "xa", "xb", "xa-i0", "xb-j3", "xc-m3", "xc-m4")),
    P("עבור עשרים ושלוש: שתיים ועוד חמש עשרה זה שבע עשרה, קטן מדי. מקדמים את המצביע בראשון.",
      do=hide("xc-m3", "xc-m4") + show("xc-m8", "xc-m9", "xa-h0", "xb-h3")),
    P("שוב שתיים, שוב קטן מדי. ואז שתים עשרה ועוד חמש עשרה, עשרים ושבע: גדול מדי. המצביע בשני יורד.",
      do=hide("xa-i0", "xa-h0", "xc-m8", "xc-m9") + show("xa-r0", "xa-r1", "xa-i2", "xa-h2", "xc-m10", "xc-m11")),
    P("שתים עשרה ועוד אחת עשרה: עשרים ושלוש. מחזירים אחת.",
      do=hide("xb-j3", "xb-h3", "xc-m10", "xc-m11", "xa-h2") + show("xb-r3", "xb-j2", "xa-g2", "xb-g2", "xc-m6", "xc-m7")),
    P("למה מותר לזרוק? אם הסכום קטן מדי, גם הגדול ביותר שנשאר בשני לא מספיק לאיבר של הראשון. ולהפך.",
      do=hide("xc-m6", "xc-m7") + show("x-c3")),
    P("והזמן: שני מיונים, כל אחד <code>n log n</code>. והלולאה לכל היותר <code>2n</code> צעדים, כי בכל צעד מצביע זז.",
      do=show("x-c4"), say="והזמן: שני מיונים, כל אחד אֶן לוֹג אֶן. והלולאה לכל היותר שתיים אֶן צעדים, כי בכל צעד מצביע זז."),
    P("סך הכול <code>n log n</code>, כמו שנדרש. ובפתרון הרשמי ממיינים רק את המערך השני, ומחפשים בו בחיפוש בינארי. גם זה נכון.",
      say="סך הכול אֶן לוֹג אֶן, כמו שנדרש. ובפתרון הרשמי ממיינים רק את המערך השני, ומחפשים בו בחיפוש בינארי. גם זה נכון."),
    P("המלכודת: להפעיל שני מצביעים **בלי למיין**. כל ההיגיון של זריקת איבר נשען על הסדר.",
      do=show("x-c5"), hold=0.6),
], stage='<div class="cc-stack">'
         + '<div class="aa-row2">' + wa.arr("xa0", XA, size=26, hidden=True) + wa.arr("xb0", XB, size=26, hidden=True) + '</div>'
         + '<div class="aa-row2">' + wa.arr("xa", SA, ptrs=[("i", "bot")], size=26, hidden=True)
         + wa.arr("xb", SB, ptrs=[("j", "bot")], size=26, hidden=True) + '</div>'
         + f'<div id="x-code" class="h">{w_c.code("xc", EX_SRC, size=20)}</div></div>',
   panel=w_c.stem(Q["id"], f"האם יש {m('x')} ב-{m('a')} ו-{m('y')} ב-{m('b')} עם {m('x + y = d')}? "
                           f"זמן {m('O(n log n)')}, מותר לשנות את הסדר.")
         + st.card("x-c1", "rule", f"🔑 {m('n log n')}: אפשר למיין")
         + st.card("x-c2", "trap", f"⚠️ כל הזוגות: {m('O(n^2)')}")
         + st.card("x-c3", "ex", "קטן מדי: האיבר של " + m("a") + " בלי בן זוג")
         + st.card("x-c4", "ex", f"{m('2 · n log n + 2n')}: {m('O(n log n)')}")
         + st.card("x-c5", "trap", "⚠️ שני מצביעים רק אחרי מיון"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שני מצביעים, אחד בכל קצה, שמתקרבים זה לזה.", do=show("r-1")),
    P("בכל צעד לפחות אחד מהם זז פנימה, ולכן מספר הצעדים לינארי.", do=show("r-2")),
    P("בחיפוש סכום, זורקים בכל צעד איבר שבוודאות לא בתשובה. וזה עובד רק כשהמערך ממוין.", do=show("r-3")),
    P("ואם המערך לא ממוין, ומותר, ממיינים קודם ומשלמים <code>n log n</code>. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say="ואם המערך לא ממוין, ומותר, ממיינים קודם ומשלמים אֶן לוֹג אֶן. נתראה בשלב הבא."),
], stage='<div class="cc-stack">' + wa.arr("rr", A2, ptrs=[("lo", "bot"), ("hi", "top")], size=36) + '</div>',
   panel=st.card("r-1", "rule", "🔑 שני קצוות, מתקרבים")
         + st.card("r-2", "ex", f"לכל היותר {m('n')} צעדים: {m('O(n)')}")
         + st.card("r-3", "rule", "🔑 זורקים איבר שלא ישתתף")
         + st.card("r-4", "trap", f"⚠️ לא ממוין? מיון: {m('O(n log n)')}"))

SCENES = [title, idea, ex1, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A05", "array_algos", "שני מצביעים משני הקצוות", SCENES, bank={"19A-A-Q5": None})
