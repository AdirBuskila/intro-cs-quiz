# -*- coding: utf-8 -*-
"""R08 · מלכודות: בסיס שלא מושג ועוד — video script (build: tools/video/vid.py R08).

Source: courses/recursion/C08.js (goal: recognise infinite recursion, a base the step jumps over, and variables that
keep their value between calls). Exam part: an original question "בסגנון מבחן" (VIDEO_PLAN: no free bank anchor for
R08): f(n) halves an even n and subtracts 3 from an odd n, base n == 0; which of f(3), f(6), f(9), f(4) never ends?
Only f(4) (4, 2, 1, -2, -1, -4, -2, ... a cycle that never meets 0). bank={}.
Avoided on purpose: every quiz function of the course (C08: n + f(n-2) with f(5), 1 + f(n-3) with f(10), the base of
1 + f(n-2) (fill-in, its answer n <= 0 is not shown for that function), the static counter f(3) then f(2), the sumTo
missing "n +"). The lesson's 1 + f(n-2) is not shown. The static example never calls the function twice from main
(that would answer C08-Q4).
Worked examples (own): h(n) = n * h(n-2), base n == 1: h(5) = 15, h(6) skips 1 (6, 4, 2, 0, -2, ...) and crashes;
with base n <= 1, h(6) = 48. p(3) prints "1 1 1 1" with a local counter and "1 2 3 4" with a static one.
Every value is computed by a Python mirror (C division / remainder semantics) and, where a C compiler exists, by clang.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr


def cdiv(a, b):
    return int(a / b)


def cmod(a, b):
    return a - b * cdiv(a, b)


def walk(step, stop, n, limit=60):
    """the values of n call after call; None at the end if the calls never reach the base (cycle / runaway)"""
    seen, out = set(), []
    while True:
        out.append(n)
        if stop(n):
            return out
        if n in seen or len(out) > limit:
            return out + [None]
        seen.add(n)
        n = step(n)


def stop_report(ns):
    return ns[-1] is not None


# ---------------------------------------------------------------- example 1: a step that jumps over the base
H_SRC = """int h(int n) {
    if (n == 1)
        return 1;
    return n * h(n - 2);
}"""
H2_SRC = H_SRC.replace("n == 1", "n <= 1")
assert H2_SRC != H_SRC
R5, C5 = wr.trace(lambda rec, n: 1 if n == 1 else n * rec(n - 2), 5)
assert R5 == 15 and [c[0][0] for c in C5] == [5, 3, 1]
W6 = walk(lambda n: n - 2, lambda n: n == 1, 6)
assert W6[-1] is None and W6[:5] == [6, 4, 2, 0, -2]          # never equals 1
R6, C6 = wr.trace(lambda rec, n: 1 if n <= 1 else n * rec(n - 2), 6)
assert R6 == 48 and [c[0][0] for c in C6] == [6, 4, 2, 0]
assert wr.trace(lambda rec, n: 1 if n <= 1 else n * rec(n - 2), 5)[0] == 15
w_c.check(H_SRC, 'printf("%d", h(5));', "15")
w_c.check(H2_SRC, 'printf("%d %d", h(5), h(6));', "15 48")
if w_c.CC:
    assert w_c.run(w_c.main_of(H_SRC, 'printf("%d", h(6));')) == "CRASH"
H5_FR = [("h(5)", "5 * h(3)", "15"), ("h(3)", "3 * h(1)", "3"), ("h(1)", None, "1")]
H6_FR = [("h(6)", "6 * h(4)", ""), ("h(4)", "4 * h(2)", ""), ("h(2)", "2 * h(0)", ""), ("h(0)", "0 * h(-2)", ""),
         ("h(-2)", "...", "")]
assert [int(v) for *_, v in H5_FR] == [c[1] for c in C5]

# ---------------------------------------------------------------- example 2: local vs static
L_SRC = """void p(int n) {
    int c = 0;
    c++;
    printf("%d ", c);
    if (n > 0)
        p(n - 1);
}"""
S_SRC = L_SRC.replace("    int c = 0;", "    static int c = 0;")
assert "static" in S_SRC


def p_py(n, static):
    out, box = [], {"c": 0}

    def p(n):
        c = box["c"] if static else 0
        c += 1
        if static:
            box["c"] = c
        out.append(c)
        if n > 0:
            p(n - 1)
    p(n)
    return " ".join(map(str, out)) + " "


assert p_py(3, False) == "1 1 1 1 " and p_py(3, True) == "1 2 3 4 "
w_c.check(L_SRC, "p(3);", "1 1 1 1 ")
w_c.check(S_SRC, "p(3);", "1 2 3 4 ")


def outbox(pfx, text, size=34):
    toks = text.split()
    spans = "".join(f'<span id="{pfx}-k{i}" class="h">{esc(t)} </span>' for i, t in enumerate(toks))
    return (f'<div id="{pfx}" class="cc-out" dir="ltr" style="font-size:{size}px;min-width:230px">'
            f'<span style="color:var(--muted)">&gt;&nbsp;</span>{spans}</div>')


# ---------------------------------------------------------------- exam-style: which call never ends
F_SRC = """int f(int n) {
    if (n == 0)
        return 0;
    if (n % 2 == 0)
        return 1 + f(n / 2);
    return 1 + f(n - 3);
}"""


def f_step(n):
    return cdiv(n, 2) if cmod(n, 2) == 0 else n - 3


WALKS = {n: walk(f_step, lambda v: v == 0, n) for n in (3, 6, 9, 4)}
assert WALKS[3] == [3, 0] and WALKS[6] == [6, 3, 0] and WALKS[9] == [9, 6, 3, 0]
assert WALKS[4] == [4, 2, 1, -2, -1, -4, -2, None]            # -2 again: a cycle, 0 is never reached
assert cmod(-1, 2) == -1 and cdiv(-4, 2) == -2 and cdiv(-2, 2) == -1
NEVER = [n for n, w in WALKS.items() if w[-1] is None]
assert NEVER == [4]
w_c.check(F_SRC, 'printf("%d %d %d", f(3), f(6), f(9));', "1 2 3")
if w_c.CC:
    assert w_c.run(w_c.main_of(F_SRC, 'printf("%d", f(4));')) == "CRASH"
F2_SRC = F_SRC.replace("n == 0", "n <= 0")
F2W = walk(f_step, lambda v: v <= 0, 4)
assert F2W == [4, 2, 1, -2]
w_c.check(F2_SRC, 'printf("%d %d", f(4), f(9));', "3 3")
OPTS = [("a", m("f(3)")), ("b", m("f(6)")), ("c", m("f(9)")), ("d", m("f(4)"))]
CORRECT = "d"
assert dict(OPTS)[CORRECT] == m(f"f({NEVER[0]})")


def chain(pfx, vals, size=30):
    """n values as a chain of pills, ids {pfx}-k<i> (hidden), {pfx}-x<i> red frame (hidden)"""
    out = []
    for i, v in enumerate(vals):
        arrow = '<span style="color:var(--muted)">&#8594;</span>' if i else ""
        out.append(f'<span id="{pfx}-k{i}" class="h" style="display:inline-flex;align-items:center;gap:10px">{arrow}'
                   f'<span style="position:relative;background:var(--card);border:2px solid var(--line);border-radius:10px;'
                   f'padding:2px 14px">{esc(str(v))}<i id="{pfx}-x{i}" class="h" style="position:absolute;top:-5px;bottom:-5px;'
                   f'left:-5px;right:-5px;border:4px solid var(--bad);border-radius:12px"></i></span></span>')
    return (f'<div id="{pfx}" dir="ltr" style="display:flex;gap:10px;align-items:center;font-family:Consolas,monospace;'
            f'font-size:{size}px;color:#e2e6ff">{"".join(out)}</div>')


def row(label, html_):
    return (f'<div style="display:flex;gap:18px;align-items:center" dir="ltr"><span style="font-family:Consolas,monospace;'
            f'font-size:30px;color:#a5f3fc;width:90px">{esc(label)}</span>{html_}</div>')


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את המלכודות הנפוצות ברקורסיה."),
    P("בסיס שהצעד מדלג מעליו, ומשתנים שזוכרים את הערך שלהם בין קריאות."),
    P("ובסוף נפתור שאלה בסגנון מבחן: איזו קריאה לא נגמרת?", hold=0.4),
], stage='<div class="kicker">R08 · רקורסיה</div><h1>מלכודות: בסיס שלא מושג ועוד</h1>'
         '<p>לזהות רקורסיה אינסופית, בסיס שהצעד מדלג מעליו, ומשתנים שנשמרים בין קריאות.</p>', layout="title")

skip = Scene("skip", "צעד שמדלג מעל הבסיס", [
    P(f"הפונקציה {m('h')} כופלת את {m('n')} בכל מספר שני מתחתיו. הבסיס: {m('n == 1')}.", do=show("h-code"),
      say="הפונקציה אֵייץ' כופלת את אֶן בכל מספר שני מתחתיו. הבסיס: אֶן שווה אחת."),
    P(f"{m('h(5)')}: חמש, שלוש, אחת. מגיעים לבסיס, ומקבלים חמש כפול שלוש: חמש עשרה.",
      do=show("s5-f0", "s5-f1", "s5-f2", "s5-v2", "s5-v1", "s5-v0"),
      say="אֵייץ' של חמש: חמש, שלוש, אחת. מגיעים לבסיס, ומקבלים חמש כפול שלוש: חמש עשרה."),
    P(f"ומה עם {m('h(6)')}? שש, ארבע, שתיים, אפס, מינוס שתיים...", do=show("s6-f0", "s6-f1", "s6-f2", "s6-f3", "s6-f4"),
      say="ומה עם אֵייץ' של שש? שש, ארבע, שתיים, אפס, מינוס שתיים..."),
    P("מספר זוגי שיורד בשתיים תמיד נשאר זוגי. הוא קופץ מעל האחת, ולעולם לא פוגע בה.", do=show("hc-x1", "k-c1")),
    P("הקריאות לא נעצרות, המחסנית מתמלאת, והתוכנית קורסת.", hold=0.3),
    P(f"התיקון: בסיס **רחב** יותר, {m('n <= 1')}. הוא תופס גם את האחת וגם את האפס.",
      do=hide("hc-x1", "h-code") + show("g-code", "gc-m1", "k-c2"),
      say="התיקון: בסיס רחב יותר, אֶן קטן או שווה לאחת. הוא תופס גם את האחת וגם את האפס."),
    P(f"עכשיו {m('h(6)')} נעצרת באפס, ומחזירה שש כפול ארבע כפול שתיים: ארבעים ושמונה.", do=show("k-c3"), hold=0.4,
      say="עכשיו אֵייץ' של שש נעצרת באפס, ומחזירה שש כפול ארבע כפול שתיים: ארבעים ושמונה."),
    P("השאלה לשאול תמיד: האם **כל** קלט חוקי מגיע לבסיס? נסו קלט זוגי, אי-זוגי, וקטן.", do=show("k-c4"), hold=0.4),
], stage='<div class="cc-stack" style="gap:20px">'
         '<div style="display:grid">'
         f'<div id="h-code" class="h" style="grid-area:1/1">{w_c.code("hc", H_SRC, size=28)}</div>'
         f'<div id="g-code" class="h" style="grid-area:1/1">{w_c.code("gc", H2_SRC, size=28)}</div></div>'
         '<div style="display:flex;gap:40px;align-items:flex-start">'
         + wr.stack("s5", H5_FR, size=24, indent=24) + wr.stack("s6", H6_FR, size=24, indent=24) + '</div></div>',
   panel=st.card("k-c1", "trap", f"⚠️ {m('6, 4, 2, 0, -2, ...')}: לא פוגעים ב-{m('1')}")
         + st.card("k-c2", "rule", f"🔑 בסיס רחב: {m('n <= 1')}")
         + st.card("k-c3", "ex", m("h(6) = 6 * 4 * 2 = 48"))
         + st.card("k-c4", "rule", "🔑 בודקים קלט זוגי, אי-זוגי וקטן"))

static = Scene("static", "משתנה שזוכר", [
    P(f"מלכודת שנייה: משתנה {m('static')}. נתחיל בפונקציה {m('p')}, עם משתנה מקומי רגיל {m('c')}.", do=show("l-code"),
      say="מלכודת שנייה: משתנה סְטָטִיק. נתחיל בפונקציה פִּי, עם משתנה מקומי רגיל, סִי."),
    P(f"בכל קריאה נוצר {m('c')} חדש, שמתחיל באפס. אז כל קריאה מדפיסה אחת.", do=show("lc-m1", "lo-k0", "lo-k1", "lo-k2", "lo-k3"),
      say="בכל קריאה נוצר סִי חדש, שמתחיל באפס. אז כל קריאה מדפיסה אחת."),
    P(f"{m('p(3)')} מדפיסה: אחת, אחת, אחת, אחת. ארבע קריאות, ארבעה עותקים נפרדים.", hold=0.3,
      say="פִּי של שלוש מדפיסה: אחת, אחת, אחת, אחת. ארבע קריאות, ארבעה עותקים נפרדים."),
    P(f"עכשיו מוסיפים מילה אחת: {m('static')}.", do=hide("lc-m1") + show("s-code", "sc-m1"),
      say="עכשיו מוסיפים מילה אחת: סְטָטִיק."),
    P(f"משתנה {m('static')} נוצר **פעם אחת** בלבד, והאיפוס לאפס קורה רק בפעם הראשונה. כל הקריאות חולקות אותו.",
      do=show("st-c1"), say="משתנה סְטָטִיק נוצר פעם אחת בלבד, והאיפוס לאפס קורה רק בפעם הראשונה. כל הקריאות חולקות אותו."),
    P("אז כל קריאה ממשיכה מהערך של הקודמת: אחת, שתיים, שלוש, ארבע.", do=hide("sc-m1") + show("so-k0", "so-k1", "so-k2", "so-k3")),
    P(f"והוא נשמר גם אחרי שהפונקציה מסתיימת. אם קוראים לה שוב מ-{m('main')}, הוא לא מתאפס.", do=show("st-c2"), hold=0.5,
      say="והוא נשמר גם אחרי שהפונקציה מסתיימת. אם קוראים לה שוב מהמֵיין, הוא לא מתאפס."),
], stage='<div class="cc-stack" style="flex-direction:row;justify-content:center;gap:28px;align-items:flex-start">'
         f'<div style="display:flex;flex-direction:column;gap:18px;align-items:center"><div id="l-code" class="h">'
         f'{w_c.code("lc", L_SRC, size=24, title="מקומי")}</div>{outbox("lo", "1 1 1 1", size=30)}</div>'
         f'<div style="display:flex;flex-direction:column;gap:18px;align-items:center"><div id="s-code" class="h">'
         f'{w_c.code("sc", S_SRC, size=24, title="static")}</div>{outbox("so", "1 2 3 4", size=30)}</div></div>',
   panel=st.card("st-c1", "rule", f"🔑 {m('static')}: משתנה אחד לכל הקריאות")
         + st.card("st-c2", "trap", f"⚠️ {m('static')} או גלובלי לא מתאפס בין קריאות נפרדות"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: איזו מהקריאות לא מסתיימת?", do=show("x-code")),
    P(f"{m('n')} זוגי נחצה, ו-{m('n')} אי-זוגי יורד בשלוש. הבסיס: {m('n == 0')} בדיוק.", do=show("xc-m1", "xc-m3", "xc-m5"),
      say="אֶן זוגי נחצה, ואֶן אי-זוגי יורד בשלוש. הבסיס: אֶן שווה אפס בדיוק."),
    P("נעקוב אחרי הערכים. שלוש: אי-זוגי, יורד לאפס. נגמר.", do=hide("xc-m1", "xc-m3", "xc-m5") + show("w3-k0", "w3-k1", "w3r")),
    P("שש: נחצה לשלוש, ומשם לאפס. תשע: יורד לשש, לשלוש ולאפס. גם הן נגמרות.",
      do=show("w6r", "w6-k0", "w6-k1", "w6-k2", "w9r", "w9-k0", "w9-k1", "w9-k2", "w9-k3")),
    P("וארבע: נחצה לשתיים, ושוב לאחת. אחת אי-זוגית: יורדים למינוס שתיים. דילגנו מעל האפס!",
      do=show("w4r", "w4-k0", "w4-k1", "w4-k2", "w4-k3", "w4-x3")),
    P("מינוס שתיים נחצה למינוס אחת. מינוס אחת אי-זוגי: מינוס ארבע. ומינוס ארבע נחצה... שוב למינוס שתיים.",
      do=show("w4-k4", "w4-k5", "w4-k6", "w4-x6")),
    P("זה מעגל שלא עובר באפס. הקריאות לא נגמרות, והתוכנית קורסת.", do=show("q-ok-d", "x-c1"), hold=0.3),
    P(f"התיקון: בסיס {m('n <= 0')}. אז ארבע עוצרת במינוס שתיים, ומחזירה שלוש.", do=show("x-c2"), hold=0.3,
      say="התיקון: בסיס אֶן קטן או שווה לאפס. אז ארבע עוצרת במינוס שתיים, ומחזירה שלוש."),
    P("המלכודת: לבדוק רק את המספרים האי-זוגיים, ולהניח שזוגי תמיד מגיע לאפס בחציות. אבל בדרך הוא נהיה אי-זוגי.",
      do=show("q-n-b"), hold=0.6),
], stage='<div class="cc-stack" style="gap:20px">'
         f'<div id="x-code" class="h">{w_c.code("xc", F_SRC, size=25)}</div>'
         '<div style="display:flex;flex-direction:column;gap:14px;align-items:flex-start">'
         f'<div id="w3r" class="h">{row("f(3)", chain("w3", WALKS[3]))}</div>'
         f'<div id="w6r" class="h">{row("f(6)", chain("w6", WALKS[6]))}</div>'
         f'<div id="w9r" class="h">{row("f(9)", chain("w9", WALKS[9]))}</div>'
         f'<div id="w4r" class="h">{row("f(4)", chain("w4", WALKS[4][:-1]))}</div>'
         '</div></div>',
   panel=w_c.stem(None, "איזו מהקריאות הבאות לא מסתיימת?")
         + st.options("q", OPTS, notes={"b": "זוגי, אבל נגמר"})
         + st.card("x-c1", "trap", f"⚠️ {m('1 → -2')}: קפיצה מעל {m('0')}, ואז מעגל")
         + st.card("x-c2", "rule", f"🔑 תיקון: {m('n <= 0')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: צעד שקופץ ביותר מאחת יכול לדלג מעל בסיס של ערך אחד.", do=show("r-1")),
    P("לכן מעדיפים בסיס רחב, עם קטן או שווה, ובודקים קלט זוגי, אי-זוגי וקטן.", do=show("r-2")),
    P(f"משתנה {m('static')} או גלובלי נשמר בין הקריאות, ולא מתאפס. משתנה מקומי נוצר מחדש בכל קריאה.", do=show("r-3"),
      say="משתנה סְטָטִיק או גלובלי נשמר בין הקריאות, ולא מתאפס. משתנה מקומי נוצר מחדש בכל קריאה."),
    P("וכשקריאה לא נגמרת, התוכנית קורסת. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", H2_SRC, size=34) + '</div>',
   panel=st.card("r-1", "trap", "⚠️ צעד של 2 או 3 מדלג מעל בסיס של ערך אחד")
         + st.card("r-2", "rule", f"🔑 בסיס רחב: {m('<=')} ולא {m('==')}")
         + st.card("r-3", "rule", f"🔑 {m('static')} נשמר, מקומי מתחדש")
         + st.card("r-4", "ex", "בודקים: האם כל קלט מגיע לבסיס?"))

SCENES = [title, skip, static, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R08", "recursion", "מלכודות: בסיס שלא מושג ועוד", SCENES, bank={})
