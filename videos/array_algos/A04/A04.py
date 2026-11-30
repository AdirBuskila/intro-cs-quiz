# -*- coding: utf-8 -*-
"""A04 · מעבר יחיד וסכום רץ — video script (build: tools/video/vid.py A04).

Source: courses/array_algos/C04.js (goal: replace a computation repeated inside a loop by a variable updated during
one pass, and get O(n)). Exam anchor: 22A-B-Q4 (maxmax: read n numbers with scanf and print every number that is
strictly larger than all the numbers before it; O(n), no array), an open question (bank key None) no guided quiz uses.
Avoided on purpose: every quiz item of the course. C04 is all about pivot() (the lesson's {1,7,3,6,5,6} -> 3, the
naive count 380 for n = 20, its order, its line order, its bug line): pivot is not shown or mentioned. The boss item
25A-A-Q1 (index_half, a prefix sum equal to the rest) is not shown either.
Worked examples (own): prefix sums of {3,1,4,1,5} = {3,4,8,9,14} (naive 1+2+3+4+5 = 15 additions vs 4 updates);
best_gain of {7,1,5,3,6,4} = 5 with a running minimum (naive: every pair, 15 pairs).
Every value comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check /
w_c.run with scanf fed from an array).
"""
from itertools import accumulate
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

# ---------------------------------------------------------------- functions (verified)
NAIVE_SRC = """for (i = 0; i < n; i++) {
    p[i] = 0;
    for (j = 0; j <= i; j++)
        p[i] += a[j];
}"""
RUN_SRC = """p[0] = a[0];
for (i = 1; i < n; i++)
    p[i] = p[i - 1] + a[i];"""
A1 = [3, 1, 4, 1, 5]
P1 = list(accumulate(A1))
assert P1 == [3, 4, 8, 9, 14]
assert sum(i + 1 for i in range(5)) == 15 and sum(i + 1 for i in range(1000)) == 500500
body = "int a[5] = {3, 1, 4, 1, 5}; int p[5]; int n = 5, i, j; %s for (i = 0; i < n; i++) printf(\"%%d \", p[i]);"
w_c.check("", body % NAIVE_SRC.replace("\n", " "), "3 4 8 9 14 ")
w_c.check("", body % RUN_SRC.replace("\n", " "), "3 4 8 9 14 ")
PV = [[None, v] for v in P1]                 # the prefix array fills cell by cell

GAIN_SRC = """int best_gain(int* a, int n)
{
    int i, mn = a[0], best = 0;
    for (i = 1; i < n; i++) {
        if (a[i] - mn > best)
            best = a[i] - mn;
        if (a[i] < mn)
            mn = a[i];
    }
    return best;
}"""
A2 = [7, 1, 5, 3, 6, 4]


def gain(a):
    mn, best, log = a[0], 0, []
    for i in range(1, len(a)):
        if a[i] - mn > best:
            best = a[i] - mn
        if a[i] < mn:
            mn = a[i]
        log.append((mn, best))
    return best, log


G, GL = gain(A2)
assert G == 5 == max(A2[j] - A2[i] for i in range(6) for j in range(i + 1, 6))
assert GL == [(1, 0), (1, 4), (1, 4), (1, 5), (1, 5)] and len([(i, j) for i in range(6) for j in range(i + 1, 6)]) == 15
import random
rng = random.Random(4)
for _ in range(300):
    a = [rng.randint(-20, 20) for _ in range(rng.randint(1, 10))]
    assert gain(a)[0] == max([0] + [a[j] - a[i] for i in range(len(a)) for j in range(i + 1, len(a))])
w_c.check(GAIN_SRC, "int a[6] = {7, 1, 5, 3, 6, 4}; int b[3] = {9, 4, 2}; printf(\"%d %d\", best_gain(a, 6), best_gain(b, 3));",
          "5 0")

# exam 22A-B-Q4
Q = BANK["22A-B-Q4"]
assert "2,6,3,4,7,5" in Q["question"] and "`6,7`" in Q["question"] and "אין להשתמש במערך" in Q["question"]
EX_SRC = """int maxmax(int n)
{
    int max, i, num;
    scanf("%d", &max);
    for (i = 0; i < n - 1; i++) {
        scanf("%d", &num);
        if (num > max) {
            printf("%d ", num);
            max = num;
        }
    }
    return 0;
}"""


