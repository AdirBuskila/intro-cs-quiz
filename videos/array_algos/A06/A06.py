# -*- coding: utf-8 -*-
"""A06 · שני מערכים ממוינים ומערך עם זוגות — video script (build: tools/video/vid.py A06).

Source: courses/array_algos/C06.js (goal: scan two sorted arrays in one pass, O(m+n), and rearrange in place with
swaps, no helper array). Exam anchor: 20A-A-Q3a (complete partition_B: move the elements of the sorted B that are
common with the sorted A to the front of B, with swap), an open question (bank key None) no guided quiz uses.
Its part b, 20A-A-Q3b (the order of partition_B), is in the A08 boss quiz: the video never states the order of
partition_B.
Avoided on purpose: every quiz item of the course. C06: common() with its arrays, its bug line and its line order
(Q1, Q3, Q4: common is not shown), the opposite-direction case (Q5, also the boss item 19A-A-Q4), the sortpairs swap
(Q6, boss item 23A-A-Q1). The order O(m+n) is taught on the own function count_missing.
Worked examples (own): count_missing({2,5,9,14}, {1,2,3,9,10,12}) = 2 (one inside the loop, one left over after it);
evens_first({7,4,1,8,6,3}) -> {4,8,6,7,1,3} with swap(a + (++last), a + i).
Every value comes from a Python mirror and, where clang exists, from running the exact code on screen (w_c.check).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_array_algos as wa

SWAP = "void swap(int* p, int* q) { int t = *p; *p = *q; *q = t; }\n"

# ---------------------------------------------------------------- functions (verified)
MISS_SRC = """int count_missing(int* a, int m, int* b, int n)
{
    int i = 0, j = 0, c = 0;
    while (i < m && j < n) {
        if (a[i] == b[j]) { i++; j++; }
        else if (a[i] < b[j]) { c++; i++; }
        else j++;
    }
    return c + (m - i);
}"""


def missing(a, b):
    i = j = c = 0
    log = []
    while i < len(a) and j < len(b):
        log.append((i, j))
        if a[i] == b[j]:
            i += 1
            j += 1
        elif a[i] < b[j]:
            c += 1
            i += 1
        else:
            j += 1
    return c + len(a) - i, c, i, log


MA, MB = [2, 5, 9, 14], [1, 2, 3, 9, 10, 12]
R, CIN, IEND, LOG = missing(MA, MB)
assert (R, CIN, IEND) == (2, 1, 3) and LOG == [(0, 0), (0, 1), (1, 2), (1, 3), (2, 3), (3, 4), (3, 5)]
assert len(LOG) <= len(MA) + len(MB)
import random
rng = random.Random(6)
for _ in range(500):
    a = sorted(rng.sample(range(30), rng.randint(0, 8)))
    b = sorted(rng.sample(range(30), rng.randint(0, 8)))
    r, _, _, lg = missing(a, b)
    assert r == len(set(a) - set(b)) and len(lg) <= len(a) + len(b)
w_c.check(MISS_SRC, "int a[4] = {2, 5, 9, 14}; int b[6] = {1, 2, 3, 9, 10, 12}; printf(\"%d\", count_missing(a, 4, b, 6));", "2")
if w_c.CC:                                           # the trap: without the leftover the answer is 1
    assert w_c.run(w_c.main_of(MISS_SRC.replace("c + (m - i)", "c"),
                               "int a[4] = {2, 5, 9, 14}; int b[6] = {1, 2, 3, 9, 10, 12}; printf(\"%d\", count_missing(a, 4, b, 6));")) == "1"

EV_SRC = """void evens_first(int* a, int n)
{
    int i, last = -1;
    for (i = 0; i < n; i++)
        if (a[i] % 2 == 0)
            swap(a + (++last), a + i);
}"""


def evens(a):
    a, last, states = list(a), -1, []
    for i in range(len(a)):
        if a[i] % 2 == 0:
            last += 1
            a[last], a[i] = a[i], a[last]
            states.append((i, last, list(a)))
    return a, states


EA = [7, 4, 1, 8, 6, 3]
ER, ES = evens(EA)
assert ER == [4, 8, 6, 7, 1, 3]
assert ES == [(1, 0, [4, 7, 1, 8, 6, 3]), (3, 1, [4, 8, 1, 7, 6, 3]), (4, 2, [4, 8, 6, 7, 1, 3])]
for _ in range(300):
    a = [rng.randint(0, 20) for _ in range(rng.randint(0, 9))]
    r = evens(a)[0]
    k = sum(1 for x in a if x % 2 == 0)
    assert sorted(r) == sorted(a) and all(x % 2 == 0 for x in r[:k]) and all(x % 2 for x in r[k:])
w_c.check(SWAP + EV_SRC, "int a[6] = {7, 4, 1, 8, 6, 3}; int i; evens_first(a, 6); for (i = 0; i < 6; i++) printf(\"%d \", a[i]);",
          "4 8 6 7 1 3 ")

# exam 20A-A-Q3a (official completion)
Q = BANK["20A-A-Q3a"]
assert "A={ -1, 0, 5, 6, 8, 8, 10 }" in Q["question"] and "B={5,8,10,7,-2,5,11,12}" in Q["question"]
EX_SRC = """void partition_B(int* A, int n, int* B, int m)
{
    int i = 0, k = 0, last = -1;
    while (i < m && k < n) {
        if (B[i] == A[k]) {
            swap(B + (++last), B + (i++));
            k++;
        }
        else if (B[i] > A[k])
            k++;
        else
            i++;
    }
}"""
XA, XB = [-1, 0, 5, 6, 8, 8, 10], [-2, 5, 5, 7, 8, 10, 11, 12]


def part(A, B):
    B, i, k, last, states = list(B), 0, 0, -1, []
    while i < len(B) and k < len(A):
        if B[i] == A[k]:
            last += 1
            B[last], B[i] = B[i], B[last]
            states.append(list(B))
            i += 1
            k += 1
        elif B[i] > A[k]:
            k += 1
        else:
            i += 1
    return B, states


XR, XS = part(XA, XB)
assert XR == [5, 8, 10, 7, -2, 5, 11, 12]
assert XS == [[5, -2, 5, 7, 8, 10, 11, 12], [5, 8, 5, 7, -2, 10, 11, 12], [5, 8, 10, 7, -2, 5, 11, 12]]
for _ in range(300):
    A = sorted(rng.randint(-5, 10) for _ in range(rng.randint(0, 7)))
    B = sorted(rng.randint(-5, 10) for _ in range(rng.randint(0, 7)))
    r, _ = part(A, B)
    common = sum(1 for v in sorted(set(A) & set(B)) for _ in range(min(A.count(v), B.count(v))))
    assert sorted(r) == sorted(B) and all(v in A for v in r[:common])
w_c.check(SWAP + EX_SRC, "int A[7] = {-1, 0, 5, 6, 8, 8, 10}; int B[8] = {-2, 5, 5, 7, 8, 10, 11, 12}; int i;"
          " partition_B(A, 7, B, 8); for (i = 0; i < 8; i++) printf(\"%d \", B[i]);", "5 8 10 7 -2 5 11 12 ")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על שני מערכים ממוינים במקביל, עם מצביע בכל אחד."),
    P("ונלמד לסדר איברים בתוך המערך עצמו, בעזרת החלפות, בלי מערך עזר."),
    P("ובסוף נשלים קוד של שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">A06 · אלגוריתמי מערכים יעילים</div><h1>שני מערכים ממוינים ומערך עם זוגות</h1>'
         '<p>מעבר אחד על שני מערכים ממוינים, וסידור במקום בעזרת החלפות.</p>', layout="title")

ex1 = Scene("ex1", "מצביע בכל מערך", [
    P(f"שני מערכים ממוינים. כמה ערכים של {m('a')} **לא** מופיעים ב-{m('b')}?", do=show("ma", "mb"),
      say="שני מערכים ממוינים. כמה ערכים של המערך הראשון לא מופיעים בשני?"),
    P(f"לולאה מקוננת הייתה משווה כל איבר לכל איבר: {m('m')} כפול {m('n')}. אבל הם ממוינים.", do=show("m-c1"),
      say="לולאה מקוננת הייתה משווה כל איבר לכל איבר: אֶם כפול אֶן. אבל הם ממוינים."),
    P(f"שמים מצביע בכל מערך, ומשווים. שתיים גדול מאחת, אז מקדמים את {m('j')}.",
      do=show("ma-i0", "mb-j0", "mc", "mc-m6"), say="שמים מצביע בכל מערך, ומשווים. שתיים גדול מאחת, אז מקדמים את גֵ'יי."),
    P("אחת קטנה מכל מה שנשאר בראשון, אז אין לה מה לחפש שם.", do=show("mb-r0")),
    P("שתיים שווה לשתיים: הערך קיים בשני. מקדמים את שניהם.",
      do=hide("mb-j0", "mc-m6") + show("mb-j1", "mc-m4", "ma-g0", "mb-g1")),
    P(f"חמש מול שלוש: מקדמים את {m('j')}. חמש מול תשע: חמש קטן, ולכן הוא לא יופיע בהמשך. סופרים אותו.",
      do=hide("ma-i0", "mb-j1", "mc-m4") + show("ma-i1", "mb-j3", "mb-r2", "mc-m5", "ma-r1"),
      say="חמש מול שלוש: מקדמים את גֵ'יי. חמש מול תשע: חמש קטן, ולכן הוא לא יופיע בהמשך. סופרים אותו."),
    P("תשע שווה לתשע. ארבע עשרה גדול מעשר ומשתים עשרה, ואז השני נגמר.",
      do=hide("ma-i1", "mb-j3", "mc-m5") + show("ma-g2", "mb-g3", "mb-r4", "mb-r5", "ma-i3")),
    P(f"הלולאה נעצרת, ו-{m('c')} שווה רק אחת. אבל ארבע עשרה עוד לא נספר!", do=show("mc-x8", "m-c2"),
      say="הלולאה נעצרת, והמונה שווה רק אחת. אבל ארבע עשרה עוד לא נספר!"),
    P(f"כל מה שנשאר בראשון חסר בשני. לכן מוסיפים {m('m - i')}. התשובה: שתיים.", do=hide("mc-x8") + show("mc-m8", "ma-r3"),
      say="כל מה שנשאר בראשון חסר בשני. לכן מוסיפים אֶם פחות אַיי. התשובה: שתיים."),
    P(f"והזמן: בכל איטרציה לפחות מצביע אחד מתקדם, ואף אחד לא חוזר. לכל היותר {m('m + n')} איטרציות.",
      do=show("m-c3"), hold=0.5, say="והזמן: בכל איטרציה לפחות מצביע אחד מתקדם, ואף אחד לא חוזר. לכל היותר אֶם ועוד אֶן איטרציות."),
], stage='<div class="cc-stack">'
         + wa.arr("ma", MA, ptrs=[("i", "top")], size=28, hidden=True)
         + wa.arr("mb", MB, ptrs=[("j", "bot")], size=28, hidden=True)
         + f'<div id="mc" class="h">{w_c.code("mc", MISS_SRC, size=20)}</div></div>',
   panel=st.card("m-c1", "trap", f"⚠️ מקונן: {m('m · n')} השוואות")
         + st.card("m-c2", "trap", "⚠️ אחרי הלולאה נשארו איברים!")
         + st.card("m-c3", "rule", f"🔑 מצביעים שרק מתקדמים: {m('O(m + n)')}"))

ROWS = [EA] + [s[2] for s in ES]
ex2 = Scene("ex2", "סידור במקום", [
    P("עכשיו מערך אחד, ורוצים את הזוגיים לפני האי-זוגיים. בלי מערך עזר.", do=show("ec", "ev0")),
    P(f"המשתנה {m('last')} מסמן את סוף הבלוק של הזוגיים. בהתחלה הבלוק ריק: מינוס אחת.", do=show("ec-m2"),
      say="המשתנה לַאסְט מסמן את סוף הבלוק של הזוגיים. בהתחלה הבלוק ריק: מינוס אחת."),
    P(f"כשמוצאים זוגי, מגדילים את {m('last')}, ומחליפים את הזוגי לתוך הבלוק.", do=hide("ec-m2") + show("ec-m5"),
      say="כשמוצאים זוגי, מגדילים את לַאסְט, ומחליפים את הזוגי לתוך הבלוק."),
    P("ארבע: מחליפים עם התא הראשון.", do=show("ev1")),
    P("שמונה: מחליפים עם התא השני. ושש: עם התא השלישי.", do=show("ev2", "ev3")),
    P("שלוש החלפות, וכל החלפה בזמן קבוע. מעבר אחד, וזיכרון נוסף קבוע.", do=hide("ec-m5") + show("e2-c1")),
    P(f"שימו לב ל-{m('++last')} לפני ההחלפה: קודם מזיזים את הגבול, ואז מחליפים. אחרת דורסים זוגי שכבר בבלוק.",
      do=show("e2-c2"), hold=0.5, say="שימו לב לפלוס פלוס לַאסְט לפני ההחלפה: קודם מזיזים את הגבול, ואז מחליפים. אחרת דורסים זוגי שכבר בבלוק."),
], stage='<div class="cc-stack">' + f'<div id="ec" class="h">{w_c.code("ec", EV_SRC, size=22)}</div>'
         + "".join(wa.arr(f"ev{r}", row, size=26, idx=False, hidden=True) for r, row in enumerate(ROWS)) + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 {m('swap')} במקום: זמן {m('O(n)')}, זיכרון {m('O(1)')}")
         + st.card("e2-c2", "trap", f"⚠️ {m('++last')} לפני ההחלפה"))

BROWS = [XB] + XS
exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: שני מערכים ממוינים. מסדרים את {m('B')} כך שהאיברים המשותפים עם {m('A')} יהיו בהתחלה.",
      do=show("xA", "xb0"), say="שאלה ממבחן: שני מערכים ממוינים. מסדרים את בִּי כך שהאיברים המשותפים עם אֵיי יהיו בהתחלה."),
    P("צריך להשלים את הקוד. משלבים את שני הרעיונות: מצביע בכל מערך, ובלוק בתחילת המערך.", do=show("xcode")),
    P(f"תנאי הלולאה: {m('i < m && k < n')}. ממשיכים רק כל עוד **שני** המערכים לא נגמרו.", do=show("xc-m3"),
      say="תנאי הלולאה: אַיי קטן מאֶם, וגם קֵיי קטן מאֶן. ממשיכים רק כל עוד שני המערכים לא נגמרו."),
    P(f"עם {m('||')}, הלולאה הייתה ממשיכה אחרי שמערך נגמר, וקוראת מחוץ לגבולות.", do=show("x-c1"),
      say="עם או במקום וגם, הלולאה הייתה ממשיכה אחרי שמערך נגמר, וקוראת מחוץ לגבולות."),
    P(f"שוויון: האיבר משותף. מעבירים אותו לבלוק עם {m('swap')}, בדיוק כמו בזוגיים, ומקדמים את שני המצביעים.",
      do=hide("xc-m3") + show("xc-m4", "xc-m5", "xc-m6"),
      say="שוויון: האיבר משותף. מעבירים אותו לבלוק עם סְוָוּאפּ, בדיוק כמו בזוגיים, ומקדמים את שני המצביעים."),
    P(f"אחרת מקדמים את המצביע של הקטן. אם {m('B[i]')} גדול, מקדמים את {m('k')}. ואם קטן, את {m('i')}.",
      do=hide("xc-m4", "xc-m5", "xc-m6") + show("xc-m8", "xc-m9", "xc-m10", "xc-m11"),
      say="אחרת מקדמים את המצביע של הקטן. אם האיבר של בִּי גדול, מקדמים את קֵיי. ואם קטן, את אַיי."),
    P("בדוגמה: חמש נמצא, ועובר לתא הראשון.", do=hide("xc-m8", "xc-m9", "xc-m10", "xc-m11") + show("xb1")),
    P("החמש השני כבר לא מוצא חמש נוסף באֵיי, ונשאר בסוף. אחר כך שמונה, ואחריו עשר.", do=show("xb2", "xb3"),
      say="החמש השני כבר לא מוצא חמש נוסף במערך אֵיי, ונשאר בסוף. אחר כך שמונה, ואחריו עשר."),
    P("התוצאה: חמש, שמונה, עשר בהתחלה, בדיוק כמו בשאלה. ובלי מערך עזר.", do=show("x-c2"), hold=0.3),
    P("המלכודת: לקדם את המצביע הלא נכון. תמיד מקדמים את הקטן, כי לו כבר אין בן זוג בצד השני.",
      do=show("x-c3"), hold=0.6),
], stage='<div class="cc-stack">' + wa.arr("xA", XA, size=24, idx=False, hidden=True)
         + f'<div id="xcode" class="h">{w_c.code("xc", EX_SRC, size=19)}</div>'
         + "".join(wa.arr(f"xb{r}", row, size=22, idx=False, hidden=True) for r, row in enumerate(BROWS)) + '</div>',
   panel=w_c.stem(Q["id"], f"השלימו: {m('B')} מסודר כך שהמשותפים עם {m('A')} בהתחלה. אפשר להיעזר ב-{m('swap')}.")
         + st.card("x-c1", "trap", f"⚠️ {m('||')} במקום {m('&&')}: חריגה מהגבולות")
         + st.card("x-c2", "ex", m("{5,8,10,7,-2,5,11,12}"))
         + st.card("x-c3", "rule", "🔑 מקדמים את המצביע של הקטן"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שני מערכים ממוינים סורקים במקביל, מצביע בכל אחד.", do=show("r-1")),
    P(f"משווים, ומקדמים את המצביע של הקטן. אף מצביע לא חוזר, ולכן {m('m + n')} צעדים לכל היותר.", do=show("r-2"),
      say="משווים, ומקדמים את המצביע של הקטן. אף מצביע לא חוזר, ולכן אֶם ועוד אֶן צעדים לכל היותר."),
    P("ואחרי הלולאה בודקים מה נשאר באחד המערכים.", do=show("r-3")),
    P(f"וסידור בלי מערך עזר: בלוק בתחילת המערך, {m('last')}, והחלפות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say="וסידור בלי מערך עזר: בלוק בתחילת המערך, לַאסְט, והחלפות. נתראה בשלב הבא."),
], stage='<div class="cc-stack">' + w_c.code("rc", EV_SRC, size=28) + '</div>',
   panel=st.card("r-1", "rule", "🔑 מצביע בכל מערך ממוין")
         + st.card("r-2", "ex", f"מקדמים את הקטן: {m('O(m + n)')}")
         + st.card("r-3", "trap", "⚠️ מה נשאר אחרי הלולאה?")
         + st.card("r-4", "ex", f"{m('swap(a + (++last), a + i)')}"))

SCENES = [title, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("A06", "array_algos", "שני מערכים ממוינים ומערך עם זוגות", SCENES, bank={"20A-A-Q3a": None})
