# -*- coding: utf-8 -*-
"""R04 · ספרות של מספר — video script (build: tools/video/vid.py R04).

Source: courses/recursion/C04.js (goal: split a number into digits with n % 10 and n / 10, and choose a correct base
case). Exam anchor: 19A-B-Q2 (write a recursive function: digits at even positions are even and digits at odd
positions are odd, positions counted from 0 on the right), an open question (bank key None) that no guided quiz uses.
The solution shown is the bank's solver solution (digits_parity), run on the question's two examples.
Avoided on purpose: every quiz function of the course (C04: digit sum f(4527), p(1230) printing digits, count of 7s in
7177, the sumDigits fill-in, the digitCount bug, c(0) / c(305); C09-Q4 product of digits; 24A-A-Q3 binary ones) and
the lesson's digitCount(305).
Worked examples (own): big(5293) = 9 (largest digit, base n < 10); ev(48120) = 4 (count of even digits) with base
n == 0, which gives ev(0) = 0 although 0 is one even digit, and the fix with base n < 10.
Every value is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr


def digit_row(pfx, num, size=46):
    """the digits of num as boxes, position (from the right, from 0) under each one.
    ids: {pfx}-ok<pos> / {pfx}-no<pos> green / red frame (hidden), {pfx}-p<pos> position label (hidden)"""
    s = str(num)
    cells = []
    for k, ch in enumerate(s):
        pos = len(s) - 1 - k
        cells.append(
            f'<div style="position:relative;display:flex;flex-direction:column;align-items:center;gap:4px">'
            f'<div style="position:relative;width:{size * 1.5:.0f}px;height:{size * 1.7:.0f}px;display:flex;'
            f'align-items:center;justify-content:center;background:var(--card);border:2px solid var(--line);'
            f'border-radius:12px;font-family:Consolas,monospace;font-size:{size}px;color:#e2e6ff">'
            f'<i id="{pfx}-ok{pos}" class="h" style="position:absolute;top:-5px;bottom:-5px;left:-5px;right:-5px;'
            f'border:5px solid var(--ok);border-radius:14px"></i>'
            f'<i id="{pfx}-no{pos}" class="h" style="position:absolute;top:-5px;bottom:-5px;left:-5px;right:-5px;'
            f'border:5px solid var(--bad);border-radius:14px;background:rgba(251,113,133,.15)"></i>'
            f'<span style="position:relative">{ch}</span></div>'
            f'<span id="{pfx}-p{pos}" class="h" style="font-size:{size * 0.5:.0f}px;color:var(--muted);'
            f'font-family:Consolas,monospace">{pos}</span></div>')
    return f'<div id="{pfx}" dir="ltr" style="display:flex;gap:12px">{"".join(cells)}</div>'


# ---------------------------------------------------------------- the split
assert 5293 % 10 == 3 and 5293 // 10 == 529

# ---------------------------------------------------------------- example 1: largest digit
BIG_SRC = """int big(int n) {
    if (n < 10)
        return n;
    int r = big(n / 10);
    if (n % 10 > r)
        return n % 10;
    return r;
}"""


def big_py(rec, n):
    if n < 10:
        return n
    r = rec(n // 10)
    return n % 10 if n % 10 > r else r


RB, CB = wr.trace(big_py, 5293)
assert RB == 9 and [c[0][0] for c in CB] == [5293, 529, 52, 5] and [c[1] for c in CB] == [9, 9, 5, 5]
for n in range(0, 3000):
    assert wr.trace(big_py, n)[0] == max(int(d) for d in str(n))
w_c.check(BIG_SRC, 'printf("%d %d %d", big(5293), big(7), big(1080));', "9 7 8")
BIG_FR = [("big(5293)", "3 or big(529)", "9"), ("big(529)", "9 or big(52)", "9"), ("big(52)", "2 or big(5)", "5"),
          ("big(5)", None, "5")]
assert [int(v) for *_, v in BIG_FR] == [c[1] for c in CB]

# ---------------------------------------------------------------- example 2: count even digits, two bases
EV_SRC = """int ev(int n) {
    if (n == 0)
        return 0;
    return (n % 10 % 2 == 0) + ev(n / 10);
}"""
EV2_SRC = """int ev(int n) {
    if (n < 10)
        return (n % 2 == 0);
    return (n % 10 % 2 == 0) + ev(n / 10);
}"""


def ev_py(rec, n):
    return 0 if n == 0 else (n % 10 % 2 == 0) + rec(n // 10)


def ev2_py(rec, n):
    return int(n % 2 == 0) if n < 10 else (n % 10 % 2 == 0) + rec(n // 10)


RE, CE = wr.trace(ev_py, 48120)
assert RE == 4 and [c[0][0] for c in CE] == [48120, 4812, 481, 48, 4, 0] and [c[1] for c in CE] == [4, 3, 2, 2, 1, 0]
assert wr.trace(ev_py, 0)[0] == 0 and wr.trace(ev2_py, 0)[0] == 1 and wr.trace(ev2_py, 48120)[0] == 4
for n in range(0, 3000):
    truth = sum(int(d) % 2 == 0 for d in str(n))
    assert wr.trace(ev2_py, n)[0] == truth
    assert wr.trace(ev_py, n)[0] == truth or n == 0
w_c.check(EV_SRC, 'printf("%d %d", ev(48120), ev(0));', "4 0")
w_c.check(EV2_SRC, 'printf("%d %d", ev(48120), ev(0));', "4 1")
EV_FR = [("ev(48120)", "1 + ev(4812)", "4"), ("ev(4812)", "1 + ev(481)", "3"), ("ev(481)", "0 + ev(48)", "2"),
         ("ev(48)", "1 + ev(4)", "2"), ("ev(4)", "1 + ev(0)", "1"), ("ev(0)", None, "0")]
assert [int(v) for *_, v in EV_FR] == [c[1] for c in CE]
assert [int(s.split()[0]) for _, s, _ in EV_FR[:-1]] == [int(c[0][0] % 10 % 2 == 0) for c in CE[:-1]]

# ---------------------------------------------------------------- exam 19A-B-Q2
Q = BANK["19A-B-Q2"]
assert "43418" in Q["question"] and "343518" in Q["question"] and "digits_parity" in Q["solution"]
DP_SRC = """int digits_parity(int n)
{
   if (n == 0)
      return 1;
   if (n % 10 % 2 != 0)
      return 0;
   n = n / 10;
   if (n == 0)
      return 1;
   if (n % 10 % 2 == 0)
      return 0;
   return digits_parity(n / 10);
}"""
assert all(ln.strip().split("//")[0].strip() in [x.strip() for x in DP_SRC.split("\n")]
           for ln in Q["solution"].split("```c")[1].split("```")[0].strip().split("\n"))   # same code as the bank's


def dp_py(rec, n):
    if n == 0:
        return 1
    if n % 10 % 2 != 0:
        return 0
    n = n // 10
    if n == 0:
        return 1
    if n % 10 % 2 == 0:
        return 0
    return rec(n // 10)


def dp_truth(n):
    s = str(n)[::-1]
    return int(all(int(d) % 2 == i % 2 for i, d in enumerate(s)))


R1, C1 = wr.trace(dp_py, 43418)
R2, C2 = wr.trace(dp_py, 343518)
assert R1 == 1 and [c[0][0] for c in C1] == [43418, 434, 4] and len(C1) == 3
assert R2 == 0 and [c[0][0] for c in C2] == [343518, 3435] and len(C2) == 2
for n in range(1, 20000):
    assert wr.trace(dp_py, n)[0] == dp_truth(n)
w_c.check(DP_SRC, 'printf("%d %d %d %d", digits_parity(43418), digits_parity(343518), digits_parity(4), digits_parity(5));',
          "1 0 1 0")
DP1_FR = [("dp(43418)", "8 even, 1 odd -> dp(434)", "1"), ("dp(434)", "4 even, 3 odd -> dp(4)", "1"),
          ("dp(4)", "4 even, then n == 0", "1")]
DP2_FR = [("dp(343518)", "8 even, 1 odd -> dp(3435)", "0"), ("dp(3435)", "5 is odd", "0")]
assert [int(v) for *_, v in DP1_FR] == [c[1] for c in C1] and [int(v) for *_, v in DP2_FR] == [c[1] for c in C2]
# the trap: without the second "if (n == 0)" check, a one-digit number reads a 0 at position 1 (0 is even) -> 0
def dp_bad(rec, n):
    if n == 0:
        return 1
    if n % 10 % 2 != 0:
        return 0
    n = n // 10
    if n % 10 % 2 == 0:
        return 0
    return rec(n // 10)


assert wr.trace(dp_bad, 4)[0] == 0 and dp_truth(4) == 1 and wr.trace(dp_bad, 43418)[0] == 0

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על הספרות של מספר, ברקורסיה."),
    P("נראה איך מפרקים מספר לספרה האחרונה ולשאר המספר, ואיך בוחרים מקרה בסיס נכון."),
    P("ובסוף נכתוב פתרון לשאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R04 · רקורסיה</div><h1>ספרות של מספר</h1>'
         '<p>לפרק מספר לספרות ברקורסיה עם שארית וחילוק בעשר, ולבחור מקרה בסיס נכון.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("רקורסיה על מספר מפרקת אותו לשני חלקים: הספרה האחרונה, ושאר המספר.", do=show("dg")),
    P(f"{m('n % 10')} נותן את הספרה האחרונה. עבור חמשת אלפים מאתיים תשעים ושלוש, זה שלוש.", do=show("i-c1", "dg-ok0"),
      say="אֶן מודולו עשר נותן את הספרה האחרונה. עבור חמשת אלפים מאתיים תשעים ושלוש, זה שלוש."),
    P(f"{m('n / 10')} הוא חילוק שלמים: הוא מוחק את הספרה האחרונה, ונשאר חמש מאות עשרים ותשע.",
      do=show("i-c2", "dg-ok1", "dg-ok2", "dg-ok3"),
      say="אֶן חלקי עשר הוא חילוק שלמים: הוא מוחק את הספרה האחרונה, ונשאר חמש מאות עשרים ותשע."),
    P(f"אז הצעד מטפל בספרה האחרונה בעצמו, וקורא לעצמו על {m('n / 10')}, מספר עם ספרה אחת פחות.", do=show("i-c3"),
      say="אז הצעד מטפל בספרה האחרונה בעצמו, וקורא לעצמו על אֶן חלקי עשר, מספר עם ספרה אחת פחות."),
    P(f"והבסיס: או {m('n == 0')}, כשלא נשארו ספרות, או {m('n < 10')}, כשנשארה ספרה אחת.", do=show("i-c4"), hold=0.4,
      say="והבסיס: או אֶן שווה אפס, כשלא נשארו ספרות, או אֶן קטן מעשר, כשנשארה ספרה אחת."),
], stage=digit_row("dg", 5293, size=60),
   panel=st.card("i-c1", "ex", f"{m('5293 % 10')} → {m('3')}: הספרה האחרונה")
         + st.card("i-c2", "ex", f"{m('5293 / 10')} → {m('529')}: שאר המספר")
         + st.card("i-c3", "rule", f"🔑 צעד: מטפלים ב-{m('n % 10')}, קוראים על {m('n / 10')}")
         + st.card("i-c4", "rule", f"🔑 בסיס: {m('n == 0')} או {m('n < 10')}"))

ex1 = Scene("ex1", "הספרה הגדולה", [
    P(f"דוגמה ראשונה: {m('big')} מחזירה את הספרה הגדולה ביותר במספר.", do=show("b-code"),
      say="דוגמה ראשונה: בִּיג מחזירה את הספרה הגדולה ביותר במספר."),
    P(f"הבסיס הוא {m('n < 10')}: למספר עם ספרה אחת, הספרה הגדולה היא המספר עצמו.", do=show("bc-m1", "bc-m2"),
      say="הבסיס הוא אֶן קטן מעשר: למספר עם ספרה אחת, הספרה הגדולה היא המספר עצמו."),
    P("בצעד, מחשבים קודם את הספרה הגדולה בשאר המספר, ומשווים אותה לספרה האחרונה.",
      do=hide("bc-m1", "bc-m2") + show("bc-m3", "bc-m4", "bc-m5", "bc-m6")),
    P(f"נריץ על {m('5293')}: יורדים לחמש מאות עשרים ותשע, לחמישים ושתיים, ולחמש.",
      do=hide("bc-m3", "bc-m4", "bc-m5", "bc-m6") + show("sb-f0", "sb-f1", "sb-f2", "sb-f3", "sb-a3"),
      say="נריץ על חמשת אלפים מאתיים תשעים ושלוש: יורדים לחמש מאות עשרים ותשע, לחמישים ושתיים, ולחמש."),
    P("חמש היא ספרה אחת: הבסיס מחזיר חמש.", do=show("sb-v3")),
    P("בדרך חזרה: שתיים לא גדולה מחמש, נשאר חמש. תשע גדולה מחמש, אז תשע.",
      do=hide("sb-a3") + show("sb-v2", "sb-v1", "sb-a1")),
    P("ושלוש לא גדולה מתשע. התשובה: תשע.", do=hide("sb-a1") + show("sb-v0", "sb-a0", "e1-c1"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="b-code" class="h">{w_c.code("bc", BIG_SRC, size=27)}</div>'
         + wr.stack("sb", BIG_FR, size=26, indent=30) + '</div>',
   panel=st.card("e1-c1", "ex", f"{m('big(5293) = 9')}")
         + st.card("e1-c2", "plain", "<span style=\"color:var(--muted)\">בטבלה: " + m("3 or big(529)")
                   + " = הגדולה מבין שלוש, והתשובה לשאר</span>").replace(' h"', '"'))

ex2 = Scene("ex2", "בחירת הבסיס", [
    P(f"דוגמה שנייה: {m('ev')} סופרת כמה ספרות זוגיות יש במספר.", do=show("v-code"),
      say="דוגמה שנייה: אִי וִי סופרת כמה ספרות זוגיות יש במספר."),
    P("התנאי בסוגריים שווה אחת כשהספרה האחרונה זוגית, ואפס אחרת. ומוסיפים אותו לספירה של השאר.",
      do=show("vc-m3")),
    P(f"על {m('48120')}: הספרות אפס, שתיים, אחת, שמונה, ארבע. כל ספרה זוגית מוסיפה אחת.",
      do=hide("vc-m3") + show("sv-f0", "sv-f1", "sv-f2", "sv-f3", "sv-f4", "sv-f5"),
      say="על ארבעים ושמונה אלף מאה ועשרים: הספרות אפס, שתיים, אחת, שמונה, ארבע. כל ספרה זוגית מוסיפה אחת."),
    P("מהבסיס עולים: אחת, שתיים, שתיים, שלוש, ארבע. ארבע ספרות זוגיות, נכון.",
      do=show("sv-v5", "sv-v4", "sv-v3", "sv-v2", "sv-v1", "sv-v0")),
    P(f"הספרה אפס בסוף נספרה, כי {m('48120 % 10')} הוא אפס, ואפס זוגי.", do=show("v-c1"),
      say="הספרה אפס בסוף נספרה, כי ארבעים ושמונה אלף מאה ועשרים מודולו עשר הוא אפס, ואפס זוגי."),
    P(f"אבל מה מחזירה {m('ev(0)')}? הבסיס עונה מיד: אפס. והמספר אפס הוא ספרה זוגית אחת!",
      do=show("v-c2", "vc-x1", "vc-x2"), say="אבל מה מחזירה אִי וִי של אפס? הבסיס עונה מיד: אפס. והמספר אפס הוא ספרה זוגית אחת!"),
    P(f"התיקון: בסיס {m('n < 10')}. ספרה אחת שנשארה נבדקת בעצמה.", do=hide("v-code", "vc-x1", "vc-x2") + show("w-code", "wc-m1", "wc-m2"),
      say="התיקון: בסיס אֶן קטן מעשר. ספרה אחת שנשארה נבדקת בעצמה."),
    P(f"עכשיו {m('ev(0)')} מחזירה אחת, ו-{m('ev(48120)')} עדיין ארבע. תמיד בודקים מה הבסיס מחזיר על הקלט הקטן ביותר.",
      do=show("v-c3"), hold=0.5,
      say="עכשיו אִי וִי של אפס מחזירה אחת, ואִי וִי של המספר הגדול עדיין ארבע. תמיד בודקים מה הבסיס מחזיר על הקלט הקטן ביותר."),
], stage='<div class="cc-stack">'
         '<div style="position:relative;display:grid">'
         f'<div id="v-code" class="h" style="grid-area:1/1">{w_c.code("vc", EV_SRC, size=26)}</div>'
         f'<div id="w-code" class="h" style="grid-area:1/1">{w_c.code("wc", EV2_SRC, size=26)}</div></div>'
         + wr.stack("sv", EV_FR, size=25, indent=26) + '</div>',
   panel=st.card("v-c1", "ex", "אפס באמצע או בסוף המספר נספר כמו כל ספרה")
         + st.card("v-c2", "trap", f"⚠️ עם בסיס {m('n == 0')}: {m('ev(0) = 0')}, אבל ל-{m('0')} יש ספרה זוגית אחת")
         + st.card("v-c3", "rule", f"🔑 בסיס {m('n < 10')}: {m('ev(0) = 1')}. בודקים את הקלט הקטן ביותר"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: כתבו פונקציה רקורסיבית, שבודקת זוגיות של ספרות לפי המיקום שלהן.", do=show("x-row")),
    P("המיקומים נספרים מימין, מאפס. במיקום זוגי צריכה להיות ספרה זוגית, ובאי-זוגי, ספרה אי-זוגית.",
      do=show("xr-p0", "xr-p1", "xr-p2", "xr-p3", "xr-p4")),
    P("במספר ארבעים ושלושה אלף ארבע מאות ושמונה עשרה, כל הספרות מתאימות, ולכן מחזירים אחת.",
      do=show("xr-ok0", "xr-ok1", "xr-ok2", "xr-ok3", "xr-ok4")),
    P("הרעיון: בכל קריאה בודקים **שתי** ספרות. הספרה האחרונה תמיד במיקום זוגי, והספרה שלפניה במיקום אי-זוגי.",
      do=show("x-c1")),
    P("ואז קוראים על המספר בלי שתיהן. כך שוב הספרה האחרונה נמצאת במיקום זוגי.", do=show("x-c2"), hold=0.4),
], stage=f'<div id="x-row" class="h">{digit_row("xr", 43418, size=60)}</div>',
   panel=w_c.stem(Q["id"], "כתבו פונקציה רקורסיבית שמחזירה 1 אם כל ספרה במיקום זוגי זוגית, וכל ספרה במיקום אי-זוגי "
                  "אי-זוגית (מיקומים מימין, מ-0). אחרת 0.")
         + st.card("x-c1", "rule", "🔑 כל קריאה בודקת זוג: מיקום זוגי, ואז מיקום אי-זוגי")
         + st.card("x-c2", "ex", f"וממשיכים על {m('n / 100')}: שוב מתחילים במיקום זוגי"))

exam2 = Scene("exam2", "הפתרון", [
    P(f"הבסיס: {m('n == 0')}, לא נשארו ספרות, ואין הפרה: מחזירים אחת.", do=show("dc-m2", "dc-m3"),
      say="הבסיס: אֶן שווה אפס, לא נשארו ספרות, ואין הפרה: מחזירים אחת."),
    P("הספרה האחרונה במיקום זוגי. אם היא אי-זוגית, מחזירים אפס.", do=hide("dc-m2", "dc-m3") + show("dc-m4", "dc-m5")),
    P(f"מוחקים אותה. ואם עכשיו {m('n')} הוא אפס, הספרה הייתה יחידה, ומחזירים אחת.",
      do=hide("dc-m4", "dc-m5") + show("dc-m6", "dc-m7", "dc-m8"),
      say="מוחקים אותה. ואם עכשיו אֶן הוא אפס, הספרה הייתה יחידה, ומחזירים אחת."),
    P("הספרה הבאה במיקום אי-זוגי. אם היא זוגית, מחזירים אפס. ואחרת, קוראים על המספר בלי עוד ספרה.",
      do=hide("dc-m6", "dc-m7", "dc-m8") + show("dc-m9", "dc-m10", "dc-m11")),
    P(f"נריץ: {m('43418')}. שמונה זוגית, אחת אי-זוגית, ממשיכים לארבע מאות שלושים וארבע.",
      do=hide("dc-m9", "dc-m10", "dc-m11") + show("s1-f0", "s1-a0"),
      say="נריץ: ארבעים ושלושה אלף ארבע מאות ושמונה עשרה. שמונה זוגית, אחת אי-זוגית, ממשיכים לארבע מאות שלושים וארבע."),
    P("ארבע זוגית, שלוש אי-זוגית, ממשיכים לארבע. ארבע זוגית, ואחריה לא נשאר כלום: אחת.",
      do=hide("s1-a0") + show("s1-f1", "s1-f2", "s1-v2", "s1-v1", "s1-v0")),
    P(f"ועל {m('343518')}: הזוג הראשון תקין, אבל בקריאה השנייה, במיקום שתיים, יש חמש. אי-זוגית: אפס.",
      do=show("s2-f0", "s2-f1", "s2-v1", "s2-v0"),
      say="ועל שלוש מאות ארבעים ושלושה אלף חמש מאות ושמונה עשרה: הזוג הראשון תקין, אבל בקריאה השנייה, במיקום שתיים, יש חמש. אי-זוגית: אפס."),
    P("המלכודת: לשכוח את הבדיקה האמצעית. במספר עם ספרה אחת, אחרי המחיקה נשאר אפס.", do=show("dc-m7", "x-t1")),
    P("ואפס הוא ספרה זוגית, אז הפונקציה הייתה מחזירה אפס בטעות, למשל על המספר ארבע.", do=show("x-t2"), hold=0.6),
], stage='<div class="cc-stack" style="gap:16px">' + w_c.code("dc", DP_SRC, size=23)
         + wr.stack("s1", DP1_FR, size=21, indent=24) + wr.stack("s2", DP2_FR, size=21, indent=24) + '</div>',
   panel=w_c.stem(Q["id"], "ספרה במיקום זוגי זוגית, ובמיקום אי-זוגי אי-זוגית.")
         + st.card("x-t1", "trap", f"⚠️ בלי הבדיקה {m('if (n == 0)')} באמצע, ספרה יחידה נכשלת")
         + st.card("x-t2", "ex", f"{m('4')}: אחרי המחיקה {m('n = 0')}, ו-{m('0')} זוגית, אז היה חוזר {m('0')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הספרה האחרונה היא שארית החלוקה בעשר, ושאר המספר הוא החילוק בעשר.", do=show("r-1")),
    P("הצעד מטפל בספרה האחרונה, וקורא לעצמו על שאר המספר.", do=show("r-2")),
    P("בוחרים בסיס בזהירות, ובודקים מה הוא מחזיר על אפס ועל ספרה אחת.", do=show("r-3")),
    P("ואם צריך לדעת מיקום, אפשר לבדוק שתי ספרות בכל קריאה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=digit_row("rr", 5293, size=60).replace(' class="h" style="font-size', ' style="font-size'),
   panel=st.card("r-1", "rule", f"🔑 {m('n % 10')}: ספרה אחרונה. {m('n / 10')}: השאר")
         + st.card("r-2", "rule", "🔑 צעד: מטפלים בספרה, קוראים על השאר")
         + st.card("r-3", "trap", f"⚠️ בודקים את הבסיס על {m('0')} ועל ספרה אחת")
         + st.card("r-4", "ex", "מיקום זוגי ואי-זוגי: שתי ספרות בכל קריאה"))

SCENES = [title, idea, ex1, ex2, exam, exam2, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R04", "recursion", "ספרות של מספר", SCENES, bank={"19A-B-Q2": None})