def maxmax(xs):
    mx, out = xs[0], []
    for v in xs[1:]:
        if v > mx:
            out.append(v)
            mx = v
    return out


XS = [2, 6, 3, 4, 7, 5]
assert maxmax(XS) == [6, 7]
assert maxmax([4, 4, 5]) == [5]                          # equal is not "strictly larger"
FEED = "int IN_[] = {%s}; int k_ = 0;\n#define scanf(f, p) (*(p) = IN_[k_++], 1)\n"


def run_maxmax(src, xs):
    return w_c.run(w_c.PRE + FEED % ", ".join(map(str, xs)) + src + f"\nint main(void) {{ maxmax({len(xs)}); return 0; }}\n")


for xs, want in ((XS, "6 7 "), ([4, 4, 5], "5 "), ([9, 1, 2], "")):
    got = run_maxmax(EX_SRC, xs)
    assert got is None or got == want, got
if w_c.CC:                                                # the trap: >= also prints an equal number
    assert run_maxmax(EX_SRC.replace("num > max", "num >= max"), [4, 4, 5]) == "4 5 "
MXV = [[2], [2, 6], [2, 6], [2, 6], [2, 6, 7], [2, 6, 7]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לא לחשב את אותו הדבר שוב ושוב בתוך לולאה."),
    P("במקום זה נשמור משתנה, ונעדכן אותו במעבר אחד על המערך."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">A04 · אלגוריתמי מערכים יעילים</div><h1>מעבר יחיד וסכום רץ</h1>'
         '<p>משתנה שמתעדכן תוך כדי מעבר אחד, במקום חישוב חוזר בתוך הלולאה.</p>', layout="title")

idea = Scene("idea", "סכומים חלקיים", [
    P(f"רוצים מערך {m('p')}, שבו כל תא הוא סכום כל האיברים עד אליו, כולל.", do=show("i-a"),
      say="רוצים מערך פִּי, שבו כל תא הוא סכום כל האיברים עד אליו, כולל."),
    P("הדרך הנאיבית: לכל תא, לחבר מחדש את כל האיברים מההתחלה.", do=show("i-n")),
    P("לתא הראשון חיבור אחד, לשני שניים, וכך הלאה. בחמישה איברים, חמש עשרה חיבורים.", do=show("i-c1")),
    P("ובאלף איברים, יותר מחצי מיליון. זה משולש, כלומר ריבועי.", do=show("i-c2"),
      say="ובאלף איברים, יותר מחצי מיליון. זה משולש, כלומר אוֹ של אֶן בריבוע."),
    P("אבל שימו לב: הסכום עד התא הרביעי הוא בדיוק הסכום עד השלישי, ועוד איבר אחד.", do=show("i-r")),
    P("שלוש. שלוש ועוד אחת, ארבע. ועוד ארבע, שמונה. ועוד אחת, תשע. ועוד חמש, ארבע עשרה.",
      do=show(*[f"ip-v{k}-1" for k in range(5)]) + hide(*[f"ip-v{k}-0" for k in range(5)])),
    P("כל תא מחושב מהתא שלפניו בפעולה אחת. מעבר אחד, וזה לינארי.", do=show("i-c3"),
      say="כל תא מחושב מהתא שלפניו בפעולה אחת. מעבר אחד, וזה אוֹ של אֶן."),
    P("זה כל הרעיון: **לא מחשבים מחדש**. שומרים את מה שכבר חישבנו, ומעדכנים.", hold=0.5),
], stage='<div class="cc-stack">' + wa.arr("i-a", A1, size=32, hidden=True)
         + '<div class="aa-row2">' + f'<div id="i-n" class="h">{w_c.code("in", NAIVE_SRC, size=22)}</div>'
         + f'<div id="i-r" class="h">{w_c.code("ir", RUN_SRC, size=22)}</div></div>'
         + wa.arr("ip", PV, size=32) + '</div>',
   panel=st.card("i-c1", "trap", f"⚠️ נאיבי: {m('1 + 2 + 3 + 4 + 5 = 15')} חיבורים")
         + st.card("i-c2", "ex", f"{m('n = 1000')}: יותר מחצי מיליון")
         + st.card("i-c3", "rule", f"🔑 {m('p[i] = p[i-1] + a[i]')}: {m('O(n)')}"))

ex1 = Scene("ex1", "מינימום רץ", [
    P("עוד דוגמה: מחירי מניה לפי ימים. קונים ביום אחד, ומוכרים ביום מאוחר יותר. מה הרווח הגדול ביותר?",
      do=show("e1a")),
    P("הדרך הנאיבית: לבדוק כל זוג ימים. לולאה בתוך לולאה, וזה שוב ריבועי.", do=show("e1-c1"),
      say="הדרך הנאיבית: לבדוק כל זוג ימים. לולאה בתוך לולאה, וזה שוב אוֹ של אֶן בריבוע."),
    P(f"אבל ביום מסוים, הקנייה הכי טובה היא במחיר **הנמוך ביותר עד עכשיו**. נשמור אותו ב-{m('mn')}.",
      do=show("e1-code", "e1m", "e1b"), say="אבל ביום מסוים, הקנייה הכי טובה היא במחיר הנמוך ביותר עד עכשיו. נשמור אותו במשתנה מִין."),
    P("ביום השני המחיר אחת: אין רווח, אבל המינימום יורד לאחת.",
      do=show("e1a-h1", "e1-m6", "e1m-1") + hide("e1m-0")),
    P(f"ביום השלישי: חמש פחות אחת, ארבע. זה הרווח הכי טוב עד עכשיו, אז {m('best')} נהיה ארבע.",
      do=hide("e1a-h1", "e1-m6") + show("e1a-h2", "e1-m4", "e1b-1") + hide("e1b-0"),
      say="ביום השלישי: חמש פחות אחת, ארבע. זה הרווח הכי טוב עד עכשיו, אז בֶּסְט נהיה ארבע."),
    P("ביום הרביעי, שלוש פחות אחת זה רק שתיים. ביום החמישי, שש פחות אחת: חמש. שיא חדש.",
      do=hide("e1a-h2") + show("e1a-h4", "e1b-2") + hide("e1b-1")),
    P("וביום האחרון, ארבע פחות אחת, שלוש. התשובה: חמש.", do=hide("e1a-h4", "e1-m4") + show("e1a-g1", "e1a-g4", "e1-c2")),
    P(f"משתנה אחד, {m('mn')}, מחליף לולאה פנימית שלמה. הוא מסכם את כל מה שהיה לפני היום הנוכחי.",
      do=show("e1-c3"), hold=0.5, say="משתנה אחד, מִין, מחליף לולאה פנימית שלמה. הוא מסכם את כל מה שהיה לפני היום הנוכחי."),
], stage='<div class="cc-stack">' + wa.arr("e1a", A2, size=32, hidden=True)
         + f'<div id="e1-code" class="h">{w_c.code("e1", GAIN_SRC, size=22)}</div>'
         + '<div class="aa-row2">' + wa.var("e1m", "mn", [7, 1], hidden=True) + wa.var("e1b", "best", [0, 4, 5], hidden=True) + '</div></div>',
   panel=st.card("e1-c1", "trap", f"⚠️ כל זוג ימים: {m('O(n^2)')}")
         + st.card("e1-c2", "ex", f"קונים ב-{m('1')}, מוכרים ב-{m('6')}: רווח {m('5')}")
         + st.card("e1-c3", "rule", f"🔑 {m('mn')} = הקטן ביותר עד עכשיו: {m('O(n)')}"))

exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: הפונקציה קולטת {m('n')} מספרים, ומדפיסה כל מספר שגדול **ממש** מכל אלה שלפניו.",
      do=show("xin"), say="שאלה ממבחן: הפונקציה קולטת אֶן מספרים, ומדפיסה כל מספר שגדול ממש מכל אלה שלפניו."),
    P("הדרישות: סדר גודל לינארי, ואסור להשתמש במערך. אז אי אפשר לשמור את כל מה שנקלט.", do=show("x-c1")),
    P("אבל צריך לזכור רק דבר אחד: **המקסימום עד עכשיו**. אם מספר גדול ממנו, הוא גדול מכולם.",
      do=show("x-code")),
    P(f"את המספר הראשון קולטים לתוך {m('max')} מחוץ ללולאה, ולא מדפיסים אותו.", do=show("xc-m3", "xm", "xo"),
      say="את המספר הראשון קולטים לתוך מַקְס מחוץ ללולאה, ולא מדפיסים אותו."),
    P(f"הלולאה קולטת את {m('n - 1')} הנותרים. שש גדול משתיים: מדפיסים, ו-{m('max')} נהיה שש.",
      do=hide("xc-m3") + show("xc-m6", "xc-m7", "xc-m8", "xin-h1", "xo-1", "xm-1") + hide("xm-0", "xo-0"),
      say="הלולאה קולטת את אֶן פחות אחת הנותרים. שש גדול משתיים: מדפיסים, ומַקְס נהיה שש."),
    P("שלוש וארבע לא גדולים משש: לא קורה כלום.", do=hide("xin-h1", "xc-m7", "xc-m8") + show("xin-r2", "xin-r3")),
    P("שבע גדול משש: מדפיסים. וחמש לא. הפלט: שש, שבע, כמו בשאלה.",
      do=show("xin-h4", "xo-2", "xm-2", "xin-r5") + hide("xm-1", "xo-1", "xc-m6"), hold=0.3),
    P(f"למה {m('>')} ולא {m('>=')}? כי \"גדול ממש\". עם גדול-שווה, מספר ששווה למקסימום היה מודפס.",
      do=hide("xin-h4") + show("xc-x6", "x-c2"),
      say="למה גדול, ולא גדול או שווה? כי גדול ממש. עם גדול או שווה, מספר ששווה למקסימום היה מודפס."),
    P(f"וחשוב לעדכן את {m('max')} אחרי ההדפסה. בלי זה, כל מספר שגדול מהראשון יודפס.", do=hide("xc-x6") + show("xc-m8"),
      say="וחשוב לעדכן את מַקְס אחרי ההדפסה. בלי זה, כל מספר שגדול מהראשון יודפס."),
    P("קליטה אחת לכל מספר, ובדיקה בזמן קבוע: לינארי. והזיכרון קבוע, שלושה משתנים.", do=show("x-c3"), hold=0.6,
      say="קליטה אחת לכל מספר, ובדיקה בזמן קבוע: אוֹ של אֶן. והזיכרון קבוע, שלושה משתנים."),
], stage='<div class="cc-stack">' + wa.arr("xin", XS, size=30, hidden=True)
         + f'<div id="x-code" class="h">{w_c.code("xc", EX_SRC, size=22)}</div>'
         + '<div class="aa-row2">' + wa.var("xm", "max", [2, 6, 7], hidden=True)
         + wa.var("xo", "פלט", ["", "6", "6 7"], hidden=True) + '</div></div>',
   panel=w_c.stem(Q["id"], f"{m('int maxmax(int n)')} קולטת {m('n')} מספרים ומדפיסה כל מספר שגדול ממש מכל הקודמים. "
                           f"זמן {m('O(n)')}, בלי מערך.")
         + st.card("x-c1", "rule", "🔑 בלי מערך: שומרים רק את המקסימום")
         + st.card("x-c2", "trap", f"⚠️ {m('>=')} מדפיס גם מספר שווה")
         + st.card("x-c3", "ex", f"זמן {m('O(n)')}, זיכרון {m('O(1)')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: אם בתוך לולאה מחשבים שוב משהו שכבר חושב, זה סימן לבעיה.", do=show("r-1")),
    P("שומרים את התוצאה במשתנה: סכום רץ, מינימום עד עכשיו, או מקסימום עד עכשיו.", do=show("r-2")),
    P("ומעדכנים אותו בפעולה אחת בכל צעד. מעבר אחד, לינארי, ולפעמים בלי שום מערך.", do=show("r-3"),
      say="ומעדכנים אותו בפעולה אחת בכל צעד. מעבר אחד, אוֹ של אֶן, ולפעמים בלי שום מערך."),
    P("ובודקים את התנאי המדויק: גדול, או גדול-שווה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say="ובודקים את התנאי המדויק: גדול, או גדול או שווה. נתראה בשלב הבא."),
], stage='<div class="cc-stack">' + w_c.code("rc", RUN_SRC, size=34) + '</div>',
   panel=st.card("r-1", "trap", "⚠️ חישוב חוזר בתוך לולאה")
         + st.card("r-2", "rule", "🔑 משתנה שמסכם את מה שכבר ראינו")
         + st.card("r-3", "ex", f"מעבר אחד: {m('O(n)')}")
         + st.card("r-4", "ex", f"{m('>')} או {m('>=')}: לפי הנוסח"))

SCENES = [title, idea, ex1, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A04", "array_algos", "מעבר יחיד וסכום רץ", SCENES, bank={"22A-B-Q4": None})
