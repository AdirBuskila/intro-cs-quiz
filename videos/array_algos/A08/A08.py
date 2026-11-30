# -*- coding: utf-8 -*-
"""A08 · בוס: שאלות מבחן אמיתיות — boss walkthrough (build: tools/video/vid.py A08).

Source: courses/array_algos/C08.js (boss; goal: real exam questions on arrays and complexity). Exam anchors (the plan's):
19A-B-Q4 (is b a cyclic right rotation of a; distinct values; O(n)) and 19A-B-Q3b (the bonus of 19A-B-Q3a: the
smallest index i such that every distinct in-range value appears in a[0..i]; O(n), helper array allowed). Both are
open questions (bank key None) and neither is in any quiz.
Not used on purpose: the five boss-quiz items 19A-A-Q3a, 19A-A-Q4, 20A-A-Q3b, 23A-A-Q1, 25A-A-Q1, and 19A-A-Q3b (the
bonus of the boss item 19A-A-Q3a, a twin). No palindrome, opposite-direction, sortpairs or prefix-sum-split content.
Every value comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_array_algos as wa
import random

rng = random.Random(8)

# ---------------------------------------------------------------- 19A-B-Q4 (verified)
Q1 = BANK["19A-B-Q4"]
assert "a = {5,2,8,4,1}" in Q1["question"] and "b = {4,1,5,2,8}" in Q1["question"] and "תחזיר `1`" in Q1["question"]
ROT_SRC = """int is_rotation(int* a, int* b, int n)
{
    int i, k = -1;
    if (n == 0)
        return 1;
    for (i = 0; i < n; i++)
        if (b[i] == a[0])
            k = i;
    if (k == -1)
        return 0;
    for (i = 0; i < n; i++)
        if (b[(i + k) % n] != a[i])
            return 0;
    return 1;
}"""


def is_rot(a, b):
    n = len(a)
    if n == 0:
        return 1, None
    k = next((i for i in range(n) if b[i] == a[0]), -1)
    if k == -1:
        return 0, k
    return int(all(b[(i + k) % n] == a[i] for i in range(n))), k


RA, RB, RB2 = [5, 2, 8, 4, 1], [4, 1, 5, 2, 8], [4, 1, 5, 8, 2]
assert is_rot(RA, RB) == (1, 2) and is_rot(RA, RB2) == (0, 2)
assert [(i + 2) % 5 for i in range(5)] == [2, 3, 4, 0, 1]
assert RB == RA[-2:] + RA[:-2]                                  # two cells to the right
for _ in range(400):
    n = rng.randint(1, 7)
    a = rng.sample(range(20), n)
    b = rng.sample(range(20), n) if rng.random() < .4 else (lambda r: a[-r:] + a[:-r] if r else list(a))(rng.randrange(n))
    want = int(any(b == (a[-r:] + a[:-r] if r else a) for r in range(n)))
    assert is_rot(a, b)[0] == want
w_c.check(ROT_SRC, "int a[5] = {5, 2, 8, 4, 1}; int b[5] = {4, 1, 5, 2, 8}; int c[5] = {4, 1, 5, 8, 2};"
          " printf(\"%d %d\", is_rotation(a, b, 5), is_rotation(a, c, 5));", "1 0")
BIDX = [[f"{k}"] for k in range(5)]

# ---------------------------------------------------------------- 19A-B-Q3b (verified)
Q2 = BANK["19A-B-Q3b"]
assert "{1,9999,1,4,2,1}" in Q2["question"] and "תחזיר `4`" in Q2["question"] and "{2,8888,2,5,2}" in Q2["question"]
PRE_SRC = """int min_prefix_index(int* a, int n)
{
    int i, total = 0, found = 0;
    int* seen = (int*)calloc(n, sizeof(int));
    for (i = 0; i < n; i++)
        if (a[i] >= 0 && a[i] < n && seen[a[i]] == 0) {
            seen[a[i]] = 1;
            total++;
        }
    for (i = 0; i < n; i++) {
        if (a[i] >= 0 && a[i] < n && seen[a[i]] == 1) {
            seen[a[i]] = 2;
            found++;
        }
        if (found == total) {
            free(seen);
            return i;
        }
    }
    free(seen);
    return -1;
}"""


def mpi(a):
    n = len(a)
    seen, total, found = [0] * n, 0, 0
    for v in a:
        if 0 <= v < n and seen[v] == 0:
            seen[v] = 1
            total += 1
    for i, v in enumerate(a):
        if 0 <= v < n and seen[v] == 1:
            seen[v] = 2
            found += 1
        if found == total:
            return i, total
    return -1, total


PA, PB = [1, 9999, 1, 4, 2, 1], [2, 8888, 2, 5, 2]
assert mpi(PA) == (4, 3) and mpi(PB) == (0, 1)
for _ in range(400):
    n = rng.randint(1, 9)
    a = [rng.choice([rng.randint(0, n - 1), rng.randint(n, 3 * n), -1]) for _ in range(n)]
    s = {v for v in a if 0 <= v < n}
    want = next(i for i in range(n) if s <= set(a[:i + 1]))
    assert mpi(a)[0] == want
w_c.check(PRE_SRC, "int a[6] = {1, 9999, 1, 4, 2, 1}; int b[5] = {2, 8888, 2, 5, 2};"
          " printf(\"%d %d\", min_prefix_index(a, 6), min_prefix_index(b, 5));", "4 0")
SEEN = [0, [0, 1, 2], [0, 1, 2], 0, [0, 1, 2], 0]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה שלב הבוס: שתי שאלות אמיתיות מהמבחנים, בלי רמזים."),
    P("בכל אחת נקרא את הדרישות, נבחר שיטה, ונבדוק מקרי קצה."),
    P("ושימו לב: בשתיהן נדרש סדר גודל לינארי.", hold=0.4),
], stage='<div class="kicker">A08 · שלב הבוס</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שאלות מערכים וסיבוכיות מהמבחנים: מערך עזר, אינדקסים, ומעבר לינארי.</p>', layout="title")

q1a = Scene("q1a", "שאלה 1: סיבוב ציקלי", [
    P(f"שאלה ראשונה: האם {m('b')} הוא סיבוב ציקלי ימינה של {m('a')}? כל הערכים בכל מערך שונים זה מזה.",
      do=show("ra", "rb"), say="שאלה ראשונה: האם המערך בִּי הוא סיבוב ציקלי ימינה של אֵיי? כל הערכים בכל מערך שונים זה מזה."),
    P("סיבוב ימינה: כל איבר זז ימינה, ומי שנופל מהסוף חוזר להתחלה. כאן סיבוב בשני תאים.", do=show("r-c1")),
    P("הפתרון הנאיבי: לנסות כל אחד מהסיבובים, ולהשוות כל אחד במעבר שלם. זה ריבועי, ונדרש לינארי.",
      do=show("r-c2"), say="הפתרון הנאיבי: לנסות כל אחד מהסיבובים, ולהשוות כל אחד במעבר שלם. זה אוֹ של אֶן בריבוע, ונדרש לינארי."),
    P("הרמז בדרישות: הערכים **שונים**. אז האיבר הראשון של המערך הראשון מופיע במערך השני לכל היותר פעם אחת.",
      do=show("ra-h0")),
    P("חמש נמצא במערך השני במקום שתיים. אז אם זה סיבוב, הוא חייב להיות סיבוב בשני תאים בדיוק.",
      do=show("rb-h2", "rb-g2", "r-c3")),
    P("סיבוב אחד אפשרי בלבד. נשאר רק לבדוק אותו, ובמעבר אחד.", hold=0.5),
], stage='<div class="cc-stack">' + wa.arr("ra", RA, size=40, hidden=True) + wa.arr("rb", RB, size=40, hidden=True) + '</div>',
   panel=w_c.stem(Q1["id"], f"האם {m('b')} סיבוב ציקלי ימינה של {m('a')}? הערכים שונים, זמן {m('O(n)')}.")
         + st.card("r-c1", "ex", m("{5,2,8,4,1} → {4,1,5,2,8}"))
         + st.card("r-c2", "trap", f"⚠️ כל הסיבובים: {m('O(n^2)')}")
         + st.card("r-c3", "rule", f"🔑 {m('a[0]')} ב-{m('b[2]')}: סיבוב ב-{m('k = 2')}"))

q1b = Scene("q1b", "שאלה 1: הקוד", [
    P(f"מעבר ראשון: מחפשים את {m('a[0]')} בתוך {m('b')}, ושומרים את המקום ב-{m('k')}.", do=show("rc", "rc-m5", "rc-m6", "rc-m7"),
      say="מעבר ראשון: מחפשים את האיבר הראשון של אֵיי בתוך בִּי, ושומרים את המקום בקֵיי."),
    P(f"אם לא נמצא, {m('k')} נשאר מינוס אחת, ומחזירים אפס מיד.", do=hide("rc-m5", "rc-m6", "rc-m7") + show("rc-m8", "rc-m9"),
      say="אם לא נמצא, קֵיי נשאר מינוס אחת, ומחזירים אפס מיד."),
    P(f"מעבר שני: סיבוב ב-{m('k')} תאים שולח את {m('a[i]')} למקום {m('i + k')}. אבל מעבר לסוף חוזרים להתחלה.",
      do=hide("rc-m8", "rc-m9") + show("rc-m10", "rc-m11"),
      say="מעבר שני: סיבוב בקֵיי תאים שולח את האיבר במקום אַיי למקום אַיי ועוד קֵיי. אבל מעבר לסוף, חוזרים להתחלה."),
    P(f"לכן השארית: {m('(i + k) % n')}. אחת לשלוש, שתיים לארבע, שלוש לאפס, ארבע לאחת.", do=show("ri"),
      say="לכן לוקחים שארית בחלוקה באֶן. אחת הולך לשלוש, שתיים לארבע, שלוש לאפס, וארבע לאחת."),
    P("כל המקומות מתאימים, ומחזירים אחת. ואם שני איברים במערך השני היו מוחלפים, ההפרה הראשונה הייתה מחזירה אפס.",
      do=show("r-c4")),
    P(f"המלכודת: לשכוח את {m('% n')}, ולקרוא מחוץ לגבולות של {m('b')}.", do=show("rc-x11", "r-c5"),
      say="המלכודת: לשכוח את השארית, ולקרוא מחוץ לגבולות של בִּי."),
    P("ומקרה קצה: מערך ריק נחשב סיבוב. והזמן: שני מעברים, לינארי. בלי מערך עזר.", do=hide("rc-x11") + show("rc-m3", "rc-m4", "r-c6"),
      hold=0.6, say="ומקרה קצה: מערך ריק נחשב סיבוב. והזמן: שני מעברים, אוֹ של אֶן. בלי מערך עזר."),
], stage='<div class="cc-stack">' + f'<div id="rc" class="h">{w_c.code("rc", ROT_SRC, size=20)}</div>'
         + wa.tab("ri", ["<code>i</code>", "0", "1", "2", "3", "4"],
                  [["<code>(i+2)%5</code>", "2", "3", "4", "0", "1"]], size=24, hidden=False, raw=True).replace(
                      'class="aa-tab" id="ri"', 'class="aa-tab h" id="ri"') + '</div>',
   panel=st.card("r-c4", "ex", m("b[(i+2)%5] == a[i]") + " לכל " + m("i") + ": מחזירים 1")
         + st.card("r-c5", "trap", f"⚠️ בלי {m('% n')}: חריגה מהמערך")
         + st.card("r-c6", "rule", f"🔑 שני מעברים: {m('O(n)')}, זיכרון {m('O(1)')}"))

q2a = Scene("q2a", "שאלה 2: הקידומת הקצרה", [
    P(f"שאלה שנייה: מה האינדקס הקטן ביותר {m('i')}, כך שכל הערכים השונים מהתחום כבר הופיעו עד {m('i')}?",
      do=show("pa"), say="שאלה שנייה: מה האינדקס הקטן ביותר אַיי, כך שכל הערכים השונים מהתחום כבר הופיעו עד אַיי?"),
    P("התחום: אפס עד חמש. תשע תשע תשע תשע לא בתחום, ולא נחשב.", do=show("pa-r1")),
    P("הערכים בתחום: אחת, ארבע ושתיים. השתיים מופיע לראשונה במקום ארבע, ולכן התשובה ארבע.",
      do=show("pa-g0", "pa-g3", "pa-g4", "pa-h4")),
    P("הקושי: כשעוברים משמאל לימין, אי אפשר לדעת שהגענו לכולם, אם לא יודעים **כמה** יש.", do=hide("pa-h4") + show("p-c1")),
    P("לכן שני מעברים. הראשון סופר כמה ערכים שונים יש בתחום, בדיוק כמו בחלק הראשון של השאלה.",
      do=show("p-c2")),
    P("והשני עובר מההתחלה, וסופר כמה מהם כבר נראו. ברגע שהמספרים משתווים, זו התשובה.", hold=0.5),
], stage='<div class="cc-stack">' + wa.arr("pa", PA, size=34, cw=110, hidden=True) + '</div>',
   panel=w_c.stem(Q2["id"], f"האינדקס הקטן ביותר {m('i')} שעד אליו הופיעו כל הערכים השונים מהתחום {m('0..n-1')}. "
                            f"זמן {m('O(n)')}, מותר מערך עזר.")
         + st.card("p-c1", "trap", "⚠️ צריך לדעת כמה ערכים יש בסך הכול")
         + st.card("p-c2", "rule", "🔑 מעבר 1: סופרים. מעבר 2: מחפשים"))

q2b = Scene("q2b", "שאלה 2: הקוד", [
    P(f"מעבר ראשון: כל ערך בתחום שעוד לא סומן, מסמנים באחת, ומגדילים את {m('total')}.",
      do=show("pc", "pc-m5", "pc-m6", "pc-m7", "ps", "ps-v1-1", "ps-v4-1", "ps-v2-1") + hide("ps-v1-0", "ps-v4-0", "ps-v2-0"),
      say="מעבר ראשון: כל ערך בתחום שעוד לא סומן, מסמנים באחת, ומגדילים את הטוֹטַאל."),
    P("בדוגמה שלושה ערכים: אחת, שתיים וארבע.", do=show("pt-1") + hide("pt-0")),
    P("מעבר שני: ערך שמסומן באחת נראה עכשיו לראשונה. מסמנים אותו בשתיים, ומגדילים את המונה.",
      do=hide("pc-m5", "pc-m6", "pc-m7") + show("pc-m10", "pc-m11", "pc-m12")),
    P("הסימון בשתיים חשוב: האחת השנייה כבר לא תיספר שוב.",
      do=show("ps-v1-2", "pf-1") + hide("ps-v1-1", "pf-0", "pc-m10", "pc-m11", "pc-m12")),
    P("ארבע: שני ערכים. שתיים: שלושה. המונה הגיע לשלוש, שווה לסך הכול. מחזירים ארבע.",
      do=show("ps-v4-2", "ps-v2-2", "pf-3", "pc-m14", "pc-m16") + hide("ps-v4-1", "ps-v2-1", "pf-1")),
    P("ובדוגמה השנייה יש ערך אחד בלבד בתחום, שתיים. הוא כבר באינדקס אפס, אז מחזירים אפס.", do=hide("pc-m14", "pc-m16") + show("q-c1")),
    P("הזמן: שני מעברים, כל צעד בזמן קבוע. לינארי, עם מערך עזר אחד. ולא לשכוח לשחרר אותו בכל יציאה.",
      do=show("pc-m15", "pc-m19"), hold=0.6, say="הזמן: שני מעברים, כל צעד בזמן קבוע. אוֹ של אֶן, עם מערך עזר אחד. ולא לשכוח לשחרר אותו בכל יציאה."),
], stage='<div class="cc-stack">' + f'<div id="pc" class="h">{w_c.code("pc", PRE_SRC, size=16)}</div>'
         + '<div class="aa-row2">' + wa.arr("ps", SEEN, size=24, hidden=True)
         + wa.var("pt", "total", [0, 3], size=26) + wa.var("pf", "found", [0, 1, 2, 3], size=26) + '</div></div>',
   panel=st.card("q-c1", "ex", m("{2,8888,2,5,2}") + ": מחזירים 0")
         + st.card("q-c2", "rule", "🔑 0: לא בדרך · 1: קיים · 2: כבר נמצא")
         .replace('class="card rule h"', 'class="card rule"'))

recap = Scene("recap", "סיכום", [
    P("לסיכום שלב הבוס: קודם קוראים את הדרישות. ערכים שונים, תחום קטן, מותר עזר.", do=show("r-1")),
    P("ערכים שונים קבעו את גודל הסיבוב במעבר אחד. תחום קטן איפשר מערך סימון.", do=show("r-2")),
    P("ונימוק הזמן: כמה מעברים, וכמה עולה כל צעד. שני מעברים בזמן קבוע זה לינארי.", do=show("r-3")),
    P("ובסוף מקרי קצה: מערך ריק, ערכים מחוץ לתחום, ואין תשובה. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + wa.tab("rt", ["שאלה", "רעיון", "זמן"],
                                           [["סיבוב ציקלי", "<code>k</code> מ-<code>a[0]</code>, ואז <code>% n</code>", "<code>O(n)</code>"],
                                            ["קידומת קצרה", "סופרים, ואז מחפשים", "<code>O(n)</code>"]],
                                           size=28, hidden=False, raw=True) + '</div>',
   panel=st.card("r-1", "rule", "🔑 קודם הדרישות")
         + st.card("r-2", "ex", "כל דרישה היא רמז לשיטה")
         + st.card("r-3", "ex", "נימוק: מעברים × מחיר צעד")
         + st.card("r-4", "trap", "⚠️ מקרי קצה"))

SCENES = [title, q1a, q1b, q2a, q2b, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A08", "array_algos", "בוס: שאלות מבחן אמיתיות", SCENES, bank={"19A-B-Q4": None, "19A-B-Q3b": None})
