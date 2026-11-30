# -*- coding: utf-8 -*-
"""R01 · קריאה, בסיס וצעד — video script (build: tools/video/vid.py R01).

Source: courses/recursion/C01.js (lesson + goal: find the base case and the recursive step, and compute what a small
recursive function returns). Exam anchor: 19A-B-Q1 (fn(x, y) with the +1 / -1 steps, which returns x+y), an open
question (bank key None) that no guided quiz uses. Its sibling 19A-A-Q1 (the product x*y) is in the R10 boss quiz and
is not shown or solved here.
Avoided on purpose: every quiz function of the course (C01: factorial f(4), h with base 5, the calls counter, pow2,
the no-base f(n)=n+f(n-1); C02-Q1 a+f(a,b-1); C04-Q6 1+c(n/10); …) and the lesson's sumTo.
Worked examples (own): f(n) = n*n + f(n-1) with f(0)=0 -> f(3) = 14; g(n) = 1 + g(n/2) with g(1)=0 -> g(8) = 3,
and g(0) never reaches its base (0/2 = 0) and crashes.
Every value is computed by a Python mirror (w_recursion.trace) and, where a C compiler exists, by compiling and running
the exact code on screen with clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_recursion as wr

# ---------------------------------------------------------------- functions (verified)
F_SRC = """int f(int n) {
    if (n == 0)
        return 0;
    return n * n + f(n - 1);
}"""
R1, C1 = wr.trace(lambda rec, n: 0 if n == 0 else n * n + rec(n - 1), 3)
assert R1 == 14 and [c[0][0] for c in C1] == [3, 2, 1, 0] and [c[1] for c in C1] == [14, 5, 1, 0]
w_c.check(F_SRC, 'printf("%d", f(3));', "14")
F_FR = [("f(3)", "3*3 + f(2)", "14"), ("f(2)", "2*2 + f(1)", "5"), ("f(1)", "1*1 + f(0)", "1"), ("f(0)", None, "0")]
assert [int(v) for _, _, v in F_FR] == [c[1] for c in C1]

G_SRC = """int g(int n) {
    if (n == 1)
        return 0;
    return 1 + g(n / 2);
}"""
R2, C2 = wr.trace(lambda rec, n: 0 if n == 1 else 1 + rec(n // 2), 8)
assert R2 == 3 and [c[0][0] for c in C2] == [8, 4, 2, 1] and [c[1] for c in C2] == [3, 2, 1, 0]
w_c.check(G_SRC, 'printf("%d", g(8));', "3")
assert 0 // 2 == 0                                         # g(0) calls g(0) again: the base n == 1 is never reached
if w_c.CC:
    assert w_c.run(w_c.main_of(G_SRC, 'printf("%d", g(0));')) == "CRASH"
G_FR = [("g(8)", "1 + g(4)", "3"), ("g(4)", "1 + g(2)", "2"), ("g(2)", "1 + g(1)", "1"), ("g(1)", None, "0")]
assert [int(v) for _, _, v in G_FR] == [c[1] for c in C2]

# exam 19A-B-Q1: the printed code has "If" (a typo for "if"); it is shown as printed and run with "if"
Q = BANK["19A-B-Q1"]
assert "If (y==0)" in Q["question"] and "fn(x, y+1) - 1" in Q["question"] and "תשובה **c**" in Q["solution"]
FN_SHOW = """int fn (int x, int y)
{
    If (y==0)
        return x;
    if (y<0)
        return fn(x, y+1) - 1;
    return fn(x, y-1) + 1;
}"""
FN_RUN = FN_SHOW.replace("If (", "if (")


def fn_py(rec, x, y):
    if y == 0:
        return x
    if y < 0:
        return rec(x, y + 1) - 1
    return rec(x, y - 1) + 1


RA, CA = wr.trace(fn_py, 5, 3)
RB, CB = wr.trace(fn_py, 5, -3)
assert RA == 8 and [c[1] for c in CA] == [8, 7, 6, 5] and len(CA) == 4
assert RB == 2 and [c[1] for c in CB] == [2, 3, 4, 5] and len(CB) == 4
for x in range(-6, 7):                                     # the claim: fn(x, y) = x + y for every sign of y
    for y in range(-6, 7):
        assert wr.trace(fn_py, x, y)[0] == x + y
        assert wr.trace(fn_py, x, y)[0] != x - y or y == 0  # "difference" is wrong as soon as y != 0
w_c.check(FN_RUN, 'printf("%d %d %d", fn(5, 3), fn(5, -3), fn(-4, 2));', "8 2 -2")
if w_c.CC:
    assert w_c.run(w_c.main_of(FN_SHOW, "")) == "COMPILE_ERROR"   # "If" really is a typo
FA = [("fn(5,3)", "fn(5,2) + 1", "8"), ("fn(5,2)", "fn(5,1) + 1", "7"), ("fn(5,1)", "fn(5,0) + 1", "6"),
      ("fn(5,0)", None, "5")]
FB = [("fn(5,-3)", "fn(5,-2) - 1", "2"), ("fn(5,-2)", "fn(5,-1) - 1", "3"), ("fn(5,-1)", "fn(5,0) - 1", "4"),
      ("fn(5,0)", None, "5")]
assert [int(v) for *_, v in FA] == [c[1] for c in CA] and [int(v) for *_, v in FB] == [c[1] for c in CB]
OPTS = [("a", "הפרש בין " + m("x") + " ל-" + m("y")), ("b", "הפרש בין " + m("y") + " ל-" + m("x")),
        ("c", "סכום " + m("x") + " ו-" + m("y")), ("d", "מכפלת " + m("x") + " ו-" + m("y+1")),
        ("e", "מכפלת " + m("x") + " ו-" + m("y-1")), ("f", "אף אחת מהתשובות")]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר פונקציה רקורסיבית: פונקציה שקוראת לעצמה."),
    P("נלמד לזהות את מקרה הבסיס ואת הצעד, ונחשב מה פונקציה כזו מחזירה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">R01 · רקורסיה</div><h1>קריאה, בסיס וצעד</h1>'
         '<p>לזהות מקרה בסיס וצעד רקורסיבי, ולחשב מה מחזירה פונקציה רקורסיבית קטנה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("פונקציה רקורסיבית היא פונקציה שקוראת לעצמה, על בעיה קטנה יותר.", do=show("i-code")),
    P("יש לה תמיד שני חלקים. החלק הראשון: **מקרה הבסיס**.", do=show("ic-m1", "ic-m2", "ic-t1")),
    P(f"קלט כל כך קטן, שעונים עליו ישר. כאן: כש-{m('n')} שווה אפס, מחזירים אפס.", do=show("i-c1"),
      say="קלט כל כך קטן, שעונים עליו ישר, בלי קריאה נוספת. כאן: כשאֶן שווה אפס, מחזירים אפס."),
    P("החלק השני: **הצעד הרקורסיבי**.", do=hide("ic-m1", "ic-m2") + show("ic-m3", "ic-t3")),
    P(f"הפונקציה קוראת לעצמה עם {m('n - 1')}, קלט קטן יותר, ומשתמשת בתשובה שחזרה.", do=show("i-c2"),
      say="הפונקציה קוראת לעצמה עם אֶן פחות אחת, קלט קטן יותר, ומשתמשת בתשובה שחזרה."),
    P(f"בכל קריאה {m('n')} קטן באחת, ולכן בסוף מגיעים לאפס, והקריאות נעצרות.", do=show("i-c3"), hold=0.5,
      say="בכל קריאה אֶן קטן באחת, ולכן בסוף מגיעים לאפס, והקריאות נעצרות."),
], stage=f'<div id="i-code" class="h">{w_c.code("ic", F_SRC, size=40, tags={1: "בסיס", 3: "צעד"})}</div>',
   panel=st.card("i-c1", "rule", "🔑 <b>בסיס</b>: עונים ישר, בלי קריאה נוספת")
         + st.card("i-c2", "rule", "🔑 <b>צעד</b>: קוראים לעצמנו עם קלט <b>קטן יותר</b>")
         + st.card("i-c3", "ex", f"{m('n')} יורד באחת בכל קריאה, עד שמגיע לבסיס {m('n == 0')}"))

ex1 = Scene("ex1", "דוגמה: חישוב", [
    P(f"נחשב את {m('f(3)')}. {m('n')} שווה שלוש, זה לא אפס, ולכן מגיעים לצעד.", do=show("s1-f0", "s1-a0", "e1-m3"),
      say="נחשב את אֶף של שלוש. אֶן שווה שלוש, זה לא אפס, ולכן מגיעים לצעד."),
    P(f"{m('f(3)')} צריכה את {m('f(2)')}, אז היא מחכה, ונפתחת קריאה חדשה.", do=hide("s1-a0") + show("s1-f1", "s1-a1"),
      say="אֶף של שלוש צריכה את אֶף של שתיים, אז היא מחכה, ונפתחת קריאה חדשה."),
    P(f"{m('f(2)')} מחכה ל-{m('f(1)')}, ו-{m('f(1)')} מחכה ל-{m('f(0)')}.",
      do=hide("s1-a1") + show("s1-f2", "s1-f3", "s1-a3"),
      say="אֶף של שתיים מחכה לאֶף של אחת, ואֶף של אחת מחכה לאֶף של אפס."),
    P(f"{m('f(0)')} היא מקרה הבסיס: היא מחזירה אפס מיד.", do=hide("e1-m3") + show("e1-m1", "e1-m2", "s1-v3"),
      say="אֶף של אפס היא מקרה הבסיס: היא מחזירה אפס מיד."),
    P(f"עכשיו חוזרים למעלה. {m('f(1)')} מחזירה אחת כפול אחת ועוד אפס: אחת.",
      do=hide("s1-a3", "e1-m1", "e1-m2") + show("s1-a2", "s1-v2"),
      say="עכשיו חוזרים למעלה. אֶף של אחת מחזירה אחת כפול אחת ועוד אפס: אחת."),
    P(f"{m('f(2)')} מחזירה ארבע ועוד אחת: חמש.", do=hide("s1-a2") + show("s1-a1", "s1-v1"),
      say="אֶף של שתיים מחזירה ארבע ועוד אחת: חמש."),
    P(f"ו-{m('f(3)')} מחזירה תשע ועוד חמש: ארבע עשרה.", do=hide("s1-a1") + show("s1-a0", "s1-v0", "e1-c1"), hold=0.4,
      say="ואֶף של שלוש מחזירה תשע ועוד חמש: ארבע עשרה."),
    P("שימו לב לסדר: הקריאות יורדות עד הבסיס, והערכים חוזרים למעלה בסדר הפוך.", do=show("e1-c2")),
    P(f"וכל קריאה היא עותק נפרד, עם {m('n')} משלה. אצל {m('f(3)')}, {m('n')} נשאר שלוש כל הזמן.", do=show("e1-c3"),
      hold=0.5, say="וכל קריאה היא עותק נפרד, עם אֶן משלה. אצל אֶף של שלוש, אֶן נשאר שלוש כל הזמן."),
], stage='<div class="cc-stack">' + w_c.code("e1", F_SRC, size=30) + wr.stack("s1", F_FR, size=32) + '</div>',
   panel=st.card("e1-c1", "ex", m("f(3) = 9 + 4 + 1 + 0 = 14"))
         + st.card("e1-c2", "rule", "🔑 יורדים עד הבסיס, ומחשבים <b>בדרך חזרה</b>")
         + st.card("e1-c3", "rule", f"🔑 לכל קריאה עותק משלה של {m('n')}"))

ex2 = Scene("ex2", "קלט קטן יותר", [
    P(f"״קטן יותר״ לא חייב להיות פחות אחת. כאן הצעד מחלק את {m('n')} בשתיים.", do=show("e2-m3"),
      say="קטן יותר לא חייב להיות פחות אחת. כאן הצעד מחלק את אֶן בשתיים."),
    P(f"{m('g(8)')} קוראת ל-{m('g(4)')}, זו ל-{m('g(2)')}, וזו ל-{m('g(1)')}.",
      do=show("s2-f0", "s2-f1", "s2-f2", "s2-f3", "s2-a3"),
      say="גִ'י של שמונה קוראת לגִ'י של ארבע, זו לגִ'י של שתיים, וזו לגִ'י של אחת."),
    P(f"{m('g(1)')} היא הבסיס, ומחזירה אפס.", do=hide("e2-m3") + show("e2-m1", "e2-m2", "s2-v3"),
      say="גִ'י של אחת היא הבסיס, ומחזירה אפס."),
    P("בדרך חזרה כל קריאה מוסיפה אחת: אחת, שתיים, שלוש.", do=hide("s2-a3", "e2-m1", "e2-m2") + show("s2-v2", "s2-v1", "s2-v0", "s2-a0")),
    P(f"אז {m('g(8)')} מחזירה שלוש: כמה פעמים חוצים את שמונה עד שמגיעים לאחת.", do=show("e2-c1"), hold=0.4,
      say="אז גִ'י של שמונה מחזירה שלוש: כמה פעמים חוצים את שמונה עד שמגיעים לאחת."),
    P(f"אבל זהירות: {m('g(0)')} לא מגיעה לבסיס. אפס חלקי שתיים זה שוב אפס.", do=hide("s2-a0") + show("e2-c2"),
      say="אבל זהירות: גִ'י של אפס לא מגיעה לבסיס. אפס חלקי שתיים זה שוב אפס."),
    P("הקריאות לא נעצרות, המחסנית מתמלאת, והתוכנית קורסת.", hold=0.5),
    P("לכן הבסיס צריך להיות כזה **שהצעד באמת מגיע אליו**.", do=show("e2-c3"), hold=0.4),
], stage='<div class="cc-stack">' + w_c.code("e2", G_SRC, size=30) + wr.stack("s2", G_FR, size=32) + '</div>',
   panel=st.card("e2-c1", "ex", m("g(8) = 1 + 1 + 1 + 0 = 3"))
         + st.card("e2-c2", "trap", f"⚠️ {m('g(0)')} לא מגיעה לבסיס לעולם<br>{m('0 / 2 == 0')}")
         + st.card("e2-c3", "rule", "🔑 בודקים שכל קלט חוקי <b>מגיע</b> לבסיס"))

exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: מה מחזירה הפונקציה {m('fn')}? בוחרים תשובה מהרשימה, ומנמקים.", do=show("x-code"),
      say="שאלה ממבחן: מה מחזירה הפונקציה אֶף אֶן? בוחרים תשובה מהרשימה, ומנמקים."),
    P(f"קודם כל, ה-{m('If')} כתוב באות גדולה. זו טעות הקלדה, והכוונה ל-{m('if')}.", do=show("xc-x2", "xc-t2"),
      say="קודם כל, ה-איף כתוב באות גדולה. זו טעות הקלדה, והכוונה לאיף רגיל."),
    P(f"מקרה הבסיס: כש-{m('y')} שווה אפס, מחזירים את {m('x')}.", do=hide("xc-x2") + show("xc-m2", "xc-m3"),
      say="מקרה הבסיס: כשוַואי שווה אפס, מחזירים את אִקְס."),
    P(f"{m('y')} חיובי יורד באחת, ו-{m('y')} שלילי עולה באחת. בשני המקרים הוא מתקרב לאפס.",
      do=hide("xc-m2", "xc-m3") + show("xc-m4", "xc-m5", "xc-m6"),
      say="וַואי חיובי יורד באחת, ווַואי שלילי עולה באחת. בשני המקרים הוא מתקרב לאפס."),
    P(f"נריץ דוגמה: {m('fn(5,3)')}. שלוש קריאות, עד ש-{m('y')} מגיע לאפס.",
      do=hide("xc-m4", "xc-m5", "xc-m6") + show("sa-f0", "sa-f1", "sa-f2", "sa-f3"),
      say="נריץ דוגמה: אֶף אֶן של חמש ושלוש. שלוש קריאות, עד שוַואי מגיע לאפס."),
    P("הבסיס מחזיר חמש, ובדרך חזרה כל קריאה מוסיפה אחת: שש, שבע, שמונה.", do=show("sa-v3", "sa-v2", "sa-v1", "sa-v0")),
    P(f"עכשיו {m('y')} שלילי: {m('fn(5,-3)')}. כאן כל קריאה בדרך חזרה מחסירה אחת.",
      do=show("sb-f0", "sb-f1", "sb-f2", "sb-f3"),
      say="עכשיו וַואי שלילי: אֶף אֶן של חמש ומינוס שלוש. כאן כל קריאה בדרך חזרה מחסירה אחת."),
    P("מחמש יורדים: ארבע, שלוש, שתיים. וזה בדיוק חמש ועוד מינוס שלוש.", do=show("sb-v3", "sb-v2", "sb-v1", "sb-v0"),
      hold=0.3),
    P(f"אז התשובה: סכום {m('x')} ו-{m('y')}, לכל סימן של {m('y')}.", do=show("q-ok-c"), hold=0.3,
      say="אז התשובה: סכום אִקְס ווַואי, לכל סימן של וַואי."),
    P(f"והנימוק: {m('y')} חיובי מוסיף אחת {m('y')} פעמים, ושלילי מחסיר אחת, מינוס {m('y')} פעמים.",
      say="והנימוק: וַואי חיובי מוסיף אחת, וַואי פעמים. וַואי שלילי מחסיר אחת, מינוס וַואי פעמים."),
    P("המלכודת: לראות את המינוס אחת ולבחור הפרש. אבל המינוס בא מהסימן של הקלט, וזה עדיין סכום.",
      do=show("q-x-a", "q-x-b", "q-n-a"), hold=0.6),
], stage='<div class="cc-stack">'
         f'<div id="x-code" class="h">{w_c.code("xc", FN_SHOW, size=27, tags={2: "טעות הקלדה: if"})}</div>'
         '<div style="display:flex;gap:30px;align-items:flex-start">'
         + wr.stack("sa", FA, size=23, indent=22) + wr.stack("sb", FB, size=23, indent=22) + '</div></div>',
   panel=w_c.stem(Q["id"], f"מה מחזירה הפונקציה {m('fn')}? בחרו תשובה ונמקו.")
         + st.options("q", OPTS, notes={"a": "המלכודת"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לכל פונקציה רקורסיבית יש מקרה בסיס, שעונה ישר בלי קריאה.", do=show("r-1")),
    P("ויש צעד, שקורא לאותה פונקציה עם קלט קטן יותר.", do=show("r-2")),
    P("כדי לחשב: יורדים בקריאות עד הבסיס, ומחשבים את הערכים בדרך חזרה למעלה.", do=show("r-3")),
    P("ובודקים שהצעד באמת מגיע לבסיס, אחרת התוכנית קורסת. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", F_SRC, size=36, tags={1: "בסיס", 3: "צעד"}).replace(' class="cc-tag h"', ' class="cc-tag"')
         + '</div>',
   panel=st.card("r-1", "rule", "🔑 <b>בסיס</b>: עונים ישר")
         + st.card("r-2", "rule", "🔑 <b>צעד</b>: אותה פונקציה, קלט קטן יותר")
         + st.card("r-3", "ex", "יורדים עד הבסיס, מחשבים בדרך חזרה")
         + st.card("r-4", "trap", "⚠️ בסיס שלא מושג: התוכנית קורסת"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R01", "recursion", "קריאה, בסיס וצעד", SCENES, bank={"19A-B-Q1": None})
