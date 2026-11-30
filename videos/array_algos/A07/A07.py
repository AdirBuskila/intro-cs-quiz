# -*- coding: utf-8 -*-
"""A07 · בוחרים שיטה לפי הדרישות — video script (build: tools/video/vid.py A07).

Source: courses/array_algos/C07.js (goal: read the requirements of a question and pick the technique, without hidden
loops). Exam anchor: 24A-B-Q4 (number_returns: the largest number of repeats of any value; the array may be changed;
O(n log n)), an open question (bank key None) no guided quiz uses.
Avoided on purpose: every quiz item of the course. C07: choosing two pointers for a pair sum in a sorted array (Q1),
the order of merge sort + one scan as a stand-alone question (Q2: the exam here states its required order itself),
is_sorted's bug (Q3), n-1 = 999 pointer steps (Q4), count_above with the hidden sum() and its fix (Q5, Q6: the hidden
loop here is a count() that depends on a[i], so it cannot be hoisted).
Worked example (own): "is there a repeated value?" under three requirement sets: values in 0..n-1 + helper array
-> counting array ({3,0,2,3,1}); a sorted array -> neighbours ({1,4,4,7,9}); neither -> sort first
({900,-12,75,900}); and the hidden-loop version with count() (n calls x n steps).
Every value comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

MS = """void merge_sort(int* x, int lo, int hi)
{ int p, q, t; for (p = lo + 1; p <= hi; p++) for (q = p; q > lo && x[q - 1] > x[q]; q--) { t = x[q]; x[q] = x[q - 1]; x[q - 1] = t; } }
"""

# ---------------------------------------------------------------- functions (verified)
CNT_SRC = """int* cnt = (int*)calloc(n, sizeof(int));
for (i = 0; i < n; i++)
    if (++cnt[a[i]] == 2)
        return 1;"""
NB_SRC = """for (i = 1; i < n; i++)
    if (a[i] == a[i - 1])
        return 1;"""
SORT_SRC = """merge_sort(a, 0, n - 1);
for (i = 1; i < n; i++)
    if (a[i] == a[i - 1])
        return 1;"""
HID_SRC = """for (i = 0; i < n; i++)
    if (count(a, n, a[i]) > 1)
        return 1;"""
COUNT_SRC = """int count(int* a, int n, int v)
{
    int i, c = 0;
    for (i = 0; i < n; i++)
        if (a[i] == v)
            c++;
    return c;
}"""


def wrap(body, extra=""):
    return extra + "int dup(int* a, int n)\n{\n    int i;\n" + body + "\n    return 0;\n}"


D1, D2, D3 = [3, 0, 2, 3, 1], [1, 4, 4, 7, 9], [900, -12, 75, 900]
assert len(set(D1)) < len(D1) and all(0 <= v < 5 for v in D1)
assert D2 == sorted(D2) and any(D2[i] == D2[i - 1] for i in range(1, 5))
assert sorted(D3) == [-12, 75, 900, 900]
for body, arrs in ((CNT_SRC, (D1, [0, 1, 2, 3, 4])), (NB_SRC, (D2, [1, 2, 3])), (SORT_SRC, (D3, [5, 1, 9]))):
    for a in arrs:
        got = w_c.check(wrap(body.replace("\n", "\n    ").join(["    ", ""]), MS),
                        f"int a[{len(a)}] = {{{', '.join(map(str, a))}}}; printf(\"%d\", dup(a, {len(a)}));",
                        str(int(len(set(a)) < len(a))))
HID_CNT = COUNT_SRC.replace("if (a[i] == v)", "if (++it && a[i] == v)")
w_c.check("int it = 0;\n" + HID_CNT + "\n" + wrap("    " + HID_SRC.replace("\n", "\n    ")),
          "int a[1000]; int k; for (k = 0; k < 1000; k++) a[k] = k; int r = dup(a, 1000); printf(\"%d %d\", r, it);",
          "0 1000000")

# exam 24A-B-Q4
Q = BANK["24A-B-Q4"]
XS = [1, 2, -3005, 2, 3, 1, -1000, 3, 7, -11, 2, 15, 2, 3, 90, 7, 2, 2, 1000]
assert "1, 2, -3005, 2, 3, 1, -1000, 3, 7, -11, 2, 15, 2, 3, 90, 7, 2, 2, 1000" in Q["question"]
assert "תחזיר `6`" in Q["question"] and "ניתן לשנות את המערך" in Q["question"] and "int number_returns(int* arr, int size);" in Q["question"]
EX_SRC = """int number_returns(int* arr, int size)
{
    int i, run = 1, best = 1;
    if (size == 0)
        return 0;
    merge_sort(arr, 0, size - 1);
    for (i = 1; i < size; i++) {
        if (arr[i] == arr[i - 1])
            run++;
        else
            run = 1;
        if (run > best)
            best = run;
    }
    return best;
}"""


def nr(a):
    if not a:
        return 0, []
    a = sorted(a)
    run = best = 1
    log = [(1, 1)]
    for i in range(1, len(a)):
        run = run + 1 if a[i] == a[i - 1] else 1
        best = max(best, run)
        log.append((run, best))
    return best, log


SX = sorted(XS)
assert nr(XS)[0] == 6 == max(XS.count(v) for v in XS)
assert SX == [-3005, -1000, -11, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 7, 7, 15, 90, 1000]
import random
rng = random.Random(7)
for _ in range(300):
    a = [rng.randint(-5, 5) for _ in range(rng.randint(0, 12))]
    assert nr(a)[0] == (max(a.count(v) for v in a) if a else 0)
w_c.check(MS + EX_SRC, "int a[19] = {" + ", ".join(map(str, XS)) + "}; int b[3] = {4, 4, 4}; int r1 = number_returns(a, 19);"
          " int r2 = number_returns(b, 3); int r3 = number_returns(b, 0); printf(\"%d %d %d\", r1, r2, r3);", "6 3 0")
if w_c.CC:                                  # the trap: no reset of run -> counts across different values
    bad = EX_SRC.replace("            run = 1;", "            ;")
    assert w_c.run(w_c.main_of(MS + bad, "int a[19] = {" + ", ".join(map(str, XS)) + "}; printf(\"%d\", number_returns(a, 19));")) != "6"
NL = nr(XS)[1]
assert [NL[k][0] for k in range(3, 11)] == [1, 2, 1, 2, 3, 4, 5, 6] and NL[-1][1] == 6

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקרוא את הדרישות של שאלה, ולבחור לפיהן את השיטה."),
    P("נפתור את אותה משימה שלוש פעמים, ונראה גם לולאה שמתחבאת בתוך קריאה לפונקציה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">A07 · אלגוריתמי מערכים יעילים</div><h1>בוחרים שיטה לפי הדרישות</h1>'
         '<p>לקרוא את הדרישות ולבחור טכניקה מתאימה, בלי לולאות חבויות.</p>', layout="title")

ex1 = Scene("ex1", "משימה אחת, שלוש דרישות", [
    P("המשימה: האם יש במערך ערך שמופיע פעמיים? התשובה תלויה במה שהשאלה מרשה.", do=show("t1")),
    P(f"גרסה ראשונה: הערכים בין אפס ל-{m('n - 1')}, ומותר מערך עזר. זה מערך ספירה.",
      do=show("d1", "c1"), say="גרסה ראשונה: הערכים בין אפס לאֶן פחות אחת, ומותר מערך עזר. זה מערך ספירה."),
    P("כשתא מגיע לשתיים, מצאנו כפילות. כאן שלוש מופיע פעמיים. מעבר אחד: לינארי.", do=show("d1-g0", "d1-g3", "t1-r0"),
      say="כשתא מגיע לשתיים, מצאנו כפילות. כאן שלוש מופיע פעמיים. מעבר אחד: אוֹ של אֶן."),
    P("גרסה שנייה: המערך **ממוין**, ואסור מערך עזר. אז ערכים שווים יושבים צמודים.",
      do=hide("d1", "c1") + show("d2", "c2")),
    P("מספיק להשוות כל איבר לשכן שלו. ארבע ליד ארבע. שוב מעבר אחד.", do=show("d2-g1", "d2-g2", "t1-r1")),
    P("גרסה שלישית: לא ממוין, והערכים גדולים, כמו תשע מאות. מערך ספירה דורש תא לכל ערך אפשרי, וזה לא אפשרי.",
      do=hide("d2", "c2") + show("d3")),
    P("אבל אם מותר לשנות את המערך, ממיינים קודם, ואז משווים שכנים. מיון עולה <code>n log n</code>.",
      do=show("c3", "t1-r2"), say="אבל אם מותר לשנות את המערך, ממיינים קודם, ואז משווים שכנים. מיון עולה אֶן לוֹג אֶן."),
    P("שימו לב: אותה משימה, שלושה פתרונות. מה שקבע הוא **הדרישות**, לא המשימה.", hold=0.5),
], stage='<div class="swap" style="--swap-h:330px">'
         + '<div>' + wa.arr("d1", D1, size=30, hidden=True) + f'<div id="c1" class="h">{w_c.code("c1c", CNT_SRC, size=22)}</div></div>'
         + '<div>' + wa.arr("d2", D2, size=30, hidden=True) + f'<div id="c2" class="h">{w_c.code("c2c", NB_SRC, size=22)}</div></div>'
         + '<div>' + wa.arr("d3", D3, size=30, cw=96, hidden=True) + f'<div id="c3" class="h">{w_c.code("c3c", SORT_SRC, size=22)}</div></div>'
         + '</div>',
   panel=wa.tab("t1", ["דרישות", "שיטה", "זמן"],
                [["תחום קטן, מותר עזר", "מערך ספירה", "<code>O(n)</code>"],
                 ["ממוין, בלי עזר", "השוואת שכנים", "<code>O(n)</code>"],
                 ["לא ממוין, מותר לשנות", "מיון ואז שכנים", "<code>O(n log n)</code>"]], size=25, raw=True))

ex2 = Scene("ex2", "לולאה חבויה", [
    P(f"ועוד פתרון, שנראה תמים: לכל איבר, קוראים ל-{m('count')} ובודקים אם הוא מופיע יותר מפעם אחת.",
      do=show("h1"), say="ועוד פתרון, שנראה תמים: לכל איבר, קוראים לפונקציה קַאוּנְט ובודקים אם הוא מופיע יותר מפעם אחת."),
    P("רואים לולאה אחת, ואומרים: לינארי. אבל מה יש בתוך הפונקציה?", do=show("h1-m1"),
      say="רואים לולאה אחת, ואומרים: אוֹ של אֶן. אבל מה יש בתוך הפונקציה?"),
    P(f"בתוכה עוד לולאה, על כל המערך. אז {m('n')} קריאות, כל אחת {m('n')} צעדים.", do=show("h2", "h2-m3"),
      say="בתוכה עוד לולאה, על כל המערך. אז אֶן קריאות, כל אחת אֶן צעדים."),
    P("בהרצה על אלף איברים בלי כפילות: מיליון השוואות. זה ריבועי.", do=show("h-c1"),
      say="בהרצה על אלף איברים בלי כפילות: מיליון השוואות. זה אוֹ של אֶן בריבוע."),
    P("קריאה לפונקציה בתוך לולאה עולה כמו הלולאה שבתוכה. תמיד בודקים מה הפונקציה עושה.", do=show("h-c2"), hold=0.5),
], stage='<div class="cc-stack">' + f'<div id="h1" class="h">{w_c.code("h1", HID_SRC, size=26)}</div>'
         + f'<div id="h2" class="h">{w_c.code("h2", COUNT_SRC, size=24)}</div></div>',
   panel=st.card("h-c1", "trap", f"⚠️ {m('n')} קריאות × {m('n')} צעדים: {m('O(n^2)')}")
         + st.card("h-c2", "rule", "🔑 קריאה בתוך לולאה: סופרים גם את מה שבפנים"))

RUNV = [[1], [1, 2]]
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מה מספר החזרות הגדול ביותר של ערך כלשהו במערך? בדוגמה, שתיים מופיע שש פעמים.", do=show("xs0")),
    P("נקרא את הדרישות. סדר גודל <code>n log n</code>, ומותר לשנות את המערך.", do=show("x-c1"),
      say="נקרא את הדרישות. סדר גודל אֶן לוֹג אֶן, ומותר לשנות את המערך."),
    P("ואין תחום קטן: יש כאן מינוס שלושת אלפים וחמש, ואלף. אז מערך ספירה לא בא בחשבון.", do=show("x-c2")),
    P("<code>n log n</code> ומותר לשנות: ממיינים. אחרי המיון, כל המופעים של אותו ערך צמודים.",
      do=hide("xs0") + show("xs", "x-code", "xc-m5"), say="אֶן לוֹג אֶן ומותר לשנות: ממיינים. אחרי המיון, כל המופעים של אותו ערך צמודים."),
    P(f"עכשיו סופרים רצפים. ערך ששווה לקודם מאריך את {m('run')}. ערך חדש מתחיל רצף חדש, מאחת.",
      do=hide("xc-m5") + show("xc-m7", "xc-m8", "xc-m9", "xc-m10"),
      say="עכשיו סופרים רצפים. ערך ששווה לקודם מאריך את הרצף. ערך חדש מתחיל רצף חדש, מאחת."),
    P(f"ו-{m('best')} שומר את הרצף הארוך ביותר שראינו. כמו מקסימום רץ.", do=hide("xc-m7", "xc-m8", "xc-m9", "xc-m10") + show("xc-m11", "xc-m12"),
      say="ובֶּסְט שומר את הרצף הארוך ביותר שראינו. כמו מקסימום רץ."),
    P("הרצף של אחת באורך שתיים. ואז שש שתיים ברצף: שיא של שש. השלושה והשבעה קצרים יותר.",
      do=hide("xc-m11", "xc-m12") + show("xs-g3", "xs-g4", *[f"xs-g{k}" for k in range(5, 11)], "x-c3")),
    P("המלכודת: לשכוח לאפס את הרצף כשהערך מתחלף. אז רצפים של ערכים שונים מתחברים, והתשובה גדלה.",
      do=show("xc-x10", "x-c4")),
    P("ומקרה קצה: מערך ריק מחזיר אפס, לפני שניגשים לתא כלשהו.", do=hide("xc-x10") + show("xc-m3", "xc-m4")),
    P("הזמן: מיון <code>n log n</code>, ועוד סריקה אחת. סך הכול <code>n log n</code>, כמו שנדרש.", do=hide("xc-m3", "xc-m4"), hold=0.6,
      say="הזמן: מיון אֶן לוֹג אֶן, ועוד סריקה אחת. סך הכול אֶן לוֹג אֶן, כמו שנדרש."),
], stage='<div class="cc-stack">'
         + f'<div id="xs0" class="h">' + wa.arr("xa1", XS[:10], size=20, cw=72, idx=False) + wa.arr("xa2", XS[10:], size=20, cw=72, idx=False) + '</div>'
         + f'<div id="xs" class="h">' + wa.arr("xs", SX, size=15, cw=46, idx=False) + '</div>'
         + f'<div id="x-code" class="h">{w_c.code("xc", EX_SRC, size=19)}</div></div>',
   panel=w_c.stem(Q["id"], f"{m('number_returns')}: מספר החזרות הגדול ביותר של ערך במערך. "
                           f"מותר לשנות את המערך, זמן {m('O(n log n)')}.")
         + st.card("x-c1", "rule", f"🔑 {m('n log n')} + מותר לשנות: למיין")
         + st.card("x-c2", "trap", "⚠️ ערכים ללא גבול: אין מערך ספירה")
         + st.card("x-c3", "ex", "התשובה: " + m("6"))
         + st.card("x-c4", "trap", f"⚠️ בלי {m('run = 1')} הרצפים מתחברים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לפני שכותבים קוד, קוראים את הדרישות: סדר גודל, מערך עזר, מערך ממוין, ותחום הערכים.", do=show("r-1")),
    P("תחום קטן ומותר עזר: מערך ספירה. ממוין: שכנים או שני מצביעים. אחרת, אם מותר: ממיינים.", do=show("r-2")),
    P("קריאה לפונקציה בתוך לולאה היא לפעמים לולאה בתוך לולאה.", do=show("r-3")),
    P("ובודקים מקרי קצה: מערך ריק, וכל האיברים שווים. נתראה בשלב הבוס.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + wa.tab("rt", ["דרישות", "שיטה", "זמן"],
                                           [["תחום קטן, מותר עזר", "מערך ספירה", "<code>O(n)</code>"],
                                            ["ממוין", "שכנים / שני מצביעים", "<code>O(n)</code>"],
                                            ["מותר לשנות", "מיון ואז סריקה", "<code>O(n log n)</code>"]],
                                           size=28, hidden=False, raw=True) + '</div>',
   panel=st.card("r-1", "rule", "🔑 קודם הדרישות, אחר כך השיטה")
         + st.card("r-2", "ex", "ספירה / שכנים / מיון")
         + st.card("r-3", "trap", "⚠️ לולאה חבויה בתוך פונקציה")
         + st.card("r-4", "ex", "מקרי קצה: ריק, כולם שווים"))

SCENES = [title, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A07", "array_algos", "בוחרים שיטה לפי הדרישות", SCENES, bank={"24A-B-Q4": None})
