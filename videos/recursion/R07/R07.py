# -*- coding: utf-8 -*-
"""R07 · שתי קריאות: עץ קריאות — video script (build: tools/video/vid.py R07).

Source: courses/recursion/C07.js (goal: follow a function that calls itself twice, count the calls and understand why
the time is exponential). Exam part: an original question "בסגנון מבחן" (VIDEO_PLAN: no free bank anchor for R07):
q(n) calls q(n - 2), prints n, then calls q(n - 1), base n <= 0; q(3) prints "1 3 2 1" in 9 calls. bank={}.
Avoided on purpose: every quiz function of the course (C07: w(5) with bases 1 and 2, the calls of fib(5), the print
between two calls on n - 1, the calls of f(4) with two calls on n - 1 and its O(2^n) question, the fib fill-in).
The call counts of t are shown only for n = 4 (the tree) and n = 10, 20, 30, never for n = 5 (t has the call tree of
fib, so the count for 5 would answer C07-Q2). No closed formula for a call count is shown.
Worked examples (own): t(n) = t(n-1) + t(n-2) with t(0) = t(1) = 1: t(4) = 5 in a call tree of 9 calls, executed
depth first; h(n) = h(n/2) + h(n/2) (base n <= 1): h(8) makes 15 calls and h(1024) 2047, linear, not exponential.
Every value is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m, esc


# ---------------------------------------------------------------- call-tree mirror + SVG
def call_tree(f, *args):
    """run f(rec, *args) and record the calls: nodes [{k, args, parent, depth, val, kids}] in call order (pre-order)"""
    nodes = []

    def rec(*a, parent=None, depth=0):
        k = len(nodes)
        nodes.append({"k": k, "args": a, "parent": parent, "depth": depth, "val": None, "kids": []})
        if parent is not None:
            nodes[parent]["kids"].append(k)
        r = f(lambda *b: rec(*b, parent=k, depth=depth + 1), *a)
        nodes[k]["val"] = r
        return r
    return rec(*args), nodes


def tree_svg(pfx, nodes, label, w=1000, dy=120, size=28, leaf_gap=None, show_val=True):
    """ids: {pfx}-n<k> node (hidden), {pfx}-e<k> edge to the parent (hidden), {pfx}-v<k> returned value (hidden),
    {pfx}-o<k> call-order badge (hidden), {pfx}-a<k> highlight (hidden). Node k = k-th call."""
    xs = {}
    leaves = [n["k"] for n in nodes if not n["kids"]]
    gap = leaf_gap or (w - 80) / max(1, len(leaves) - 1)

    def place(k, nxt=[0]):
        n = nodes[k]
        if not n["kids"]:
            xs[k] = 40 + nxt[0] * gap
            nxt[0] += 1
        else:
            for c in n["kids"]:
                place(c, nxt)
            xs[k] = (xs[n["kids"][0]] + xs[n["kids"][-1]]) / 2
    place(0, [0])
    depth = max(n["depth"] for n in nodes)
    h = 70 + depth * dy + 90
    ys = {n["k"]: 50 + n["depth"] * dy for n in nodes}
    out = [f'<svg id="{pfx}" viewBox="-30 0 {w + 60} {h}" width="{w}" height="{h * w / (w + 60):.0f}" direction="ltr">']
    for n in nodes:
        if n["parent"] is not None:
            p = n["parent"]
            out.append(f'<line id="{pfx}-e{n["k"]}" class="h" x1="{xs[p]:.0f}" y1="{ys[p] + 26}" x2="{xs[n["k"]]:.0f}" '
                       f'y2="{ys[n["k"]] - 26}" stroke="#c9cdf0" stroke-width="3"/>')
    for n in nodes:
        k, x, y = n["k"], xs[n["k"]], ys[n["k"]]
        t = label(n)
        bw = len(t) * size * 0.56 + 26
        out.append(f'<g id="{pfx}-n{k}" class="h">'
                   f'<rect x="{x - bw / 2:.0f}" y="{y - 26}" width="{bw:.0f}" height="52" rx="12" fill="#151a33" '
                   f'stroke="#3a4170" stroke-width="2"/>'
                   f'<rect id="{pfx}-a{k}" class="h" x="{x - bw / 2 - 5:.0f}" y="{y - 31}" width="{bw + 10:.0f}" height="62" '
                   f'rx="15" fill="rgba(45,212,191,.18)" stroke="#2dd4bf" stroke-width="5"/>'
                   f'<text x="{x:.0f}" y="{y + size * 0.36:.0f}" text-anchor="middle" font-family="Consolas,monospace" '
                   f'font-size="{size}" fill="#a5f3fc" font-weight="700">{esc(t)}</text></g>'
                   f'<g id="{pfx}-o{k}" class="h"><circle cx="{x - bw / 2 - 4:.0f}" cy="{y - 28}" r="15" fill="#fbbf24"/>'
                   f'<text x="{x - bw / 2 - 4:.0f}" y="{y - 21}" text-anchor="middle" font-family="Segoe UI" font-size="19" '
                   f'font-weight="700" fill="#0a0c18">{k + 1}</text></g>')
        if show_val:
            out.append(f'<text id="{pfx}-v{k}" class="h" x="{x:.0f}" y="{y + 26 + size + 2:.0f}" text-anchor="middle" '
                       f'font-family="Consolas,monospace" font-size="{size * 0.9:.0f}" fill="#4ade80" font-weight="700">'
                       f'{esc(str(n["val"]))}</text>')
    out.append("</svg>")
    return "".join(out)


def ids(pfx, ks, parts="neo"):
    return [f"{pfx}-{p}{k}" for k in ks for p in parts if not (p == "e" and k == 0)]


# ---------------------------------------------------------------- example 1: t(n) = t(n-1) + t(n-2)
T_SRC = """int t(int n) {
    if (n <= 1)
        return 1;
    return t(n - 1) + t(n - 2);
}"""


def t_py(rec, n):
    return 1 if n <= 1 else rec(n - 1) + rec(n - 2)


RT, TN = call_tree(t_py, 4)
assert RT == 5 and len(TN) == 9
assert [n["args"][0] for n in TN] == [4, 3, 2, 1, 0, 1, 2, 1, 0]          # depth first: t(3)'s subtree before t(2)
assert [n["val"] for n in TN] == [5, 3, 2, 1, 1, 1, 2, 1, 1]
assert [n["args"][0] for n in TN].count(2) == 2                         # t(2) is computed twice
w_c.check(T_SRC, 'printf("%d", t(4));', "5")
T_TREE = tree_svg("tr", TN, lambda n: f"t({n['args'][0]})", w=900, dy=125, size=28)
T_TREE2 = tree_svg("tq", TN, lambda n: f"t({n['args'][0]})", w=900, dy=125, size=28)
CALLS = {}
for n in (10, 20, 30):
    CALLS[n] = len(call_tree(t_py, n)[1]) if n <= 20 else None
_memo = {0: 1, 1: 1}
for n in range(2, 31):
    _memo[n] = 1 + _memo[n - 1] + _memo[n - 2]
assert CALLS[10] == _memo[10] == 177 and CALLS[20] == _memo[20] == 21891 and _memo[30] == 2692537
w_c.check("int calls = 0;\n" + T_SRC.replace("{\n    if", "{\n    calls++;\n    if", 1),
          't(10); printf("%d ", calls); calls = 0; t(20); printf("%d ", calls); calls = 0; t(30); printf("%d", calls);',
          "177 21891 2692537")
assert all(_memo[n + 1] / _memo[n] > 1.5 for n in range(5, 30))        # about x1.6 per step: exponential

# ---------------------------------------------------------------- example 2: halves, h(8)
H_SRC = """int h(int n) {
    if (n <= 1)
        return 1;
    return h(n / 2) + h(n / 2);
}"""


def h_py(rec, n):
    return 1 if n <= 1 else rec(n // 2) + rec(n // 2)


RH, HN = call_tree(h_py, 8)
assert RH == 8 and len(HN) == 15 and max(n["depth"] for n in HN) == 3
assert len(call_tree(h_py, 1024)[1]) == 2047 and len(call_tree(h_py, 64)[1]) == 127
w_c.check("int calls = 0;\n" + H_SRC.replace("{\n    if", "{\n    calls++;\n    if", 1),
          'h(8); printf("%d ", calls); calls = 0; h(1024); printf("%d", calls);', "15 2047")
H_TREE = tree_svg("hr", HN, lambda n: f"h({n['args'][0]})", w=1000, dy=110, size=24, show_val=False)
LEVELS = [[n["k"] for n in HN if n["depth"] == d] for d in range(4)]
assert [len(L) for L in LEVELS] == [1, 2, 4, 8]

# ---------------------------------------------------------------- exam-style: q(3)
Q_SRC = """void q(int n) {
    if (n <= 0)
        return;
    q(n - 2);
    printf("%d ", n);
    q(n - 1);
}"""
OUT = []


def q_py(rec, n):
    if n <= 0:
        return None
    rec(n - 2)
    OUT.append(n)
    rec(n - 1)
    return None


_, QN = call_tree(q_py, 3)
assert OUT == [1, 3, 2, 1] and len(QN) == 9
assert [n["args"][0] for n in QN] == [3, 1, -1, 0, 2, 0, 1, -1, 0]
w_c.check("int calls = 0;\n" + Q_SRC.replace("{\n    if", "{\n    calls++;\n    if", 1),
          'q(3); printf("| %d", calls);', "1 3 2 1 | 9")
Q_TREE = tree_svg("qr", QN, lambda n: f"q({n['args'][0]})", w=1000, dy=118, size=25, show_val=False)


PRINTERS = [n["k"] for n in QN if n["args"][0] > 0]
assert [QN[k]["args"][0] for k in PRINTERS] == [3, 1, 2, 1]


def qout(pfx, vals, size=34):
    spans = "".join(f'<span id="{pfx}-k{i}" class="h" style="color:#86efac">{v} </span>' for i, v in enumerate(vals))
    return (f'<div id="{pfx}" class="cc-out" dir="ltr" style="font-size:{size}px;min-width:240px">'
            f'<span style="color:var(--muted)">&gt;&nbsp;</span>{spans}</div>')


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר פונקציה שקוראת לעצמה פעמיים."),
    P("נראה שהקריאות יוצרות עץ, נלמד באיזה סדר הוא מתבצע, ונספור קריאות."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R07 · רקורסיה</div><h1>שתי קריאות: עץ קריאות</h1>'
         '<p>לעקוב אחרי פונקציה שקוראת לעצמה פעמיים, לספור קריאות ולהבין למה הזמן מעריכי.</p>', layout="title")

tree = Scene("tree", "עץ הקריאות", [
    P(f"הפונקציה {m('t')} קוראת לעצמה פעמיים: עם {m('n - 1')} ועם {m('n - 2')}. הקריאות כבר לא שרשרת, אלא עץ.",
      do=show("t-code", "tc-m3"), say="הפונקציה טִי קוראת לעצמה פעמיים: עם אֶן פחות אחת ועם אֶן פחות שתיים. הקריאות כבר לא שרשרת, אלא עץ."),
    P(f"{m('t(4)')} מתחילה בקריאה הראשונה: {m('t(3)')}. והיא לא מחכה בצד: היא רצה **עד הסוף** קודם.",
      do=hide("tc-m3") + show(*ids("tr", [0, 1]), "tr-a1"),
      say="טִי של ארבע מתחילה בקריאה הראשונה: טִי של שלוש. והיא לא מחכה בצד: היא רצה עד הסוף קודם."),
    P(f"{m('t(3)')} קוראת ל-{m('t(2)')}, ו-{m('t(2)')} קוראת ל-{m('t(1)')}. זה בסיס: אחת.",
      do=hide("tr-a1") + show(*ids("tr", [2, 3]), "tr-v3", "tr-a3"),
      say="טִי של שלוש קוראת לטִי של שתיים, וטִי של שתיים קוראת לטִי של אחת. זה בסיס: אחת."),
    P(f"רק עכשיו {m('t(2)')} עוברת לקריאה השנייה שלה, {m('t(0)')}: גם בסיס. אז {m('t(2)')} מחזירה שתיים.",
      do=hide("tr-a3") + show(*ids("tr", [4]), "tr-v4", "tr-v2", "tr-a2"),
      say="רק עכשיו טִי של שתיים עוברת לקריאה השנייה שלה, טִי של אפס: גם בסיס. אז טִי של שתיים מחזירה שתיים."),
    P(f"חוזרים ל-{m('t(3)')}, לקריאה השנייה שלה: {m('t(1)')}, אחת. ו-{m('t(3)')} מחזירה שלוש.",
      do=hide("tr-a2") + show(*ids("tr", [5]), "tr-v5", "tr-v1", "tr-a1"),
      say="חוזרים לטִי של שלוש, לקריאה השנייה שלה: טִי של אחת, אחת. וטִי של שלוש מחזירה שלוש."),
    P(f"רק אחרי שכל הענף השמאלי הסתיים, {m('t(4)')} עוברת לקריאה השנייה: {m('t(2)')}, ועוד פעם כל העבודה שלה.",
      do=hide("tr-a1") + show(*ids("tr", [6, 7, 8]), "tr-v7", "tr-v8", "tr-v6", "tr-a6"),
      say="רק אחרי שכל הענף השמאלי הסתיים, טִי של ארבע עוברת לקריאה השנייה: טִי של שתיים, ועוד פעם כל העבודה שלה."),
    P(f"שלוש ועוד שתיים: {m('t(4)')} מחזירה חמש.", do=hide("tr-a6") + show("tr-v0", "tr-a0", "c-1"), hold=0.4,
      say="שלוש ועוד שתיים: טִי של ארבע מחזירה חמש."),
    P("המספרים הצהובים הם סדר הקריאות: לעומק קודם, משמאל לימין.", do=hide("tr-a0") + show("c-2"), hold=0.4),
], stage='<div class="cc-stack" style="gap:14px">'
         f'<div id="t-code" class="h">{w_c.code("tc", T_SRC, size=26)}</div>{T_TREE}</div>',
   panel=st.card("c-1", "ex", m("t(4) = t(3) + t(2) = 3 + 2 = 5"))
         + st.card("c-2", "rule", "🔑 הקריאה הראשונה רצה <b>עד הסוף</b>, עם כל העץ שלה, ורק אז השנייה"))

count = Scene("count", "כמה קריאות?", [
    P("עכשיו נספור קריאות. כל צומת בעץ הוא קריאה, כולל קריאות הבסיס: תשע קריאות.",
      do=show(*ids("tq", range(9), "neov"), "cn-c1")),
    P(f"ושימו לב: {m('t(2)')} חושבה פעמיים, מאפס. הפונקציה לא זוכרת מה כבר חישבה.", do=show("tq-a2", "tq-a6", "cn-c2"),
      say="ושימו לב: טִי של שתיים חושבה פעמיים, מאפס. הפונקציה לא זוכרת מה כבר חישבה."),
    P(f"ככל ש-{m('n')} גדל, החזרות מתרבות. עבור עשר: מאה שבעים ושבע קריאות.", do=hide("tq-a2", "tq-a6") + show("cn-t1"),
      say="ככל שאֶן גדל, החזרות מתרבות. עבור עשר: מאה שבעים ושבע קריאות."),
    P("עבור עשרים: יותר מעשרים ואחד אלף. ועבור שלושים: כמעט שלושה מיליון.", do=show("cn-t2", "cn-t3")),
    P(f"בכל פעם ש-{m('n')} גדל באחת, מספר הקריאות גדל פי אחת נקודה שש בערך. זו גדילה **מעריכית**.",
      do=show("cn-c3"), hold=0.4, say="בכל פעם שאֶן גדל באחת, מספר הקריאות גדל פי אחת נקודה שש בערך. זו גדילה מעריכית."),
], stage='<div class="cc-stack" style="gap:14px">' + T_TREE2 + '</div>',
   panel=st.card("cn-c1", "ex", "בעץ של " + m("t(4)") + ": תשע קריאות")
         + '<div id="cn-tab" style="display:flex;flex-direction:column;gap:8px;font-size:30px">'
         + st.card("cn-t1", "plain", f"{m('t(10)')}: {m('177')} קריאות")
         + st.card("cn-t2", "plain", f"{m('t(20)')}: {m('21891')} קריאות")
         + st.card("cn-t3", "plain", f"{m('t(30)')}: {m('2692537')} קריאות") + '</div>'
         + st.card("cn-c2", "trap", f"⚠️ {m('t(2)')} מחושבת פעמיים")
         + st.card("cn-c3", "rule", "🔑 גדל פי קבוע בכל צעד: <b>מעריכי</b>"))

halves = Scene("halves", "שתי קריאות על חצאים", [
    P(f"אבל לא כל פונקציה עם שתי קריאות היא מעריכית. הנה {m('h')}: שתי קריאות, כל אחת על **חצי**.", do=show("h-code"),
      say="אבל לא כל פונקציה עם שתי קריאות היא מעריכית. הנה אֵייץ': שתי קריאות, כל אחת על חצי."),
    P(f"בעץ של {m('h(8)')}: ברמה הראשונה קריאה אחת, אחר כך שתיים, ארבע, ושמונה.",
      do=show(*ids("hr", LEVELS[0] + LEVELS[1], "ne"), *ids("hr", LEVELS[2] + LEVELS[3], "ne")),
      say="בעץ של אֵייץ' של שמונה: ברמה הראשונה קריאה אחת, אחר כך שתיים, ארבע, ושמונה."),
    P("גם כאן כל רמה כפולה מהקודמת. אבל יש רק ארבע רמות, כי חוצים את הקלט. בסך הכול חמש עשרה קריאות.",
      do=show("h-c1")),
    P(f"עבור {m('h(1024)')}: אלפיים ארבעים ושבע קריאות. בערך פעמיים הקלט: גדילה **לינארית**.", do=show("h-c2"),
      say="עבור אֵייץ' של אלף עשרים וארבע: אלפיים ארבעים ושבע קריאות. בערך פעמיים הקלט: גדילה לינארית."),
    P(f"ההבדל: ב-{m('t')} הקלט קטן רק באחת או בשתיים, אז העץ עמוק כמו {m('n')}, והוא מתפצל בכל רמה.",
      do=show("h-c3"), say="ההבדל: בטִי הקלט קטן רק באחת או בשתיים, אז העץ עמוק כמו אֶן, והוא מתפצל בכל רמה."),
    P("ואילו כשחוצים, העץ רדוד, ומספר הקריאות נשאר קטן.", hold=0.5),
], stage='<div class="cc-stack" style="gap:18px">'
         f'<div id="h-code" class="h">{w_c.code("hc", H_SRC, size=26)}</div>{H_TREE}</div>',
   panel=st.card("h-c1", "ex", f"{m('h(8)')}: {m('1 + 2 + 4 + 8 = 15')} קריאות")
         + st.card("h-c2", "ex", f"{m('h(1024)')}: {m('2047')} קריאות")
         + st.card("h-c3", "rule", "🔑 שתי קריאות על קלט <b>קטן באחת</b>: מעריכי. על <b>חצי</b>: לא"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: מה מדפיסה {m('q(3)')}, וכמה פעמים בסך הכול נקראת {m('q')}?", do=show("x-code"),
      say="שאלה בסגנון מבחן: מה מדפיסה קְיוּ של שלוש, וכמה פעמים בסך הכול נקראת קְיוּ?"),
    P("ההדפסה נמצאת **בין** שתי הקריאות. אז כל קריאה מדפיסה רק אחרי שכל התת-עץ השמאלי שלה הסתיים.",
      do=show("xc-m4")),
    P(f"{m('q(3)')} קוראת קודם ל-{m('q(1)')}. {m('q(1)')} קוראת למינוס אחת ולאפס, שני בסיסים.",
      do=hide("xc-m4") + show(*ids("qr", [0, 1, 2, 3], "ne")),
      say="קְיוּ של שלוש קוראת קודם לקְיוּ של אחת. קְיוּ של אחת קוראת למינוס אחת ולאפס, שני בסיסים."),
    P(f"בין שתיהן היא מדפיסה אחת. ואז {m('q(3)')} מדפיסה שלוש.", do=show("xo-k0", "qr-a1", "xo-k1", "qr-a0"),
      say="בין שתיהן היא מדפיסה אחת. ואז קְיוּ של שלוש מדפיסה שלוש."),
    P(f"עכשיו הקריאה השנייה, {m('q(2)')}: קודם {m('q(0)')} שלא מדפיסה, אחר כך היא מדפיסה שתיים.",
      do=hide("qr-a1", "qr-a0") + show(*ids("qr", [4, 5], "ne"), "xo-k2", "qr-a4"),
      say="עכשיו הקריאה השנייה, קְיוּ של שתיים: קודם קְיוּ של אפס שלא מדפיסה, אחר כך היא מדפיסה שתיים."),
    P(f"ובסוף {m('q(1)')} נוספת, שמדפיסה שוב אחת.", do=hide("qr-a4") + show(*ids("qr", [6, 7, 8], "ne"), "xo-k3", "qr-a6"),
      say="ובסוף קְיוּ של אחת נוספת, שמדפיסה שוב אחת."),
    P("הפלט: אחת, שלוש, שתיים, אחת.", do=hide("qr-a6") + show("x-c1"), hold=0.3),
    P("ומספר הקריאות: סופרים את כל הצמתים בעץ, כולל הבסיסים. תשע קריאות.", do=show(*ids("qr", range(9), "o"), "x-c2")),
    P("המלכודת: לספור רק את הקריאות שמדפיסות, ולקבל ארבע. גם קריאה שחוזרת מיד היא קריאה.", do=show("x-c3"), hold=0.6),
], stage='<div class="cc-stack" style="gap:14px">'
         f'<div style="display:flex;gap:30px;align-items:center"><div id="x-code" class="h">{w_c.code("xc", Q_SRC, size=24)}</div>'
         + qout("xo", OUT) + '</div>' + Q_TREE + '</div>',
   panel=w_c.stem(None, f"מה מדפיסה {m('q(3)')}, וכמה פעמים נקראת {m('q')} בסך הכול?")
         + st.card("x-c1", "ex", f"פלט: {m('1 3 2 1')}")
         + st.card("x-c2", "ex", f"{m('9')} קריאות")
         + st.card("x-c3", "trap", "⚠️ גם קריאה של בסיס נספרת"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה שקוראת לעצמה פעמיים יוצרת עץ קריאות.", do=show("r-1")),
    P("הקריאה הראשונה מתבצעת עד הסוף, עם כל התת-עץ שלה, ורק אחר כך השנייה.", do=show("r-2")),
    P("סופרים קריאות לפי הצמתים בעץ, כולל הבסיסים. הדפסה בין הקריאות יוצאת בין שני התת-עצים.", do=show("r-3")),
    P("וכשהקלט קטן רק באחת או בשתיים, מספר הקריאות מעריכי. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", T_SRC, size=34) + '</div>',
   panel=st.card("r-1", "rule", "🔑 שתי קריאות = עץ")
         + st.card("r-2", "rule", "🔑 לעומק קודם: הענף הראשון עד הסוף")
         + st.card("r-3", "ex", "כל צומת = קריאה, כולל בסיסים")
         + st.card("r-4", "trap", "⚠️ קלט שקטן באחת, ושתי קריאות: מעריכי"))

SCENES = [title, tree, count, halves, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R07", "recursion", "שתי קריאות: עץ קריאות", SCENES, bank={})
