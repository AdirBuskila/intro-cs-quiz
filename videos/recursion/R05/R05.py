# -*- coding: utf-8 -*-
"""R05 · מערכים ברקורסיה — video script (build: tools/video/vid.py R05).

Source: courses/recursion/C05.js (goal: walk an array recursively with an index (a[n-1], n-1) or with arr + 1, and
choose the base correctly). Exam anchor: 24A-B-Q3 (is_zero on two sorted arrays pos / neg), an open question (bank key
None) that no guided quiz uses; the solution shown is the bank's solver solution, run on the question's two examples.
Avoided on purpose: every quiz function of the course (C05: count of elements > 3 via a[n-1], the a+1 sum with n = 2,
isAscending, maxArr, allPositive, 20A-A-Q1a and its twins 20A-A-Q1b/c; C09: isPal, 19A-A-Q2; 22A-A-Q2, 22A-B-Q2).
VIDEO_PLAN suggested "min of an array with arr + 1" as the second example; it is replaced by "count adjacent equal
pairs with arr + 1" because a min function has the exact line order of the C05-Q4 ordering question (maxArr), and
the pairs function teaches the lesson's n <= 1 base (a[1] must exist).
Worked examples (own): neg(a, 5) = 3 for {3, -1, -4, 0, -2} (a[n-1], n-1, base n == 0); pairs(a, 6) = 3 for
{5, 5, 2, 2, 2, 7} (a + 1, n - 1, base n <= 1; with base n == 0 the last call reads a[1] past the end).
Every value is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr


def arr(pfx, vals, size=40, gap=10, idx=True, w=None):
    """an array as boxes with its indices. ids: {pfx}-k<i> teal frame (the element looked at now),
    {pfx}-d<i> greyed out (no longer part of the array the call sees), {pfx}-x<i> red frame (all hidden)"""
    bw = w or round(size * 2.3)
    cells = []
    ov = "position:absolute;top:-5px;bottom:-5px;left:-5px;right:-5px;border-radius:12px;"
    for i, v in enumerate(vals):
        cells.append(
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px">'
            f'<div style="position:relative;width:{bw}px;height:{round(size * 1.7)}px;display:flex;align-items:center;'
            f'justify-content:center;background:var(--card);border:2px solid var(--line);border-radius:10px;'
            f'font-family:Consolas,monospace;font-size:{size}px;color:#e2e6ff">'
            f'<span style="position:relative">{esc(str(v))}</span>'
            f'<i id="{pfx}-d{i}" class="h" style="{ov}background:rgba(8,10,22,.78)"></i>'
            f'<i id="{pfx}-k{i}" class="h" style="{ov}border:5px solid var(--brand)"></i>'
            f'<i id="{pfx}-x{i}" class="h" style="{ov}border:5px solid var(--bad)"></i></div>'
            + (f'<span style="font-family:Consolas,monospace;font-size:{round(size * 0.55)}px;color:var(--muted)">{i}</span>'
               if idx else "") + '</div>')
    return f'<div id="{pfx}" dir="ltr" style="display:flex;gap:{gap}px">{"".join(cells)}</div>'


# ---------------------------------------------------------------- example 1: a[n-1], n-1
NEG_SRC = """int neg(int* a, int n) {
    if (n == 0)
        return 0;
    return (a[n - 1] < 0) + neg(a, n - 1);
}"""
A1 = [3, -1, -4, 0, -2]


def neg_py(rec, n):
    return 0 if n == 0 else int(A1[n - 1] < 0) + rec(n - 1)


RN, CN = wr.trace(neg_py, 5)
assert RN == 3 and [c[0][0] for c in CN] == [5, 4, 3, 2, 1, 0] and [c[1] for c in CN] == [3, 2, 2, 1, 0, 0]
w_c.check(NEG_SRC, 'int a[] = {3, -1, -4, 0, -2}; printf("%d %d", neg(a, 5), neg(a, 3));', "3 2")
NEG_FR = [("neg(a,5)", "1 + neg(a,4)", "3"), ("neg(a,4)", "0 + neg(a,3)", "2"), ("neg(a,3)", "1 + neg(a,2)", "2"),
          ("neg(a,2)", "1 + neg(a,1)", "1"), ("neg(a,1)", "0 + neg(a,0)", "0"), ("neg(a,0)", None, "0")]
assert [int(v) for *_, v in NEG_FR] == [c[1] for c in CN]
assert [int(s.split()[0]) for _, s, _ in NEG_FR[:-1]] == [int(A1[n - 1] < 0) for n in (5, 4, 3, 2, 1)]

# ---------------------------------------------------------------- example 2: a + 1, n - 1, base n <= 1
PR_SRC = """int pairs(int* a, int n) {
    if (n <= 1)
        return 0;
    return (a[0] == a[1]) + pairs(a + 1, n - 1);
}"""
A2 = [5, 5, 2, 2, 2, 7]


def pairs_py(rec, start, n):
    return 0 if n <= 1 else int(A2[start] == A2[start + 1]) + rec(start + 1, n - 1)


RP, CP = wr.trace(pairs_py, 0, 6)
assert RP == 3 and [c[0] for c in CP] == [(0, 6), (1, 5), (2, 4), (3, 3), (4, 2), (5, 1)]
assert [c[1] for c in CP] == [3, 2, 2, 1, 0, 0]
w_c.check(PR_SRC, 'int a[] = {5, 5, 2, 2, 2, 7}; printf("%d", pairs(a, 6));', "3")
# with base n == 0 the call pairs(a+5, 1) reads a[1] of a one-element array: index 6 of A2, past the end
assert len(A2) == 6 and CP[-1][0] == (5, 1) and 5 + 1 >= len(A2)
PR_FR = [("pairs(a,6)", "1 + pairs(a+1,5)", "3"), ("pairs(a+1,5)", "0 + pairs(a+2,4)", "2"),
         ("pairs(a+2,4)", "1 + pairs(a+3,3)", "2"), ("pairs(a+3,3)", "1 + pairs(a+4,2)", "1"),
         ("pairs(a+4,2)", "0 + pairs(a+5,1)", "0"), ("pairs(a+5,1)", None, "0")]
assert [int(v) for *_, v in PR_FR] == [c[1] for c in CP]
assert [int(s.split()[0]) for _, s, _ in PR_FR[:-1]] == [int(A2[i] == A2[i + 1]) for i in range(5)]

# ---------------------------------------------------------------- exam 24A-B-Q3
Q = BANK["24A-B-Q3"]
assert "is_zero" in Q["question"] and "{1, 4, 8, 11}" in Q["question"] and "{-20, -15, -11, -3, -2}" in Q["question"]
assert "{-20, -15, -12, -3, -2}" in Q["question"]
IZ_SRC = """int is_zero(int* pos, int n, int* neg, int m)
{
   if (n == 0 || m == 0)
      return 0;
   if (pos[0] + neg[m - 1] == 0)
      return 1;
   if (pos[0] < -neg[m - 1])
      return is_zero(pos + 1, n - 1, neg, m);
   return is_zero(pos, n, neg, m - 1);
}"""
_bank_code = Q["solution"].split("```c")[1].split("```")[0].strip().split("\n")
assert [x.strip() for x in IZ_SRC.split("\n")] == [x.strip() for x in _bank_code]
POS, NEG1, NEG2 = [1, 4, 8, 11], [-20, -15, -11, -3, -2], [-20, -15, -12, -3, -2]


def iz_run(pos, neg):
    """mirror: the result and every call as (first index of pos, m) plus the move it makes"""
    steps = []

    def rec(p, mm):
        n = len(pos) - p
        if n == 0 or mm == 0:
            steps.append((p, mm, "empty"))
            return 0
        if pos[p] + neg[mm - 1] == 0:
            steps.append((p, mm, "zero"))
            return 1
        if pos[p] < -neg[mm - 1]:
            steps.append((p, mm, "pos"))
            return rec(p + 1, mm)
        steps.append((p, mm, "neg"))
        return rec(p, mm - 1)
    return rec(0, len(neg)), steps


R1, S1 = iz_run(POS, NEG1)
R2, S2 = iz_run(POS, NEG2)
assert R1 == 1 and S1 == [(0, 5, "pos"), (1, 5, "neg"), (1, 4, "neg"), (1, 3, "pos"), (2, 3, "pos"), (3, 3, "zero")]
assert R2 == 0 and S2[-2:] == [(3, 3, "pos"), (4, 3, "empty")] and len(S2) == 7
import itertools, random
random.seed(5)
for _ in range(3000):                                       # brute force: the answer, and at most n + m + 1 calls
    p = sorted(random.sample(range(1, 30), random.randint(0, 6)))
    q = sorted(-x for x in random.sample(range(1, 30), random.randint(0, 6)))
    r, s = iz_run(p, q)
    assert r == int(any(x + y == 0 for x, y in itertools.product(p, q))) and len(s) <= len(p) + len(q) + 1
w_c.check(IZ_SRC, 'int p[] = {1, 4, 8, 11}; int a[] = {-20, -15, -11, -3, -2}; int b[] = {-20, -15, -12, -3, -2};'
          ' printf("%d %d", is_zero(p, 4, a, 5), is_zero(p, 4, b, 5));', "1 0")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על מערך ברקורסיה."),
    P("נכיר שתי דרכים להקטין מערך, ונראה איך בוחרים את מקרה הבסיס."),
    P("ובסוף נכתוב פתרון לשאלה אמיתית ממבחן, עם שני מערכים.", hold=0.4),
], stage='<div class="kicker">R05 · רקורסיה</div><h1>מערכים ברקורסיה</h1>'
         '<p>לעבור על מערך ברקורסיה עם אינדקס או עם מצביע שזז קדימה, ולבחור נכון את הבסיס.</p>', layout="title")

ex1 = Scene("ex1", "דרך ראשונה: האיבר האחרון", [
    P("במערך, הבעיה הקטנה יותר היא אותו מערך, עם איבר אחד פחות. בכל קריאה מעבירים את הגודל, ומקטינים אותו.",
      do=show("n-arr")),
    P(f"הדרך הראשונה: מסתכלים על האיבר האחרון, {m('a[n - 1]')}, וקוראים עם {m('n - 1')}.", do=show("n-code", "nc-m3"),
      say="הדרך הראשונה: מסתכלים על האיבר האחרון, אֵיי במקום אֶן פחות אחת, וקוראים עם אֶן פחות אחת."),
    P(f"הפונקציה {m('neg')} סופרת איברים שליליים. האיבר האחרון, מינוס שתיים, שלילי: אחת.",
      do=hide("nc-m3") + show("na-k4", "sn-f0"), say="הפונקציה נֶג סופרת איברים שליליים. האיבר האחרון, מינוס שתיים, שלילי: אחת."),
    P("הקריאה הבאה רואה רק ארבעה איברים. האפס לא שלילי, מינוס ארבע כן, וכך הלאה.",
      do=hide("na-k4") + show("na-d4", "na-k3", "sn-f1", "sn-f2", "sn-f3", "sn-f4")),
    P(f"כש-{m('n')} מגיע לאפס, לא נשארו איברים. הבסיס מחזיר אפס.",
      do=hide("na-k3") + show("na-d3", "na-d2", "na-d1", "na-d0", "sn-f5", "nc-m1", "nc-m2"),
      say="כשאֶן מגיע לאפס, לא נשארו איברים. הבסיס מחזיר אפס."),
    P("בדרך חזרה מחברים: שלושה איברים שליליים.",
      do=hide("nc-m1", "nc-m2") + show("sn-v5", "sn-v4", "sn-v3", "sn-v2", "sn-v1", "sn-v0", "e1-c1"), hold=0.4),
    P(f"המערך עצמו לא זז: {m('a')} מצביע תמיד לאותה התחלה. רק {m('n')} קובע כמה איברים הקריאה רואה.",
      do=show("e1-c2"), hold=0.4, say="המערך עצמו לא זז: אֵיי מצביע תמיד לאותה התחלה. רק אֶן קובע כמה איברים הקריאה רואה."),
], stage='<div class="cc-stack" style="gap:20px">'
         f'<div id="n-code" class="h">{w_c.code("nc", NEG_SRC, size=26)}</div>'
         f'<div id="n-arr" class="h">{arr("na", A1, size=36)}</div>'
         + wr.stack("sn", NEG_FR, size=22, indent=24) + '</div>',
   panel=st.card("e1-c1", "ex", m("neg(a, 5) = 3"))
         + st.card("e1-c2", "rule", f"🔑 {m('a[n - 1]')} ו-{m('n - 1')}: המצביע לא זז, הגודל קטן"))

ex2 = Scene("ex2", "דרך שנייה: מזיזים את המצביע", [
    P(f"הדרך השנייה: מסתכלים על האיבר הראשון, {m('a[0]')}, וקוראים עם {m('a + 1')}.", do=show("p-arr", "p-code", "pc-m3"),
      say="הדרך השנייה: מסתכלים על האיבר הראשון, אֵיי במקום אפס, וקוראים עם אֵיי ועוד אחת."),
    P(f"{m('a + 1')} הוא מצביע לאיבר השני. בשביל הקריאה הבאה, המערך מתחיל איבר אחד קדימה.", do=show("p-c1"),
      say="אֵיי ועוד אחת הוא מצביע לאיבר השני. בשביל הקריאה הבאה, המערך מתחיל איבר אחד קדימה."),
    P(f"וחובה להקטין גם את {m('n')}, אחרת הקריאה הבאה תסתכל מעבר לסוף המערך.", do=show("p-c2"),
      say="וחובה להקטין גם את אֶן, אחרת הקריאה הבאה תסתכל מעבר לסוף המערך."),
    P(f"הפונקציה {m('pairs')} סופרת זוגות צמודים של איברים שווים. היא משווה את {m('a[0]')} ל-{m('a[1]')}.",
      do=hide("pc-m3") + show("pa-k0", "pa-k1", "sp-f0"),
      say="הפונקציה פֵּרְס סופרת זוגות צמודים של איברים שווים. היא משווה את אֵיי במקום אפס לאֵיי במקום אחת."),
    P("חמש וחמש: זוג. אחר כך המערך מתחיל באיבר הבא: חמש ושתיים, לא זוג. שתיים ושתיים: זוג.",
      do=hide("pa-k0") + show("pa-d0", "sp-f1", "sp-f2")),
    P("שוב שתיים ושתיים: זוג. שתיים ושבע: לא.", do=hide("pa-k1") + show("pa-d1", "pa-d2", "pa-d3", "sp-f3", "sp-f4", "pa-k4", "pa-k5")),
    P("נשאר איבר אחד, ושלושה זוגות בסך הכול.",
      do=hide("pa-k4") + show("pa-d4", "sp-f5", "sp-v5", "sp-v4", "sp-v3", "sp-v2", "sp-v1", "sp-v0")),
    P(f"ולמה הבסיס הוא {m('n <= 1')} ולא {m('n == 0')}? כשנשאר איבר אחד, אין לו שכן להשוות אליו.",
      do=show("pc-m1", "pa-x5"), say="ולמה הבסיס הוא אֶן קטן או שווה לאחת, ולא אֶן שווה אפס? כשנשאר איבר אחד, אין לו שכן להשוות אליו."),
    P(f"עם בסיס {m('n == 0')}, הקריאה האחרונה הייתה קוראת את {m('a[1]')}, תא שלא שייך למערך.", do=show("p-c3"), hold=0.5,
      say="עם בסיס אֶן שווה אפס, הקריאה האחרונה הייתה קוראת את אֵיי במקום אחת, תא שלא שייך למערך."),
], stage='<div class="cc-stack" style="gap:20px">'
         f'<div id="p-code" class="h">{w_c.code("pc", PR_SRC, size=26)}</div>'
         f'<div id="p-arr" class="h">{arr("pa", A2, size=34)}</div>'
         + wr.stack("sp", PR_FR, size=21, indent=22) + '</div>',
   panel=st.card("p-c1", "rule", f"🔑 {m('a + 1')}: המערך מתחיל איבר אחד קדימה")
         + st.card("p-c2", "rule", f"🔑 תמיד ביחד עם {m('n - 1')}")
         + st.card("p-c3", "trap", f"⚠️ משווים {m('a[0]')} ל-{m('a[1]')}? הבסיס הוא {m('n <= 1')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: שני מערכים ממוינים בסדר עולה. בראשון כל הערכים חיוביים, ובשני כולם שליליים.", do=show("x-pos", "x-neg")),
    P("צריך לבדוק ברקורסיה אם יש מספר מהראשון ומספר מהשני שסכומם אפס."),
    P("לבדוק כל זוג אפשרי זה הרבה עבודה. יש דרך חכמה: בכל קריאה, לזרוק איבר אחד שבטוח לא יעזור.", do=show("x-c1")),
    P(f"משווים את החיובי הקטן ביותר, {m('pos[0]')}, לשלילי הקרוב ביותר לאפס, האחרון במערך השני.",
      do=show("xp-k0", "xn-k4"),
      say="משווים את החיובי הקטן ביותר, פּוֹס במקום אפס, לשלילי הקרוב ביותר לאפס, האחרון במערך השני."),
    P("אחת ומינוס שתיים. אחת קטן משתיים, ולכן לאחת אין זוג: כל השליליים האחרים רחוקים עוד יותר מאפס.",
      do=show("x-c2")),
    P("אז זורקים את האחת. ארבע ומינוס שתיים: עכשיו ארבע גדול, ולכן מינוס שתיים לא יתאפס עם אף אחד. זורקים אותו.",
      do=hide("xp-k0", "xn-k4") + show("xp-d0", "xp-k1", "xn-k4"), hold=0.2),
    P("ממשיכים כך: זורקים את מינוס שלוש, אחר כך ארבע, אחר כך שמונה.",
      do=hide("xn-k4") + show("xn-d4", "xn-d3", "xp-d1", "xp-d2", "xp-k3", "xn-k2") + hide("xp-k1")),
    P("ואחת עשרה ומינוס אחת עשרה: סכום אפס. מחזירים אחת.", do=show("x-c3"), hold=0.4),
], stage='<div class="cc-stack" style="gap:34px">'
         f'<div id="x-pos" class="h">{arr("xp", POS, size=40)}</div>'
         f'<div id="x-neg" class="h">{arr("xn", NEG1, size=40)}</div></div>',
   panel=w_c.stem(Q["id"], f"{m('pos')} חיוביים, {m('neg')} שליליים, שניהם ממוינים בסדר עולה. האם יש זוג שסכומו 0?")
         + st.card("x-c1", "rule", "🔑 בכל קריאה זורקים איבר אחד שבטוח אין לו זוג")
         + st.card("x-c2", "ex", f"{m('pos[0] < -neg[m-1]')}: ל-{m('pos[0]')} אין זוג")
         + st.card("x-c3", "ex", f"{m('11 + (-11) = 0')}: מחזירים {m('1')}"))

exam2 = Scene("exam2", "הפתרון", [
    P("עכשיו הקוד. הבסיס: אם אחד המערכים ריק, אין זוג, ומחזירים אפס.", do=show("zc-m2", "zc-m3"),
      say="עכשיו הקוד. הבסיס: אם אחד המערכים ריק, אין זוג, ומחזירים אפס."),
    P("אם הסכום של שני האיברים הנבדקים הוא אפס, מצאנו: מחזירים אחת.", do=hide("zc-m2", "zc-m3") + show("zc-m4", "zc-m5")),
    P(f"אם החיובי קטן יותר, זורקים אותו: {m('pos + 1')} ו-{m('n - 1')}.", do=hide("zc-m4", "zc-m5") + show("zc-m6", "zc-m7"),
      say="אם החיובי קטן יותר, זורקים אותו: פּוֹס ועוד אחת, ואֶן פחות אחת."),
    P(f"אחרת זורקים את השלילי האחרון: פשוט מקטינים את {m('m')}. המצביע של המערך השני לא זז.",
      do=hide("zc-m6", "zc-m7") + show("zc-m8"),
      say="אחרת זורקים את השלילי האחרון: פשוט מקטינים את אֶם. המצביע של המערך השני לא זז."),
    P("בדוגמה השנייה, מינוס אחת עשרה מוחלף במינוס שתים עשרה. בסוף אחת עשרה קטן משתים עשרה, ונזרק.", do=hide("zc-m8") + show("z-c1")),
    P("המערך הראשון מתרוקן, והבסיס מחזיר אפס, כמו שצריך.", do=show("z-c2"), hold=0.3),
    P(f"וכל קריאה זורקת איבר אחד, אז יש לכל היותר בערך {m('n + m')} קריאות. זה פתרון יעיל.", do=show("z-c3"),
      say="וכל קריאה זורקת איבר אחד, אז יש לכל היותר בערך אֶן ועוד אֶם קריאות. זה פתרון יעיל."),
    P(f"המלכודת: לשכוח ש{m('m')} הוא גודל, ולגשת ל-{m('neg[m]')}. האיבר האחרון הוא במקום {m('m - 1')}.",
      do=show("z-c4"), hold=0.6,
      say="המלכודת: לשכוח שאֶם הוא גודל, ולגשת לנֶג במקום אֶם. האיבר האחרון הוא במקום אֶם פחות אחת."),
], stage=w_c.code("zc", IZ_SRC, size=26),
   panel=w_c.stem(Q["id"], f"כתבו את {m('is_zero')}: האם יש {m('pos[i] + neg[j] == 0')}?")
         + st.card("z-c1", "ex", f"{m('neg = {-20, -15, -12, -3, -2}')}")
         + st.card("z-c2", "ex", f"{m('n == 0')} → {m('0')}")
         + st.card("z-c3", "rule", "🔑 איבר אחד נזרק בכל קריאה: יעיל")
         + st.card("z-c4", "trap", f"⚠️ האחרון הוא {m('neg[m - 1]')}, לא {m('neg[m]')}"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: אפשר להסתכל על האיבר האחרון ולהקטין את {m('n')}, והמצביע לא זז.", do=show("r-1"),
      say="לסיכום: אפשר להסתכל על האיבר האחרון ולהקטין את אֶן, והמצביע לא זז."),
    P(f"או להסתכל על האיבר הראשון, ולקרוא עם {m('a + 1')} ועם {m('n - 1')} ביחד.", do=show("r-2"),
      say="או להסתכל על האיבר הראשון, ולקרוא עם אֵיי ועוד אחת ועם אֶן פחות אחת ביחד."),
    P(f"הבסיס {m('n == 0')} מתאים לסכום או לספירה. אם משווים שני איברים, הבסיס הוא {m('n <= 1')}.", do=show("r-3"),
      say="הבסיס אֶן שווה אפס מתאים לסכום או לספירה. אם משווים שני איברים, הבסיס הוא אֶן קטן או שווה לאחת."),
    P("ובשאלות על מערכים ממוינים, מחפשים איבר שאפשר לזרוק בכל קריאה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=arr("ra", A2, size=40),
   panel=st.card("r-1", "rule", f"🔑 {m('a[n - 1]')} עם {m('n - 1')}")
         + st.card("r-2", "rule", f"🔑 {m('a[0]')} עם {m('a + 1')} ו-{m('n - 1')}")
         + st.card("r-3", "trap", f"⚠️ משווים {m('a[0]')} ל-{m('a[1]')}? בסיס {m('n <= 1')}")
         + st.card("r-4", "ex", "ממוין: זורקים בכל קריאה איבר שבטוח מיותר"))

SCENES = [title, ex1, ex2, exam, exam2, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R05", "recursion", "מערכים ברקורסיה", SCENES, bank={"24A-B-Q3": None})
