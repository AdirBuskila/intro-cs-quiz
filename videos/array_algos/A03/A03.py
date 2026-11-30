# -*- coding: utf-8 -*-
"""A03 · מערך ספירה — video script (build: tools/video/vid.py A03).

Source: courses/array_algos/C03.js (goal: count frequencies in a helper array in O(n) instead of a nested loop, and
use the parity of a frequency). Exam anchor: 19A-B-Q3a (how many distinct values of the range 0..n-1 appear in the
array; other values may appear too; O(n), a helper array allowed), an open question (bank key None) no guided quiz uses.
Its bonus part 19A-B-Q3b is solved in the A08 boss walkthrough, not here.
Avoided on purpose: every quiz item of the course. C03: {3,1,3,0,1,3} and cnt[3] (Q1), {1,1,5,0,1,1,0} and its odd
count (Q2, also the example of the boss item 19A-A-Q3a; palindromes are not mentioned), the count_distinct fill-in
(Q3: the exam solution here marks a `seen` array in one pass, with a range check, and is not the two-loop
count_distinct of the quiz), count_once (Q4), n = 50 naive count 2500 (Q6).
Worked examples (own): cnt of {2,0,2,1,2} over 0..3 = {1,1,3,0}; all_even on {3,1,1,3,0,0} (1) and {3,1,1,3,0,5} (0).
Every value comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

# ---------------------------------------------------------------- functions (verified)
CNT_SRC = """int cnt[4] = {0};
for (i = 0; i < n; i++)
    cnt[a[i]]++;"""
A1 = [2, 0, 2, 1, 2]
steps, c = [], [0, 0, 0, 0]
for v in A1:
    c[v] += 1
    steps.append(list(c))
assert c == [1, 1, 3, 0] and [s[2] for s in steps] == [1, 1, 2, 2, 3]
w_c.check("", "int a[5] = {2, 0, 2, 1, 2}; int n = 5, i, k; " + CNT_SRC.replace("\n", " ")
          + " for (k = 0; k < 4; k++) printf(\"%d\", cnt[k]);", "1130")
# cnt cell k shows its successive values 0, 1, 2, ...: variant j of cell k = value j
CV = [list(range(c[k] + 1)) for k in range(4)]
NAIVE = [len(A1) * 4]                        # one pass over a per value: 4 values x 5 cells
assert NAIVE == [20]

EVEN_SRC = """int all_even(int* a, int n)
{
    int i, ok = 1;
    int* cnt = (int*)calloc(n, sizeof(int));
    for (i = 0; i < n; i++)
        cnt[a[i]]++;
    for (i = 0; i < n; i++)
        if (cnt[i] % 2 == 1)
            ok = 0;
    free(cnt);
    return ok;
}"""


def all_even(a):
    cnt = [0] * len(a)
    for v in a:
        cnt[v] += 1
    return int(all(x % 2 == 0 for x in cnt)), cnt


A2, A3 = [3, 1, 1, 3, 0, 0], [3, 1, 1, 3, 0, 5]
assert all_even(A2) == (1, [2, 2, 0, 2, 0, 0]) and all_even(A3) == (0, [1, 2, 0, 2, 0, 1])
w_c.check(EVEN_SRC, "int a[6] = {3, 1, 1, 3, 0, 0}; int b[6] = {3, 1, 1, 3, 0, 5};"
          " printf(\"%d %d\", all_even(a, 6), all_even(b, 6));", "1 0")

# exam 19A-B-Q3a
Q = BANK["19A-B-Q3a"]
assert "{1,1,5,0,9999,123456,0}" in Q["question"] and "תחזיר `3`" in Q["question"] and "ניתן להשתמש במערך עזר" in Q["question"]
EX_SRC = """int count_in_range(int* a, int n)
{
    int i, count = 0;
    int* seen = (int*)calloc(n, sizeof(int));
    for (i = 0; i < n; i++)
        if (a[i] >= 0 && a[i] < n && !seen[a[i]]) {
            seen[a[i]] = 1;
            count++;
        }
    free(seen);
    return count;
}"""
XA = [1, 1, 5, 0, 9999, 123456, 0]


def cir(a):
    n, seen, count, log = len(a), [0] * len(a), 0, []
    for v in a:
        if 0 <= v < n and not seen[v]:
            seen[v] = 1
            count += 1
            log.append("new")
        else:
            log.append("skip" if not 0 <= v < n else "seen")
    return count, seen, log


XR = cir(XA)
assert XR == (3, [1, 1, 0, 0, 0, 1, 0], ["new", "seen", "new", "new", "skip", "skip", "seen"])
import random
rng = random.Random(3)
for _ in range(300):                                   # agrees with "the set of in-range values" on random arrays
    n = rng.randint(1, 12)
    a = [rng.choice([rng.randint(-3, n + 2), rng.randint(0, n - 1), 10 ** 5]) for _ in range(n)]
    assert cir(a)[0] == len({v for v in a if 0 <= v < n})
w_c.check(EX_SRC, "int a[7] = {1, 1, 5, 0, 9999, 123456, 0}; int b[3] = {7, -1, 3};"
          " printf(\"%d %d\", count_in_range(a, 7), count_in_range(b, 3));", "3 0")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את מערך הספירה: מערך עזר שסופר כמה פעמים הופיע כל ערך."),
    P("נראה איך הוא חוסך לולאה מקוננת, ואיך משתמשים בזוגיות של הספירה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">A03 · אלגוריתמי מערכים יעילים</div><h1>מערך ספירה</h1>'
         '<p>שכיחויות במערך עזר בזמן לינארי במקום בלולאה מקוננת, וזוגיות של שכיחות.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("נניח שרוצים לדעת כמה פעמים מופיע כל ערך במערך."),
    P("הדרך הנאיבית: לכל ערך, לעבור שוב על כל המערך ולספור. לולאה בתוך לולאה.", do=show("i-c1")),
    P(f"כשיש {m('n')} ערכים אפשריים, זה {m('n')} כפול {m('n')}: ריבועי.",
      say="כשיש אֶן ערכים אפשריים, זה אֶן כפול אֶן: אוֹ של אֶן בריבוע."),
    P("אבל אם הערכים הם מספרים שלמים **בתחום קטן וידוע**, אפשר הרבה יותר מהר.", do=show("i-c2")),
    P(f"פותחים מערך עזר {m('cnt')}, תא לכל ערך אפשרי, ומאפסים אותו.", do=show("i-code"),
      say="פותחים מערך עזר, נקרא לו קַאוּנְט, תא לכל ערך אפשרי, ומאפסים אותו."),
    P(f"ואז עוברים על הקלט **פעם אחת**. האיבר {m('a[i]')} משמש **כאינדקס** במערך הספירה.", do=show("ic-m2", "i-c3"),
      say="ואז עוברים על הקלט פעם אחת. האיבר אֵיי במקום אַיי משמש כאינדקס במערך הספירה."),
    P(f"התא {m('cnt[v]')} גדל באחת בכל פעם שהערך {m('v')} מופיע.", hold=0.5,
      say="התא של וִי במערך הספירה גדל באחת, בכל פעם שהערך וִי מופיע."),
], stage=f'<div id="i-code" class="h">{w_c.code("ic", CNT_SRC, size=34)}</div>',
   panel=st.card("i-c1", "trap", f"⚠️ נאיבי: לכל ערך, מעבר שלם: {m('O(n^2)')}")
         + st.card("i-c2", "rule", "🔑 תנאי: ערכים שלמים בתחום <b>קטן וידוע</b>")
         + st.card("i-c3", "rule", f"🔑 {m('cnt[a[i]]++')}: הערך הוא האינדקס"))

ex1_do = []
ex1 = Scene("ex1", "דוגמה: סופרים", [
    P(f"המערך: שתיים, אפס, שתיים, אחת, שתיים. כל הערכים בין אפס לשלוש, אז {m('cnt')} בגודל ארבע.",
      do=show("e1a", "e1c"), say="המערך: שתיים, אפס, שתיים, אחת, שתיים. כל הערכים בין אפס לשלוש, אז מערך הספירה בגודל ארבע."),
    P(f"{m('a[0]')} הוא שתיים, אז מגדילים את התא שתיים. הוא נהיה אחת.",
      do=show("e1a-h0", "e1c-h2", "e1c-v2-1") + hide("e1c-v2-0"),
      say="האיבר הראשון הוא שתיים, אז מגדילים את התא שתיים. הוא נהיה אחת."),
    P("האיבר הבא הוא אפס: התא אפס נהיה אחת.",
      do=hide("e1a-h0", "e1c-h2", "e1c-v0-0") + show("e1a-h1", "e1c-h0", "e1c-v0-1")),
    P("שוב שתיים: התא שתיים עולה לשתיים.",
      do=hide("e1a-h1", "e1c-h0", "e1c-v2-1") + show("e1a-h2", "e1c-h2", "e1c-v2-2")),
    P("אחר כך אחת, ובסוף עוד שתיים. התא שתיים מגיע לשלוש.",
      do=hide("e1a-h2", "e1c-v1-0", "e1c-v2-2") + show("e1a-h4", "e1c-v1-1", "e1c-v2-3")),
    P("והתא שלוש נשאר אפס: הערך שלוש לא מופיע בכלל.", do=hide("e1a-h4", "e1c-h2") + show("e1c-h3", "e1-c1")),
    P("מעבר אחד על חמישה איברים, ויש לנו את כל השכיחויות.", do=hide("e1c-h3") + show("e1-c2")),
    P(f"באופן כללי: מעבר על הקלט, ועוד מעבר על {m('cnt')} אם צריך. זה לינארי.", do=show("e1-c3"),
      say="באופן כללי: מעבר על הקלט, ועוד מעבר על מערך הספירה אם צריך. זה אוֹ של אֶן."),
    P("המחיר: זיכרון נוסף, תא לכל ערך אפשרי. לכן התחום חייב להיות קטן.", hold=0.5),
], stage='<div class="cc-stack">' + wa.arr("e1a", A1, size=40, hidden=True)
         + '<div class="hint">מערך הספירה</div>' + wa.arr("e1c", CV, size=40, hidden=True) + '</div>',
   panel=st.card("e1-c1", "ex", m("cnt = {1, 1, 3, 0}"))
         + st.card("e1-c2", "rule", "🔑 מעבר <b>אחד</b> על הקלט")
         + st.card("e1-c3", "ex", f"זמן {m('O(n)')}, זיכרון נוסף לפי התחום"))

ex2 = Scene("ex2", "זוגיות של שכיחות", [
    P("עכשיו שאלה על הזוגיות: האם **כל** ערך מופיע מספר זוגי של פעמים?", do=show("e2-code")),
    P("קודם בונים את מערך הספירה, בדיוק כמו קודם.", do=show("e2-m4", "e2-m5")),
    P(f"ואז עוברים על {m('cnt')}. אם יש תא אי-זוגי, השארית בחלוקה בשתיים היא אחת, והתשובה אפס.",
      do=hide("e2-m4", "e2-m5") + show("e2-m6", "e2-m7", "e2-m8"),
      say="ואז עוברים על מערך הספירה. אם יש תא אי-זוגי, השארית בחלוקה בשתיים היא אחת, והתשובה אפס."),
    P("על המערך הראשון: הערכים אפס, אחת ושלוש מופיעים פעמיים כל אחד. כולם זוגיים, מחזירים אחת.",
      do=hide("e2-m6", "e2-m7", "e2-m8") + show("e2a", "e2-c1")),
    P("ואפס פעמים זה גם זוגי. ערך שלא מופיע לא מקלקל.", hold=0.3),
    P("במערך השני החלפנו אפס אחד בחמש. עכשיו אפס מופיע פעם אחת, וגם חמש. מחזירים אפס.",
      do=show("e2b", "e2-c2")),
    P(f"ושימו לב ל-{m('calloc')}: היא מאפסת את התאים. עם {m('malloc')} הספירה מתחילה מזבל.",
      do=show("e2-m3", "e2-c3"), hold=0.5,
      say="ושימו לב לקַאלוֹק: היא מאפסת את התאים. עם מַאלוֹק, הספירה מתחילה מזבל."),
], stage='<div class="cc-stack">'
         f'<div id="e2-code" class="h">{w_c.code("e2", EVEN_SRC, size=23)}</div>'
         + '<div class="aa-row2">' + wa.arr("e2a", all_even(A2)[1], size=26, hidden=True)
         + wa.arr("e2b", all_even(A3)[1], size=26, hidden=True) + '</div></div>',
   panel=st.card("e2-c1", "ex", m("{3,1,1,3,0,0}") + ": כל השכיחויות זוגיות, 1")
         + st.card("e2-c2", "ex", m("{3,1,1,3,0,5}") + ": אפס וחמש פעם אחת, 0")
         + st.card("e2-c3", "trap", f"⚠️ {m('calloc')} מאפסת, {m('malloc')} לא"))

SEEN = [[0, 1], [0, 1], 0, 0, 0, [0, 1], 0]
exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: כמה ערכים **שונים** מהתחום אפס עד {m('n - 1')} מופיעים במערך? בסדר גודל לינארי.",
      do=show("xa"), say="שאלה ממבחן: כמה ערכים שונים מהתחום אפס עד אֶן פחות אחת מופיעים במערך? בסדר גודל לינארי."),
    P("ההבדל מהדוגמאות: כאן יש גם ערכים **מחוץ** לתחום, כמו תשע תשע תשע תשע.", do=show("xa-r4", "xa-r5")),
    P(f"אם נכתוב {m('cnt[a[i]]++')} בלי בדיקה, נכתוב מחוץ לגבולות מערך העזר. זו המלכודת.",
      do=show("x-c1"), say="אם נגדיל את התא של אֵיי במקום אַיי בלי בדיקה, נכתוב מחוץ לגבולות מערך העזר. זו המלכודת."),
    P(f"הפתרון: מערך עזר {m('seen')} בגודל {m('n')}, שמסמן אילו ערכים כבר ספרנו.",
      do=show("x-code", "xs"), say="הפתרון: מערך עזר, נקרא לו סִין, בגודל אֶן, שמסמן אילו ערכים כבר ספרנו."),
    P(f"התנאי: הערך בתחום, **וגם** עוד לא סומן. רק אז מסמנים ומגדילים את {m('count')}.", do=show("xc-m5"),
      say="התנאי: הערך בתחום, וגם עוד לא סומן. רק אז מסמנים ומגדילים את הקַאוּנְט."),
    P("אחת: חדש, מסמנים. עוד אחת: כבר מסומן, מדלגים.",
      do=show("xa-g0", "xs-v1-1", "xa-h1") + hide("xs-v1-0")),
    P("חמש: חדש. אפס: חדש. עד עכשיו שלושה.",
      do=hide("xa-h1", "xs-v5-0", "xs-v0-0") + show("xa-g2", "xa-g3", "xs-v5-1", "xs-v0-1")),
    P("שני המספרים הגדולים נכשלים בבדיקת התחום, והאפס האחרון כבר מסומן.", do=show("xa-h6")),
    P("התשובה: שלוש, בדיוק כמו בדוגמה של השאלה.", do=hide("xa-h6") + show("x-c2"), hold=0.3),
    P("שימו לב לסדר בתנאי: קודם בודקים תחום, ורק אחר כך ניגשים לתא. כך לא קוראים מחוץ למערך.",
      do=hide("xc-m5") + show("x-c3")),
    P("מעבר אחד על המערך, וכל צעד בזמן קבוע: לינארי. ולא לשכוח לשחרר את הזיכרון בסוף.", do=show("xc-m9"),
      hold=0.6, say="מעבר אחד על המערך, וכל צעד בזמן קבוע: אוֹ של אֶן. ולא לשכוח לשחרר את הזיכרון בסוף."),
], stage='<div class="cc-stack">'
         + wa.arr("xa", XA, size=26, cw=118, hidden=True)
         + f'<div id="x-code" class="h">{w_c.code("xc", EX_SRC, size=21)}</div>'
         + wa.arr("xs", SEEN, size=26, hidden=True) + '</div>',
   panel=w_c.stem(Q["id"], f"כמה ערכים שונים מהתחום {m('0..n-1')} מופיעים במערך? זמן {m('O(n)')}, מותר מערך עזר.")
         + st.card("x-c1", "trap", f"⚠️ {m('cnt[9999]')}: מחוץ לגבולות")
         + st.card("x-c2", "ex", m("1, 5, 0") + ": התשובה 3")
         + st.card("x-c3", "rule", "🔑 קודם בודקים תחום, אחר כך ניגשים לתא"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשהערכים שלמים ובתחום קטן וידוע, פותחים מערך ספירה מאופס.", do=show("r-1")),
    P("מעבר אחד על הקלט, והערך עצמו הוא האינדקס. זמן לינארי, במקום ריבועי.", do=show("r-2")),
    P("שאלות על זוגיות, או על כמה ערכים הופיעו, הן מעבר נוסף על מערך הספירה.", do=show("r-3")),
    P("וערכים מחוץ לתחום בודקים לפני שניגשים לתא. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", CNT_SRC, size=36) + '</div>',
   panel=st.card("r-1", "rule", "🔑 תחום קטן וידוע: מערך ספירה")
         + st.card("r-2", "ex", f"{m('cnt[a[i]]++')}: מעבר אחד, {m('O(n)')}")
         + st.card("r-3", "ex", f"זוגיות: {m('cnt[v] % 2')}")
         + st.card("r-4", "trap", "⚠️ בודקים תחום לפני הגישה"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A03", "array_algos", "מערך ספירה", SCENES, bank={"19A-B-Q3a": None})
