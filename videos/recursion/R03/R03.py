# -*- coding: utf-8 -*-
"""R03 · לפני או אחרי הקריאה: סדר ההדפסה — video script (build: tools/video/vid.py R03).

Source: courses/recursion/C03.js (goal: decide in which order a recursive function prints, from where the printf is
relative to the recursive call). Exam part: an original question "בסגנון מבחן" (VIDEO_PLAN: no free bank anchor for
R03): e(n) prints n before AND after a call on n - 2, base n <= 0; e(5) prints "5 3 1 1 3 5". bank={}.
Avoided on purpose: every quiz function of the course (C03: n*2 before / after the call with f(4) / g(4), the h(3)
that prints n and n*10, the k(3) whose base prints 0, the up() fill-in; C04-Q2 digits printed in reverse; C06-Q2
rev("abc"); C07-Q3 the print between two calls).
Worked examples (own): down(3) prints before the call -> "3 2 1"; up(3) prints after it -> "1 2 3"; p(3) prints
"n(" before and ")" after -> "3(2(1()))", traced on the call stack.
Every output is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr


def outseq(pfx, toks, size=34, width=None):
    """console box whose printed pieces appear one by one: {pfx}-k<i> (hidden). toks: [(text, cls)]"""
    col = {"dn": "#86efac", "up": "#fbbf24"}
    spans = "".join(f'<span id="{pfx}-k{i}" class="h" style="color:{col.get(c, "#86efac")}">{esc(t)}</span>'
                    for i, (t, c) in enumerate(toks))
    w = f"min-width:{width}px;" if width else ""
    return (f'<div id="{pfx}" class="cc-out" dir="ltr" style="font-size:{size}px;{w}">'
            f'<span style="color:var(--muted)">&gt;&nbsp;</span>{spans}</div>')


def run_prints(kind, n):
    """Python mirror: the pieces each function prints, in order, with 'dn' (before the call) / 'up' (after)"""
    out = []

    def down(n):
        if n == 0:
            return
        out.append((f"{n} ", "dn"))
        down(n - 1)

    def up(n):
        if n == 0:
            return
        up(n - 1)
        out.append((f"{n} ", "up"))

    def p(n):
        if n == 0:
            return
        out.append((f"{n}(", "dn"))
        p(n - 1)
        out.append((")", "up"))

    def e(n):
        if n <= 0:
            return
        out.append((f"{n} ", "dn"))
        e(n - 2)
        out.append((f"{n} ", "up"))
    {"down": down, "up": up, "p": p, "e": e}[kind](n)
    return out


DOWN_SRC = """void down(int n) {
    if (n == 0)
        return;
    printf("%d ", n);
    down(n - 1);
}"""
UP_SRC = """void up(int n) {
    if (n == 0)
        return;
    up(n - 1);
    printf("%d ", n);
}"""
D_OUT, U_OUT = run_prints("down", 3), run_prints("up", 3)
assert "".join(t for t, _ in D_OUT) == "3 2 1 " and "".join(t for t, _ in U_OUT) == "1 2 3 "
w_c.check(DOWN_SRC, "down(3);", "3 2 1 ")
w_c.check(UP_SRC, "up(3);", "1 2 3 ")
D_FR = [("down(3)", '"3 "  down(2)', ""), ("down(2)", '"2 "  down(1)', ""), ("down(1)", '"1 "  down(0)', ""),
        ("down(0)", None, "")]
U_FR = [("up(3)", 'up(2)  "3 "', ""), ("up(2)", 'up(1)  "2 "', ""), ("up(1)", 'up(0)  "1 "', ""), ("up(0)", None, "")]

P_SRC = """void p(int n) {
    if (n == 0)
        return;
    printf("%d(", n);
    p(n - 1);
    printf(")");
}"""
P_OUT = run_prints("p", 3)
assert "".join(t for t, _ in P_OUT) == "3(2(1()))" and [c for _, c in P_OUT] == ["dn"] * 3 + ["up"] * 3
w_c.check(P_SRC, "p(3);", "3(2(1()))")
P_FR = [("p(3)", '"3("  p(2)  ")"', ""), ("p(2)", '"2("  p(1)  ")"', ""), ("p(1)", '"1("  p(0)  ")"', ""),
        ("p(0)", None, "")]

E_SRC = """void e(int n) {
    if (n <= 0)
        return;
    printf("%d ", n);
    e(n - 2);
    printf("%d ", n);
}"""
E_OUT = run_prints("e", 5)
assert "".join(t for t, _ in E_OUT) == "5 3 1 1 3 5 "
w_c.check(E_SRC, "e(5);", "5 3 1 1 3 5 ")
E_FR = [("e(5)", '5  e(3)  5', ""), ("e(3)", '3  e(1)  3', ""), ("e(1)", '1  e(-1)  1', ""), ("e(-1)", None, "")]
OPTS = [("a", m("5 3 1 1 3 5")), ("b", m("5 3 1 3 5")), ("c", m("1 3 5 5 3 1")), ("d", m("5 3 1 -1 1 3 5")),
        ("e", m("5 4 3 2 1 1 2 3 4 5"))]
CORRECT = "a"
assert [o for o in OPTS if o[0] == CORRECT][0][1] == m("".join(t for t, _ in E_OUT).strip())
assert all(m("".join(t for t, _ in E_OUT).strip()) != h for k, h in OPTS if k != CORRECT)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נבין באיזה סדר פונקציה רקורסיבית מדפיסה."),
    P("נראה שהתשובה תלויה בשאלה אחת: האם ההדפסה באה לפני הקריאה, או אחריה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R03 · רקורסיה</div><h1>לפני או אחרי הקריאה: סדר ההדפסה</h1>'
         '<p>לקבוע באיזה סדר פונקציה רקורסיבית מדפיסה, לפי המקום של ההדפסה ביחס לקריאה.</p>', layout="title")

before = Scene("before", "הדפסה לפני הקריאה", [
    P(f"הנה {m('down')}: היא מדפיסה את {m('n')}, ורק **אחר כך** קוראת לעצמה.", do=show("d-code", "dc-m3"),
      say="הנה דָאוּן: היא מדפיסה את אֶן, ורק אחר כך קוראת לעצמה."),
    P(f"{m('down(3)')} מדפיסה שלוש מיד, ואז קוראת ל-{m('down(2)')}.",
      do=show("sd-f0", "sd-a0", "do-k0"), say="דָאוּן של שלוש מדפיסה שלוש מיד, ואז קוראת לדָאוּן של שתיים."),
    P(f"{m('down(2)')} מדפיסה שתיים, ו-{m('down(1)')} מדפיסה אחת.",
      do=hide("sd-a0") + show("sd-f1", "do-k1", "sd-f2", "do-k2", "sd-a2"),
      say="דָאוּן של שתיים מדפיסה שתיים, ודָאוּן של אחת מדפיסה אחת."),
    P(f"{m('down(0)')} היא הבסיס: חוזרת בלי להדפיס כלום.", do=hide("sd-a2", "dc-m3") + show("sd-f3", "sd-a3", "dc-m1", "dc-m2"),
      say="דָאוּן של אפס היא הבסיס: חוזרת בלי להדפיס כלום."),
    P("בדרך חזרה אין יותר מה לעשות. הפלט: שלוש, שתיים, אחת. **בסדר הכניסה.**",
      do=hide("sd-a3", "dc-m1", "dc-m2") + show("b-c1"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="d-code" class="h">{w_c.code("dc", DOWN_SRC, size=30)}</div>'
         '<div style="display:flex;gap:50px;align-items:center">' + wr.stack("sd", D_FR, size=28, indent=30)
         + outseq("do", D_OUT, width=220) + '</div></div>',
   panel=st.card("b-c1", "rule", "🔑 הדפסה <b>לפני</b> הקריאה: מודפס בדרך למטה, בסדר הכניסה"))

after = Scene("after", "הדפסה אחרי הקריאה", [
    P(f"עכשיו {m('up')}: אותן שורות, רק שההדפסה עברה **אחרי** הקריאה.", do=show("u-code", "uc-m4"),
      say="עכשיו אַפ: אותן שורות, רק שההדפסה עברה אחרי הקריאה."),
    P(f"{m('up(3)')} לא מדפיסה כלום עדיין. היא קוראת ל-{m('up(2)')}, ומחכה.", do=show("su-f0", "su-a0"),
      say="אַפ של שלוש לא מדפיסה כלום עדיין. היא קוראת לאַפ של שתיים, ומחכה."),
    P("וכך כל קריאה מחכה, עד הבסיס. בדרך למטה המסך נשאר ריק.",
      do=hide("su-a0") + show("su-f1", "su-f2", "su-f3", "su-a3")),
    P(f"הבסיס חוזר. עכשיו {m('up(1)')} ממשיכה מהשורה שאחרי הקריאה, ומדפיסה אחת.",
      do=hide("su-a3") + show("su-a2", "uo-k0"), say="הבסיס חוזר. עכשיו אַפ של אחת ממשיכה מהשורה שאחרי הקריאה, ומדפיסה אחת."),
    P(f"אחריה {m('up(2)')} מדפיסה שתיים, ובסוף {m('up(3)')} מדפיסה שלוש.",
      do=hide("su-a2") + show("uo-k1", "uo-k2", "su-a0"),
      say="אחריה אַפ של שתיים מדפיסה שתיים, ובסוף אַפ של שלוש מדפיסה שלוש."),
    P("הפלט: אחת, שתיים, שלוש. **בסדר היציאה**, ההפוך לסדר הכניסה.", do=hide("su-a0", "uc-m4") + show("a-c1"),
      hold=0.4),
    P("הסיבה: כל קריאה עומדת על הקריאה שלה, וחוזרת להדפיס רק כשהקריאה הפנימית הסתיימה.", do=show("a-c2"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="u-code" class="h">{w_c.code("uc", UP_SRC, size=30)}</div>'
         '<div style="display:flex;gap:50px;align-items:center">' + wr.stack("su", U_FR, size=28, indent=30)
         + outseq("uo", U_OUT, width=220) + '</div></div>',
   panel=st.card("a-c1", "rule", "🔑 הדפסה <b>אחרי</b> הקריאה: מודפס בדרך חזרה, בסדר הפוך")
         + st.card("a-c2", "ex", "הקריאה העמוקה ביותר חוזרת <b>ראשונה</b>, ולכן מדפיסה ראשונה"))

both = Scene("both", "הדפסה משני הצדדים", [
    P(f"ומה אם יש הדפסה גם לפני וגם אחרי? הנה {m('p')}.", do=show("p-code"), say="ומה אם יש הדפסה גם לפני וגם אחרי? הנה פִּי."),
    P("לפני הקריאה היא מדפיסה את המספר וסוגר פותח. אחרי הקריאה: סוגר סוגר.", do=show("pc-m3", "pc-m5")),
    P("בדרך למטה, כל קריאה מדפיסה את החלק הראשון שלה: שלוש, שתיים, אחת, כל אחד עם סוגר פותח.",
      do=hide("pc-m5") + show("sp-f0", "sp-f1", "sp-f2", "po-k0", "po-k1", "po-k2", "sp-a2")),
    P(f"{m('p(0)')} היא הבסיס, ולא מדפיסה כלום.", do=hide("sp-a2", "pc-m3") + show("sp-f3", "sp-a3", "pc-m1", "pc-m2"),
      say="פִּי של אפס היא הבסיס, ולא מדפיסה כלום."),
    P(f"בדרך חזרה כל קריאה מסיימת את מה שהתחילה: {m('p(1)')} סוגרת, אחריה {m('p(2)')}, ואחריה {m('p(3)')}.",
      do=hide("sp-a3", "pc-m1", "pc-m2") + show("pc-m5", "po-k3", "po-k4", "po-k5", "sp-a0"),
      say="בדרך חזרה כל קריאה מסיימת את מה שהתחילה: פִּי של אחת סוגרת, אחריה פִּי של שתיים, ואחריה פִּי של שלוש."),
    P("והפלט נראה כמו סוגריים מקוננים: כל קריאה עוטפת את כל מה שהקריאה הפנימית הדפיסה.",
      do=hide("sp-a0", "pc-m5") + show("c-1"), hold=0.4),
    P("כל קריאה מדפיסה פעמיים: פעם בדרך למטה, ופעם בדרך חזרה. ובאמצע, מה שהבסיס מדפיס, אם הוא מדפיס.",
      do=show("c-2"), hold=0.5),
], stage='<div class="cc-stack">'
         f'<div id="p-code" class="h">{w_c.code("pc", P_SRC, size=29)}</div>'
         '<div style="display:flex;gap:40px;align-items:center">' + wr.stack("sp", P_FR, size=26, indent=26)
         + outseq("po", P_OUT, width=230) + '</div></div>',
   panel=st.card("c-1", "ex", "<span style=\"color:#86efac\">ירוק</span>: בדרך למטה. "
                 "<span style=\"color:#fbbf24\">צהוב</span>: בדרך חזרה")
         + st.card("c-2", "rule", "🔑 שתי הדפסות: כניסה בסדר יורד, ויציאה בסדר הפוך"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: מה מדפיסה {m('e(5)')}?", do=show("x-code"), say="שאלה בסגנון מבחן: מה מדפיסה אִי של חמש?"),
    P(f"שימו לב לשני דברים: הצעד מוריד שתיים, והבסיס הוא {m('n <= 0')}, בלי הדפסה.", do=show("xc-m1", "xc-m4"),
      say="שימו לב לשני דברים: הצעד מוריד שתיים, והבסיס הוא אֶן קטן או שווה לאפס, בלי הדפסה."),
    P("בדרך למטה: חמש, שלוש, אחת. מאחת יורדים למינוס אחת, וזה כבר הבסיס.",
      do=hide("xc-m1", "xc-m4") + show("se-f0", "se-f1", "se-f2", "se-f3", "eo-k0", "eo-k1", "eo-k2", "se-a3"),
      say="בדרך למטה: חמש, שלוש, אחת. מאחת יורדים למינוס אחת, וזה כבר הבסיס."),
    P("מינוס אחת לא מודפס בכלל: הבסיס חוזר לפני ההדפסה.", do=show("xc-m1", "xc-m2")),
    P(f"בדרך חזרה: {m('e(1)')} מדפיסה שוב אחת, ואז {m('e(3)')} מדפיסה שלוש, ו-{m('e(5)')} חמש.",
      do=hide("se-a3", "xc-m1", "xc-m2") + show("eo-k3", "eo-k4", "eo-k5", "se-a0"),
      say="בדרך חזרה: אִי של אחת מדפיסה שוב אחת, ואז אִי של שלוש מדפיסה שלוש, ואִי של חמש חמש."),
    P("הפלט: חמש, שלוש, אחת, אחת, שלוש, חמש.", do=hide("se-a0") + show("q-ok-a"), hold=0.3),
    P("המלכודת הראשונה: לכתוב את האחת פעם אחת. אבל הקריאה של אחת היא לא הבסיס, ולכן גם היא מדפיסה פעמיים.",
      do=show("q-x-b", "q-n-b"), hold=0.3),
    P("והמלכודת השנייה: להדפיס את מינוס אחת. הבסיס לא מדפיס, ולכן הוא לא מופיע בפלט.", do=show("q-x-d"), hold=0.6),
], stage='<div class="cc-stack">'
         f'<div id="x-code" class="h">{w_c.code("xc", E_SRC, size=28)}</div>'
         '<div style="display:flex;gap:40px;align-items:center">' + wr.stack("se", E_FR, size=26, indent=26)
         + outseq("eo", E_OUT, width=250) + '</div></div>',
   panel=w_c.stem(None, f"מה מדפיסה הקריאה {m('e(5)')}?")
         + st.options("q", OPTS, notes={"b": "המלכודת"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הדפסה לפני הקריאה מתבצעת בדרך למטה, בסדר הכניסה.", do=show("r-1")),
    P("הדפסה אחרי הקריאה מחכה עד שהקריאה הפנימית חוזרת, ולכן יוצאת בסדר הפוך.", do=show("r-2")),
    P("אם יש את שתיהן, כל קריאה שאינה בסיס מדפיסה פעמיים, והפלט סימטרי.", do=show("r-3")),
    P("ומה שהבסיס מדפיס, מופיע פעם אחת באמצע. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack" style="flex-direction:row;justify-content:center;gap:30px">'
         + w_c.code("rd", DOWN_SRC, size=26, title="לפני: 3 2 1") + w_c.code("ru", UP_SRC, size=26, title="אחרי: 1 2 3")
         + '</div>',
   panel=st.card("r-1", "rule", "🔑 <b>לפני</b> הקריאה: סדר הכניסה")
         + st.card("r-2", "rule", "🔑 <b>אחרי</b> הקריאה: סדר הפוך")
         + st.card("r-3", "ex", "גם וגם: כל קריאה מדפיסה פעמיים")
         + st.card("r-4", "trap", "⚠️ בסיס שלא מדפיס לא מוסיף כלום לפלט"))

SCENES = [title, before, after, both, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R03", "recursion", "לפני או אחרי הקריאה: סדר ההדפסה", SCENES, bank={})
