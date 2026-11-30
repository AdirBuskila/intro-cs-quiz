# -*- coding: utf-8 -*-
"""R10 · מבחן גמר: שאלות אמיתיות — boss walkthrough (build: tools/video/vid.py R10).

Source: courses/recursion/C10.js (boss level, goal: solve real recursion exam questions without hints). The boss
quiz items (19A-A-Q1, 24A-A-Q3, 22A-A-Q2, 25A-A-Q3, 22A-B-Q2, 20A-A-Q2) are NOT shown or solved here.
Exam anchors (VIDEO_PLAN): 25A-B-Q1 (check_parity: count the elements whose parity differs from their index's
parity; the bank's full-mark student solution, run on the question's two arrays) and 23A-A-Q4 (waterfill: flood a
valley matrix from a cloud with four recursive calls and marking; the bank's official solution). Both open questions
(bank key None). The exam's own valley is an image the bank does not hold, so waterfill runs on an own 5x5 valley
(walls 255 around, as the question demands), not on the 4x4 valley of the bank's step questions.
Every value is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr

# ---------------------------------------------------------------- 25A-B-Q1 check_parity
Q1 = BANK["25A-B-Q1"]
assert "check_parity" in Q1["question"] and "8, 7, 22, -5, 14, 3, 2" in Q1["question"] and "8, 8, 6, 5, 51, 7" in Q1["question"]
CP_SRC = """int check_parity(int* arr, int size)
{
   if(size==0)
      return 0;
   if((arr[size-1]+size)%2==0)
      return 1+check_parity(arr,size-1);
   return check_parity(arr,size-1);
}"""
_bank1 = Q1["solution"].split("```c")[1].split("```")[0].strip().split("\n")
assert [x.strip() for x in CP_SRC.split("\n")] == [x.strip() for x in _bank1]
B1, B2 = [8, 7, 22, -5, 14, 3, 2], [8, 8, 6, 5, 51, 7]


def cmod(a, b):
    return a - b * int(a / b)


def cp_of(a):
    def f(rec, size):
        if size == 0:
            return 0
        if cmod(a[size - 1] + size, 2) == 0:
            return 1 + rec(size - 1)
        return rec(size - 1)
    return wr.trace(f, len(a))


def cp_truth(a):
    return sum(cmod(v, 2) % 2 != i % 2 for i, v in enumerate(a))


R1, C1 = cp_of(B1)
R2, C2 = cp_of(B2)
assert R1 == 0 and R2 == 2 and len(C2) == 7
BAD2 = [i for i, v in enumerate(B2) if cmod(v + i + 1, 2) == 0]
assert BAD2 == [1, 4] and [B2[i] for i in BAD2] == [8, 51]
import random
random.seed(3)
for _ in range(3000):
    a = [random.randint(-30, 30) for _ in range(random.randint(0, 8))]
    assert cp_of(a)[0] == cp_truth(a)
w_c.check(CP_SRC, 'int a[] = {8, 7, 22, -5, 14, 3, 2}; int b[] = {8, 8, 6, 5, 51, 7}; int c[] = {-3};'
          ' printf("%d %d %d", check_parity(a, 7), check_parity(b, 6), check_parity(c, 1));', "0 2 1")
assert cmod(-3 + 1, 2) == 0 and cp_truth([-3]) == 1           # a negative odd number at index 0 is counted


def arr(pfx, vals, size=38):
    ov = "position:absolute;top:-5px;bottom:-5px;left:-5px;right:-5px;border-radius:12px;"
    cells = []
    for i, v in enumerate(vals):
        cells.append(
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px">'
            f'<div style="position:relative;width:{round(size * 2.2)}px;height:{round(size * 1.7)}px;display:flex;'
            f'align-items:center;justify-content:center;background:var(--card);border:2px solid var(--line);'
            f'border-radius:10px;font-family:Consolas,monospace;font-size:{size}px;color:#e2e6ff">'
            f'<span style="position:relative">{v}</span>'
            f'<i id="{pfx}-k{i}" class="h" style="{ov}border:5px solid var(--brand)"></i>'
            f'<i id="{pfx}-x{i}" class="h" style="{ov}border:5px solid var(--bad);background:rgba(251,113,133,.15)"></i></div>'
            f'<span style="font-family:Consolas,monospace;font-size:{round(size * 0.55)}px;color:var(--muted)">{i}</span></div>')
    return f'<div id="{pfx}" dir="ltr" style="display:flex;gap:10px">{"".join(cells)}</div>'


# ---------------------------------------------------------------- 23A-A-Q4 waterfill
Q2 = BANK["23A-A-Q4"]
assert "waterfill" in Q2["question"] and "255" in Q2["question"]
WF_SRC = """int waterfill(int valley[R][C], int cloudR, int cloudC, int cloudH) {
    if (cloudH <= valley[cloudR][cloudC])
        return 0;
    int fill = cloudH - valley[cloudR][cloudC];
    valley[cloudR][cloudC] = 255; //Mark not to return
    return fill +
        waterfill(valley, cloudR - 1, cloudC, cloudH) +
        waterfill(valley, cloudR + 1, cloudC, cloudH) +
        waterfill(valley, cloudR, cloudC - 1, cloudH) +
        waterfill(valley, cloudR, cloudC + 1, cloudH);
}"""
_bank2 = Q2["solution"].split("```c")[1].split("```")[0].strip().split("\n")
assert [x.strip() for x in WF_SRC.split("\n")] == [x.strip() for x in _bank2]
V = [[255, 255, 255, 255, 255],
     [255, 3, 5, 8, 255],
     [255, 4, 9, 2, 255],
     [255, 6, 1, 7, 255],
     [255, 255, 255, 255, 255]]


def wf(valley, r, c, h, order):
    if h <= valley[r][c]:
        return 0
    fill = h - valley[r][c]
    order.append((r, c, fill))
    valley[r][c] = 255
    return (fill + wf(valley, r - 1, c, h, order) + wf(valley, r + 1, c, h, order)
            + wf(valley, r, c - 1, h, order) + wf(valley, r, c + 1, h, order))


O6, O8 = [], []
W6 = wf([row[:] for row in V], 1, 1, 6, O6)
W8 = wf([row[:] for row in V], 1, 1, 8, O8)
assert W6 == 6 and O6 == [(1, 1, 3), (2, 1, 2), (1, 2, 1)]
assert W8 == 28 and sorted((r, c) for r, c, _ in O8) == [(1, 1), (1, 2), (2, 1), (2, 3), (3, 1), (3, 2), (3, 3)]
assert sum(f for *_, f in O8) == 28 and (1, 3) not in [(r, c) for r, c, _ in O8]      # 8 is not below the cloud (8)
assert V[2][3] == 2 and V[3][2] == 1 and (2, 3) not in [(r, c) for r, c, _ in O6]       # low but cut off at height 6


def wf_lt(valley, r, c, h):                                  # the trap: "<" instead of "<=" floods a cell of height h
    if h < valley[r][c]:
        return 0
    f = h - valley[r][c]
    valley[r][c] = 255
    return f + wf_lt(valley, r - 1, c, h) + wf_lt(valley, r + 1, c, h) + wf_lt(valley, r, c - 1, h) + wf_lt(valley, r, c + 1, h)


assert wf_lt([row[:] for row in V], 1, 1, 6) == 11 != W6     # the 6 "floods" with 0 and passes the water on to the 1
_V_C = "{" + ", ".join("{" + ", ".join(map(str, r)) + "}" for r in V) + "}"
w_c.check("#define R 5\n#define C 5\n" + WF_SRC,
          f'int v1[R][C] = {_V_C}; int v2[R][C] = {_V_C}; printf("%d %d", waterfill(v1, 1, 1, 6), waterfill(v2, 1, 1, 8));',
          "6 28")


def grid(pfx, M, cell=84):
    """the valley; ids {pfx}-w<r><c> water (hidden), {pfx}-f<r><c> the fill amount (hidden), {pfx}-k<r><c> cloud frame"""
    out = []
    for r, row in enumerate(M):
        for c, v in enumerate(row):
            wall = v == 255
            bg = "#2a2f52" if wall else "var(--card)"
            col = "var(--muted)" if wall else "#e2e6ff"
            fs = round(cell * 0.3) if wall else round(cell * 0.42)
            out.append(
                f'<div style="position:relative;width:{cell}px;height:{cell}px;background:{bg};border:1px solid var(--line);'
                f'display:flex;align-items:center;justify-content:center;font-family:Consolas,monospace;font-size:{fs}px;color:{col}">'
                f'<i id="{pfx}-w{r}{c}" class="h" style="position:absolute;top:0;bottom:0;left:0;right:0;background:rgba(56,189,248,.45)"></i>'
                f'<span style="position:relative">{v}</span>'
                f'<span id="{pfx}-f{r}{c}" class="h" style="position:absolute;right:4px;top:0;font-size:{round(cell * 0.26)}px;'
                f'color:#7dd3fc;font-weight:700">+{h_fill.get((pfx, r, c), "")}</span>'
                f'<i id="{pfx}-k{r}{c}" class="h" style="position:absolute;top:-3px;bottom:-3px;left:-3px;right:-3px;'
                f'border:5px solid var(--brand);border-radius:6px"></i></div>')
    return (f'<div id="{pfx}" dir="ltr" style="display:grid;grid-template-columns:repeat({len(M[0])},{cell}px);'
            f'border-radius:10px;overflow:hidden">{"".join(out)}</div>')


h_fill = {}
for r, c, f in O6:
    h_fill[("g6", r, c)] = f
for r, c, f in O8:
    h_fill[("g8", r, c)] = f


def wids(pfx, cells, parts="wf"):
    return [f"{pfx}-{p}{r}{c}" for r, c, *_ in cells for p in parts]


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה הסרטון האחרון בקורס הרקורסיה: מבחן הגמר."),
    P("נפתור יחד שתי שאלות אמיתיות מהמבחנים, צעד אחר צעד, עם כל מה שלמדנו."),
    P("שאלה על מערך, ושאלה על מטריצה עם ארבע קריאות רקורסיביות.", hold=0.4),
], stage='<div class="kicker">R10 · רקורסיה</div><h1>מבחן גמר: שאלות אמיתיות</h1>'
         '<p>לפתור שאלות רקורסיה אמיתיות מהמבחנים, בלי רמזים.</p>', layout="title")

q1 = Scene("q1", "שאלה ראשונה: זוגיות במערך", [
    P("שאלה ראשונה, ממבחן: מערך, ובו כל מקום זוגי צריך להכיל מספר זוגי, וכל מקום אי-זוגי מספר אי-זוגי.", do=show("b-arr")),
    P("הפונקציה מחזירה **כמה** איברים מפרים את הכלל. והיא צריכה להיות רקורסיבית ויעילה.", do=show("q1-c1")),
    P("במערך הזה, במקום אחת יש שמונה, זוגי. ובמקום ארבע יש חמישים ואחת, אי-זוגי. שתי הפרות.",
      do=show("bb-x1", "bb-x4")),
    P(f"נשאל את שלוש השאלות. **בסיס:** מערך ריק, {m('size == 0')}. אין איברים, אין הפרות: אפס.", do=show("q1-c2"),
      say="נשאל את שלוש השאלות. בסיס: מערך ריק, סַייז שווה אפס. אין איברים, אין הפרות: אפס."),
    P(f"**צעד:** בודקים את האיבר האחרון, במקום {m('size - 1')}, וממשיכים עם {m('size - 1')}.", do=show("q1-c3"),
      say="צעד: בודקים את האיבר האחרון, במקום סַייז פחות אחת, וממשיכים עם סַייז פחות אחת."),
    P("**חיבור:** אם האחרון מפר את הכלל, מוסיפים אחת לתשובה של השאר. אחרת, מחזירים את התשובה של השאר כמו שהיא.",
      do=show("q1-c4"), hold=0.3),
], stage='<div class="cc-stack">' + f'<div id="b-arr" class="h">{arr("bb", B2, size=40)}</div>' + '</div>',
   panel=w_c.stem(Q1["id"], f"{m('int check_parity(int *arr, int size)')}")
         + st.card("q1-c1", "ex", "מחזירה את <b>מספר</b> האיברים שמפרים את הכלל")
         + st.card("q1-c2", "rule", f"🔑 בסיס: {m('size == 0')} → {m('0')}")
         + st.card("q1-c3", "rule", f"🔑 צעד: {m('arr[size-1]')}, ואז {m('size-1')}")
         + st.card("q1-c4", "rule", "🔑 חיבור: הפרה? אחת ועוד השאר"))

q1b = Scene("q1b", "הפתרון", [
    P("הנה פתרון של סטודנט, שקיבל ציון מלא. הבסיס והצעד בדיוק כמו שתכננו.", do=show("cc-m2", "cc-m3")),
    P(f"והבדיקה מתוחכמת: איבר מפר את הכלל כשהזוגיות שלו שונה מזו של המקום שלו, {m('size - 1')}.",
      do=hide("cc-m2", "cc-m3") + show("cc-m4"), say="והבדיקה מתוחכמת: איבר מפר את הכלל כשהזוגיות שלו שונה מזו של המקום שלו, סַייז פחות אחת."),
    P(f"כלומר כשהערך ועוד {m('size - 1')} אי-זוגי. וזה בדיוק כשהערך ועוד {m('size')} זוגי.", do=show("p-c1"),
      say="כלומר כשהערך ועוד סַייז פחות אחת אי-זוגי. וזה בדיוק כשהערך ועוד סַייז זוגי."),
    P("נריץ על המערך מהשאלה. שבע במקום חמש, ועוד שש: שלוש עשרה, אי-זוגי. תקין.",
      do=hide("cc-m4") + show("pa-k5")),
    P("חמישים ואחת במקום ארבע, ועוד חמש: חמישים ושש, זוגי. הפרה, ומוסיפים אחת.", do=hide("pa-k5") + show("pa-x4")),
    P("חמש, ושש, תקינים. שמונה במקום אחת, ועוד שתיים: עשר, זוגי. עוד הפרה.", do=show("pa-x1")),
    P("ושמונה במקום אפס, ועוד אחת: תשע. תקין. התשובה: שתיים, כמו בשאלה.", do=show("p-c2")),
    P("וזה יעיל: קריאה אחת לכל איבר, וזמן לינארי. ושימו לב: הבדיקה עובדת גם על מספרים שליליים.", do=show("p-c3"),
      hold=0.5),
], stage='<div class="cc-stack" style="gap:26px">' + w_c.code("cc", CP_SRC, size=27) + arr("pa", B2, size=34) + '</div>',
   panel=w_c.stem(Q1["id"], "פתרון סטודנט, ציון מלא")
         + st.card("p-c1", "rule", f"🔑 הפרה ⟺ {m('arr[size-1] + size')} זוגי")
         + st.card("p-c2", "ex", m("8, 8, 6, 5, 51, 7 → 2"))
         + st.card("p-c3", "ex", f"{m('size')} קריאות: {m('O(size)')}"))

q2 = Scene("q2", "שאלה שנייה: העמק הקסום", [
    P("שאלה שנייה, ממבחן: עמק, שמיוצג כמטריצה של גבהים, ומסביבו חומה בגובה מאתיים חמישים וחמש.", do=show("g0")),
    P("ענן עומד מעל אחד האזורים, בגובה מסוים, ומוריד גשם. המים זורמים לשכנים בצלע משותפת, לא באלכסון.",
      do=show("g0-k11", "w-c1")),
    P("אבל רק לאזורים נמוכים מגובה הענן. כל אזור כזה מתמלא עד גובה הענן.", do=show("w-c2")),
    P("צריך לכתוב פונקציה רקורסיבית שמחזירה כמה מים ירדו עד שהכול מוצף.", do=show("w-c3")),
    P("הרעיון: כל אזור מתמלא, ואז שולח את המים לארבעת השכנים שלו. ארבע קריאות רקורסיביות.", hold=0.3),
    P("אבל אזור מוצף יקבל מים בחזרה מהשכן שלו, וזה יחזור על עצמו לנצח. לכן **מסמנים** אזור שכבר הוצף.",
      do=show("w-c4"), hold=0.4),
], stage=grid("g0", V),
   panel=w_c.stem(Q2["id"], f"{m('int waterfill(int Valley[R][C], int CloudR, int CloudC, int CloudH)')}".replace(
       "<code>", '<code style="font-size:21px">'))
         + st.card("w-c1", "rule", "🔑 זורמים למעלה, למטה, שמאלה וימינה")
         + st.card("w-c2", "rule", "🔑 רק לאזור <b>נמוך</b> מהענן")
         + st.card("w-c3", "ex", "מחזירים את כמות המים הכוללת")
         + st.card("w-c4", "trap", "⚠️ בלי סימון: הלוך ושוב בין שני שכנים, בלי סוף"))

q2b = Scene("q2b", "הפתרון הרשמי", [
    P("הנה הפתרון הרשמי. הבסיס: אם הענן לא גבוה מהאזור, אין כאן מים, ומחזירים אפס.", do=show("wc-m1", "wc-m2")),
    P("גם החומה, בגובה מאתיים חמישים וחמש, עוצרת כאן. לכן אף פעם לא יוצאים מהמטריצה.", do=show("b-c1")),
    P("אחרת, האזור מתמלא בהפרש בין גובה הענן לגובה שלו.", do=hide("wc-m1", "wc-m2") + show("wc-m3")),
    P("ומסמנים אותו: הגובה שלו נהיה מאתיים חמישים וחמש, כמו חומה. ככה אף קריאה לא תמלא אותו שוב.",
      do=hide("wc-m3") + show("wc-m4", "b-c2")),
    P("ובסוף: המים כאן, ועוד ארבע קריאות, לארבעת השכנים.", do=hide("wc-m4") + show("wc-m5", "wc-m6", "wc-m7", "wc-m8", "wc-m9")),
    P("המלכודת: לכתוב קטן במקום קטן או שווה. אזור בגובה הענן בדיוק לא מוצף, ואסור לו להעביר מים הלאה.",
      do=hide("wc-m5", "wc-m6", "wc-m7", "wc-m8", "wc-m9") + show("wc-x1", "b-c3"), hold=0.5),
], stage=w_c.code("wc", WF_SRC, size=19),
   panel=st.card("b-c1", "rule", f"🔑 בסיס: {m('cloudH <= valley[r][c]')}")
         + st.card("b-c2", "rule", f"🔑 סימון: {m('valley[r][c] = 255')}")
         + st.card("b-c3", "trap", f"⚠️ {m('<=')} ולא {m('<')}: בגובה הענן אין הצפה"))

q2c = Scene("q2c", "נריץ", [
    P("נריץ על העמק שלנו: ענן בגובה שש, מעל האזור בגובה שלוש. הוא מתמלא בשלוש, ומסומן.",
      do=show("g6-k11", *wids("g6", O6[:1]))),
    P("למעלה: חומה. למטה: ארבע, נמוך משש, מתמלא בשתיים. ממנו ממשיכים, אבל שש, תשע והחומה לא נמוכים מהענן.",
      do=show(*wids("g6", O6[1:2]))),
    P("שמאלה מהאזור הראשון: חומה. וימינה: חמש, מתמלא באחת. שמונה ותשע לידו גבוהים מדי.", do=show(*wids("g6", O6[2:3]))),
    P("סך הכול: שלוש ועוד שתיים ועוד אחת, שש.", do=show("n-c1"), hold=0.3),
    P("שימו לב לשתיים ולאחת למטה: הם נמוכים, אבל המים לא מגיעים אליהם. הם מוקפים באזורים גבוהים מהענן.",
      do=show("n-c2"), hold=0.4),
    P("ועם ענן בגובה שמונה, השש כבר מוצף, והמים עוברים דרכו לאחת, לשבע ולשתיים. סך הכול: עשרים ושמונה.",
      do=hide("g6") + show("g8", "g8-k11", *wids("g8", O8), "n-c3"), hold=0.4),
    P("והשמונה לא מוצף: הוא בדיוק בגובה הענן. אותו קטן או שווה מהבסיס.", do=show("n-c4"), hold=0.5),
], stage='<div style="display:grid">' + f'<div style="grid-area:1/1">{grid("g6", V)}</div>'
         + f'<div style="grid-area:1/1" id="g8w">{grid("g8", V).replace(chr(34) + "g8" + chr(34) + " dir", chr(34) + "g8" + chr(34) + " class=" + chr(34) + "h" + chr(34) + " dir")}</div></div>',
   panel=st.card("n-c1", "ex", m("waterfill(v, 1, 1, 6) = 3 + 2 + 1 = 6"))
         + st.card("n-c2", "trap", "⚠️ אזור נמוך שמוקף בגבוהים לא מוצף")
         + st.card("n-c3", "ex", m("waterfill(v, 1, 1, 8) = 28"))
         + st.card("n-c4", "rule", f"🔑 {m('8 <= 8')}: לא מוצף"))

recap = Scene("recap", "סיכום הקורס", [
    P("לסיכום הקורס: בכל שאלת כתיבה שואלים שלוש שאלות: בסיס, צעד, וחיבור.", do=show("r-1")),
    P("במערך מקטינים את הגודל, ובודקים איבר אחד בכל קריאה. כך הפתרון לינארי.", do=show("r-2")),
    P("וכשיש כמה קריאות, כמו במטריצה, מסמנים את מה שכבר טופל, כדי שהקריאות ייעצרו.", do=show("r-3")),
    P("ובשאלות מעקב: טבלה, עץ קריאות, וערכים מלמטה למעלה. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", CP_SRC, size=28) + '</div>',
   panel=st.card("r-1", "rule", "🔑 בסיס, צעד, חיבור")
         + st.card("r-2", "rule", "🔑 מערך: איבר אחד בכל קריאה")
         + st.card("r-3", "trap", "⚠️ כמה קריאות? מסמנים מה שכבר טופל")
         + st.card("r-4", "ex", "מעקב: טבלה, עץ, ערכים מלמטה למעלה"))

SCENES = [title, q1, q1b, q2, q2b, q2c, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R10", "recursion", "מבחן גמר: שאלות אמיתיות", SCENES, bank={"25A-B-Q1": None, "23A-A-Q4": None})
