# -*- coding: utf-8 -*-
"""R09 · לכתוב פונקציה רקורסיבית — video script (build: tools/video/vid.py R09).

Source: courses/recursion/C09.js (goal: write a recursive function from scratch with three questions: base, step,
combine). Exam part: an original question "בסגנון מבחן" (VIDEO_PLAN: no free bank anchor for R09): write
up_digits(n), 1 if the digits of n never go down from left to right (1337 -> 1, 1327 -> 0, 5 -> 1). bank={}.
Avoided on purpose: every quiz function of the course (C09: binary ones, isPal, the power bug, product of digits, the
fast power g(3,5); 19A-A-Q2 palindrome, 24A-A-Q3 binary ones, 22A-A-Q2 increasing run of an array (boss); C04:
digit sum, count of 7s; C05: isAscending (its fill-in answer is the general "a + 1, n - 1" pattern that the C05 lesson
already shows)). No bank question asks for up_digits, odd_sum or alt (searched questions.json).
Worked examples (own): odd_sum(52734) = 3 + 2 = 5 (digits at odd positions from the right; base n < 10 -> 0, step
n / 100); alt({3,-1,4,-1,5}) = 1 and alt({2,-7,-1,8}) = 0 (signs alternate; base n <= 1).
Every value is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr

# ---------------------------------------------------------------- example 1: sum of the digits at odd positions
OS_SRC = """int odd_sum(int n) {
    if (n < 10)
        return 0;
    return n / 10 % 10 + odd_sum(n / 100);
}"""


def os_py(rec, n):
    return 0 if n < 10 else n // 10 % 10 + rec(n // 100)


def os_truth(n):
    return sum(int(d) for i, d in enumerate(str(n)[::-1]) if i % 2 == 1)


RO, CO = wr.trace(os_py, 52734)
assert RO == 5 and [c[0][0] for c in CO] == [52734, 527, 5] and [c[1] for c in CO] == [5, 2, 0]
assert wr.trace(os_py, 7)[0] == 0 and wr.trace(os_py, 47)[0] == 4
for n in range(0, 30000):
    assert wr.trace(os_py, n)[0] == os_truth(n)
w_c.check(OS_SRC, 'printf("%d %d %d", odd_sum(7), odd_sum(47), odd_sum(52734));', "0 4 5")
OS_FR = [("odd_sum(52734)", "3 + odd_sum(527)", "5"), ("odd_sum(527)", "2 + odd_sum(5)", "2"), ("odd_sum(5)", None, "0")]
assert [int(v) for *_, v in OS_FR] == [c[1] for c in CO]

# ---------------------------------------------------------------- example 2: alternating signs
ALT_SRC = """int alt(int* a, int n) {
    if (n <= 1)
        return 1;
    if ((a[0] > 0) == (a[1] > 0))
        return 0;
    return alt(a + 1, n - 1);
}"""
A1, A2 = [3, -1, 4, -1, 5], [2, -7, -1, 8]


def alt_of(a):
    def f(rec, i):
        n = len(a) - i
        if n <= 1:
            return 1
        if (a[i] > 0) == (a[i + 1] > 0):
            return 0
        return rec(i + 1)
    return wr.trace(f, 0)


RA1, CA1 = alt_of(A1)
RA2, CA2 = alt_of(A2)
assert RA1 == 1 and len(CA1) == 5 and RA2 == 0 and len(CA2) == 2
import itertools
for L in range(0, 6):
    for a in itertools.product([-3, -1, 2, 5], repeat=L):
        assert alt_of(list(a))[0] == int(all((a[i] > 0) != (a[i + 1] > 0) for i in range(L - 1)))
w_c.check(ALT_SRC, 'int a[] = {3, -1, 4, -1, 5}; int b[] = {2, -7, -1, 8}; printf("%d %d %d", alt(a, 5), alt(b, 4), alt(a, 1));',
          "1 0 1")


def arr(pfx, vals, size=38):
    ov = "position:absolute;top:-5px;bottom:-5px;left:-5px;right:-5px;border-radius:12px;"
    cells = []
    for i, v in enumerate(vals):
        col = "#4ade80" if v > 0 else "#fb7185"
        cells.append(
            f'<div style="position:relative;width:{round(size * 2.2)}px;height:{round(size * 1.7)}px;display:flex;'
            f'align-items:center;justify-content:center;background:var(--card);border:2px solid var(--line);'
            f'border-radius:10px;font-family:Consolas,monospace;font-size:{size}px;color:{col}">'
            f'<span style="position:relative">{v}</span>'
            f'<i id="{pfx}-k{i}" class="h" style="{ov}border:5px solid var(--brand)"></i>'
            f'<i id="{pfx}-x{i}" class="h" style="{ov}border:5px solid var(--bad)"></i></div>')
    return f'<div id="{pfx}" dir="ltr" style="display:flex;gap:10px">{"".join(cells)}</div>'


# ---------------------------------------------------------------- exam-style: digits that never go down
UD_SRC = """int up_digits(int n) {
    if (n < 10)
        return 1;
    if (n % 10 < n / 10 % 10)
        return 0;
    return up_digits(n / 10);
}"""


def ud_py(rec, n):
    if n < 10:
        return 1
    if n % 10 < n // 10 % 10:
        return 0
    return rec(n // 10)


def ud_truth(n):
    s = str(n)
    return int(all(s[i] <= s[i + 1] for i in range(len(s) - 1)))


R1, C1 = wr.trace(ud_py, 1337)
R2, C2 = wr.trace(ud_py, 1327)
assert R1 == 1 and [c[0][0] for c in C1] == [1337, 133, 13, 1] and R2 == 0 and [c[0][0] for c in C2] == [1327, 132]
assert wr.trace(ud_py, 5)[0] == 1
for n in range(0, 30000):
    assert wr.trace(ud_py, n)[0] == ud_truth(n)
w_c.check(UD_SRC, 'printf("%d %d %d %d", up_digits(1337), up_digits(1327), up_digits(5), up_digits(10));', "1 0 1 0")
UD1_FR = [("up_digits(1337)", "7 >= 3, up_digits(133)", "1"), ("up_digits(133)", "3 >= 3, up_digits(13)", "1"),
          ("up_digits(13)", "3 >= 1, up_digits(1)", "1"), ("up_digits(1)", None, "1")]
UD2_FR = [("up_digits(1327)", "7 >= 2, up_digits(132)", "0"), ("up_digits(132)", "2 < 3", "0")]
assert [int(v) for *_, v in UD1_FR] == [c[1] for c in C1] and [int(v) for *_, v in UD2_FR] == [c[1] for c in C2]
# the trap: comparing with "<=" makes equal neighbours a violation (1337 has 3, 3)
assert wr.trace(lambda rec, n: 1 if n < 10 else (0 if n % 10 <= n // 10 % 10 else rec(n // 10)), 1337)[0] == 0

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו קראנו פונקציות רקורסיביות. בסרטון הזה נכתוב אותן בעצמנו, מאפס."),
    P("נשתמש בשלוש שאלות קבועות: מה הבסיס, מה הצעד, ואיך מחברים."),
    P("ובסוף נכתוב פתרון לשאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R09 · רקורסיה</div><h1>לכתוב פונקציה רקורסיבית</h1>'
         '<p>לכתוב פונקציה רקורסיבית מאפס לפי שלוש שאלות: בסיס, צעד, וחיבור.</p>', layout="title")

ex1 = Scene("ex1", "שלוש שאלות", [
    P("המשימה: סכום הספרות שבמיקומים האי-זוגיים, כשסופרים מימין ומאפס.", do=show("o-c0")),
    P("בחמישים ושניים אלף שבע מאות שלושים וארבע: במיקום אחת יש שלוש, ובמיקום שלוש יש שתיים. הסכום: חמש."),
    P("**שאלה ראשונה: הבסיס.** מה הקלט הקטן ביותר? מספר עם ספרה אחת. אין לו מיקום אחת, אז התשובה אפס.",
      do=show("oc-l0", "oc-l1", "oc-l2", "oc-l4", "o-c1")),
    P(f"**שאלה שנייה: הצעד.** איך מקטינים? מוחקים **שתי** ספרות, עם {m('n / 100')}. כך המיקומים שנשארים שומרים על הזוגיות.",
      do=show("o-c2"), say="שאלה שנייה: הצעד. איך מקטינים? מוחקים שתי ספרות, עם אֶן חלקי מאה. כך המיקומים שנשארים שומרים על הזוגיות."),
    P(f"**שאלה שלישית: החיבור.** מה עושים עם מה שמחקנו? מוסיפים את הספרה של מיקום אחת: {m('n / 10 % 10')}.",
      do=show("oc-l3", "o-c3"), say="שאלה שלישית: החיבור. מה עושים עם מה שמחקנו? מוסיפים את הספרה של מיקום אחת: אֶן חלקי עשר, מודולו עשר."),
    P("ובודקים על שלושה קלטים. שבע: ספרה אחת, אפס. ארבעים ושבע: ארבע.", do=show("o-c4")),
    P("והמספר הגדול: שלוש, ועוד שתיים מהקריאה על חמש מאות עשרים ושבע, ועוד אפס מהבסיס. חמש, כמו שציפינו.",
      do=show("so-f0", "so-f1", "so-f2", "so-v2", "so-v1", "so-v0"), hold=0.4),
], stage='<div class="cc-stack">' + w_c.code("oc", OS_SRC, size=28, lines_hidden=range(5))
         + wr.stack("so", OS_FR, size=26, indent=30) + '</div>',
   panel=st.card("o-c0", "ex", f"{m('52734')}: מיקום 1 → {m('3')}, מיקום 3 → {m('2')}")
         + st.card("o-c1", "rule", f"🔑 <b>בסיס</b>: {m('n < 10')} → {m('0')}")
         + st.card("o-c2", "rule", f"🔑 <b>צעד</b>: {m('n / 100')}")
         + st.card("o-c3", "rule", f"🔑 <b>חיבור</b>: {m('n / 10 % 10 + ...')}")
         + st.card("o-c4", "ex", f"בדיקה: {m('7 → 0')}, {m('47 → 4')}, {m('52734 → 5')}"))

ex2 = Scene("ex2", "דוגמה במערך", [
    P("משימה שנייה: לבדוק אם הסימנים במערך מתחלפים: חיובי, שלילי, חיובי, וכן הלאה. אין במערך אפסים.", do=show("a-arr")),
    P(f"**בסיס:** מערך עם איבר אחד, או ריק, תמיד מתחלף. לכן {m('n <= 1')} מחזיר אחת.",
      do=show("ac-l0", "ac-l1", "ac-l2", "ac-l6"), say="בסיס: מערך עם איבר אחד, או ריק, תמיד מתחלף. לכן אֶן קטן או שווה לאחת מחזיר אחת."),
    P("**חיבור:** משווים את שני האיברים הראשונים. אם הם באותו סימן, מצאנו הפרה ומחזירים אפס.",
      do=show("ac-l3", "ac-l4", "aa-k0", "aa-k1")),
    P(f"**צעד:** אחרת ממשיכים מהאיבר השני: {m('a + 1')} ו-{m('n - 1')}. האיבר השני ישמש שוב בזוג הבא.",
      do=show("ac-l5") + hide("aa-k0") + show("aa-k2"), say="צעד: אחרת ממשיכים מהאיבר השני: אֵיי ועוד אחת ואֶן פחות אחת. האיבר השני ישמש שוב בזוג הבא."),
    P("שלוש, מינוס אחת, ארבע, מינוס אחת, חמש: כל זוג מתחלף, ומגיעים לבסיס. התשובה אחת.",
      do=hide("aa-k1", "aa-k2") + show("a-c1")),
    P("ובמערך השני: שתיים ומינוס שבע מתחלפים, אבל מינוס שבע ומינוס אחת לא. מחזירים אפס.",
      do=show("b-arr", "ba-x1", "ba-x2", "a-c2"), hold=0.4),
    P("שימו לב: בבעיה הזו הבסיס הוא אחד, כי משווים זוג, ולזוג צריך שני איברים.", do=show("a-c3"), hold=0.4),
], stage='<div class="cc-stack" style="gap:22px">' + w_c.code("ac", ALT_SRC, size=26, lines_hidden=range(7))
         + f'<div id="a-arr" class="h">{arr("aa", A1)}</div><div id="b-arr" class="h">{arr("ba", A2)}</div></div>',
   panel=st.card("a-c1", "ex", m("alt({3,-1,4,-1,5}, 5) = 1"))
         + st.card("a-c2", "ex", m("alt({2,-7,-1,8}, 4) = 0"))
         + st.card("a-c3", "rule", f"🔑 משווים זוג? הבסיס {m('n <= 1')}"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: כתבו פונקציה רקורסיבית {m('up_digits')}, שמחזירה אחת אם הספרות לא יורדות אף פעם, משמאל לימין.",
      say="שאלה בסגנון מבחן: כתבו פונקציה רקורסיבית, אַפ דִיגִ'יטְס, שמחזירה אחת אם הספרות לא יורדות אף פעם, משמאל לימין."),
    P("למשל אלף שלוש מאות שלושים ושבע: אחת, שלוש, שלוש, שבע. לא יורדות, אז אחת. ואלף שלוש מאות עשרים ושבע: אפס."),
    P("**בסיס:** ספרה אחת. אין מה להשוות, התשובה אחת.", do=show("uc-l0", "uc-l1", "uc-l2", "uc-l6")),
    P("**חיבור:** משווים את הספרה האחרונה לספרה שלפניה. אם האחרונה קטנה ממנה, זו ירידה: מחזירים אפס.",
      do=show("uc-l3", "uc-l4")),
    P(f"**צעד:** אחרת, מוחקים את הספרה האחרונה וממשיכים על {m('n / 10')}. הספרה שלפניה תיבדק שוב בזוג הבא.",
      do=show("uc-l5"), say="צעד: אחרת, מוחקים את הספרה האחרונה וממשיכים על אֶן חלקי עשר. הספרה שלפניה תיבדק שוב בזוג הבא."),
    P("נבדוק: אלף שלוש מאות שלושים ושבע עובר שלוש השוואות, מגיע לספרה אחת, ומחזיר אחת.",
      do=show("s1-f0", "s1-f1", "s1-f2", "s1-f3", "s1-v3", "s1-v2", "s1-v1", "s1-v0")),
    P("ובמספר השני, שתיים קטנה משלוש שלפניה: אפס כבר בקריאה השנייה.", do=show("s2-f0", "s2-f1", "s2-v1", "s2-v0")),
    P("ומספר עם ספרה אחת, כמו חמש, מחזיר אחת מהבסיס.", do=show("x-c1")),
    P(f"המלכודת: לכתוב קטן או שווה במקום קטן. אז שתי ספרות שוות, כמו שלוש ושלוש, נחשבות לירידה, והתשובה הופכת לאפס.",
      do=show("uc-x3", "x-c2"), hold=0.6),
], stage='<div class="cc-stack" style="gap:18px">' + w_c.code("uc", UD_SRC, size=25, lines_hidden=range(7))
         + wr.stack("s1", UD1_FR, size=21, indent=22) + wr.stack("s2", UD2_FR, size=21, indent=22) + '</div>',
   panel=w_c.stem(None, f"כתבו {m('int up_digits(int n)')}: 1 אם הספרות לא יורדות משמאל לימין, אחרת 0.")
         + st.card("x-c0", "ex", f"{m('1337 → 1')}&nbsp;&nbsp; {m('1327 → 0')}").replace(' h"', '"')
         + st.card("x-c1", "ex", f"{m('5 → 1')}: הבסיס")
         + st.card("x-c2", "trap", f"⚠️ {m('<')} ולא {m('<=')}: ספרות שוות מותרות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי לכתוב פונקציה רקורסיבית, שואלים שלוש שאלות.", do=show("r-1")),
    P("מה הקלט הקטן ביותר, ומה התשובה עליו. איך מקטינים את הקלט. ואיך מחברים את התשובה של השאר עם מה שהורדנו.",
      do=show("r-2")),
    P("ואם משווים זוג, הבסיס הוא כשנשאר פחות משניים: איבר אחד, או ספרה אחת.", do=show("r-3")),
    P("ובסוף בודקים על הקלט הקטן ביותר, על קלט קטן, ועל קלט רגיל. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", OS_SRC, size=32, tags={1: "בסיס", 3: "צעד וחיבור"}).replace(' class="cc-tag h"', ' class="cc-tag"')
         + '</div>',
   panel=st.card("r-1", "rule", "🔑 <b>בסיס</b>: הקלט הקטן ביותר")
         + st.card("r-2", "rule", "🔑 <b>צעד</b> ו<b>חיבור</b>: מקטינים, ומשלבים את מה שהורדנו")
         + st.card("r-3", "trap", "⚠️ משווים זוג? בסיס: איבר אחד או ספרה אחת")
         + st.card("r-4", "ex", "בודקים: הקטן ביותר, קטן, רגיל"))

SCENES = [title, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R09", "recursion", "לכתוב פונקציה רקורסיבית", SCENES, bank={})
