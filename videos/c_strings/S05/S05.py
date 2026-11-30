# -*- coding: utf-8 -*-
"""S05 · שני אינדקסים: פלינדרום והיפוך — video script (build: tools/video/vid.py S05).

Source: courses/c_strings/C05.js (goal: walk a string from both ends; palindrome and in-place reverse).
Exam part: an original question "בסגנון מבחן" (bank={}): a palindrome check that ignores spaces, written with i / j
that skip spaces; traced on "nurses run" (1), with the trap of comparing without skipping (s[3] 's' vs s[6] ' ').
Avoided on purpose (C05 quiz): "abcde" and its swap count (Q1; the plan's "abcde" example was replaced by "planet"),
the full isPal function and its order / j = strlen bug (Q2, Q3: only the two-index skeleton is shown), the swap
without a temp on "abcd" (Q4), isPal on "abba" / "abca" / "a" / "" (Q5), reversing into t with s[n - 1 - i] (Q6).
Worked examples (own): "level" with i, j: pairs (0,4) and (1,3) equal, then i == j == 2 stops -> palindrome;
in-place reverse of "planet" with a temp: (0,5), (1,4), (2,3) -> "tenalp", 3 swaps.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"                                  # the terminator cell (no backslash inside f-strings)

NUL = m("'\\0'")
SAY_NUL = "בֶּקְסְלֶש אפס"
D = chr(34)

SKEL_SRC = """int i = 0, j = (int)strlen(s) - 1;
while (i < j) {
    // work with s[i] and s[j]
    i++;
    j--;
}"""

# ---------------------------------------------------------------- ex1: "level"
W1 = "level"
pairs1 = []
i, j = 0, len(W1) - 1
while i < j:
    pairs1.append((i, j, W1[i] == W1[j]))
    i, j = i + 1, j - 1
assert pairs1 == [(0, 4, True), (1, 3, True)] and (i, j) == (2, 2) and W1 == W1[::-1]

# ---------------------------------------------------------------- ex2: reverse "planet"
W2 = "planet"
REV_SRC = """int i = 0, j = (int)strlen(s) - 1;
while (i < j) {
    char t = s[i];
    s[i] = s[j];
    s[j] = t;
    i++; j--;
}"""
arr = list(W2)
swaps = []
i, j = 0, len(arr) - 1
while i < j:
    arr[i], arr[j] = arr[j], arr[i]
    swaps.append((i, j))
    i, j = i + 1, j - 1
assert "".join(arr) == "tenalp" and swaps == [(0, 5), (1, 4), (2, 3)]
w_c.check("", 'char s[] = "planet"; ' + REV_SRC + ' printf("%s", s);', "tenalp")
R = [[W2[k], W2[len(W2) - 1 - k]] for k in range(len(W2))]

# ---------------------------------------------------------------- exam (original)
X_SRC = """int isPalSp(char *s) {
    int i = 0, j = (int)strlen(s) - 1;
    while (i < j) {
        if (s[i] == ' ') { i++; continue; }
        if (s[j] == ' ') { j--; continue; }
        if (s[i] != s[j]) return 0;
        i++; j--;
    }
    return 1;
}"""


def pal_sp(s, skip=True):
    i, j, log = 0, len(s) - 1, []
    while i < j:
        if skip and s[i] == " ":
            i += 1
            continue
        if skip and s[j] == " ":
            log.append(("skip", j))
            j -= 1
            continue
        log.append((i, j))
        if s[i] != s[j]:
            return 0, log
        i, j = i + 1, j - 1
    return 1, log


XW = "nurses run"
r, log = pal_sp(XW)
assert r == 1 and log == [(0, 9), (1, 8), (2, 7), ("skip", 6), (3, 5)]
rb, logb = pal_sp(XW, skip=False)
assert rb == 0 and logb[-1] == (3, 6) and XW[3] == "s" and XW[6] == " "
assert pal_sp("never odd or even")[0] == 1 and pal_sp("ab c")[0] == 0
w_c.check(X_SRC, 'printf("%d %d %d", isPalSp("nurses run"), isPalSp("never odd or even"), isPalSp("ab c"));', "1 1 0")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על מחרוזת משני הקצוות בבת אחת."),
    P("נבדוק אם מילה היא פלינדרום, ונהפוך מחרוזת בתוך עצמה."),
    P("ובסוף נפתור שאלה בסגנון מבחן: פלינדרום שמדלג על רווחים.", hold=0.4),
], stage='<div class="kicker">S05 · מחרוזות ב-C</div><h1>שני אינדקסים: פלינדרום והיפוך</h1>'
         '<p>לעבור על מחרוזת משני הקצוות: פלינדרום, והיפוך במקום.</p>', layout="title")

idea = Scene("idea", "שני אינדקסים", [
    P(f"התבנית: אינדקס {m('i')} בתחילת המחרוזת, ואינדקס {m('j')} בסופה, והם נעים זה לקראת זה.",
      do=show("i-code"), say="התבנית: אינדקס אַיי בתחילת המחרוזת, ואינדקס גֵ'יי בסופה, והם נעים זה לקראת זה."),
    P(f"איפה הסוף? התו האחרון נמצא באורך פחות אחת. האינדקס של האורך עצמו הוא כבר ה-{NUL}.",
      do=show("ic-m0", "i-c1"), say=f"איפה הסוף? התו האחרון נמצא במקום האורך פחות אחת. במקום של האורך עצמו כבר יושב ה{SAY_NUL}."),
    P(f"הלולאה רצה כל עוד {m('i < j')}. בכל סיבוב עובדים עם הזוג, ומקרבים את שני האינדקסים.",
      do=hide("ic-m0") + show("ic-m1", "ic-m3", "ic-m4"), say="הלולאה רצה כל עוד אַיי קטן מגֵ'יי. בכל סיבוב עובדים עם הזוג, ומקרבים את שני האינדקסים."),
    P("כשהם נפגשים, או עוברים זה את זה, אין יותר זוגות, והלולאה נעצרת.", do=show("i-c2"), hold=0.4),
], stage='<div class="cc-stack">' f'<div id="i-code" class="h">{w_c.code("ic", SKEL_SRC, size=32)}</div></div>',
   panel=st.card("i-c1", "rule", f"🔑 התו האחרון: {m('strlen(s) - 1')}")
         + st.card("i-c2", "ex", f"{m('while (i < j)')}: עד שנפגשים"))

ex1 = Scene("ex1", "פלינדרום", [
    P("פלינדרום היא מילה שנקראת אותו דבר משני הכיוונים. נבדוק את לֶבֶל.", do=show("a1"),
      say="פלינדרום היא מילה שנקראת אותו דבר משני הכיוונים. נבדוק את המילה לֶבֶל."),
    P(f"{m('i')} באפס, {m('j')} בארבע: אֶל מול אֶל. שוות, ממשיכים.", do=cs.mv("a1", "i", None, 0) + cs.mv("a1", "j", None, 4)
      + show("a1-h0", "a1-h4"), say="אַיי באפס, גֵ'יי בארבע: אֶל מול אֶל. שוות, ממשיכים."),
    P("אחת ושלוש: אִי מול אִי. גם שוות.", do=hide("a1-h0", "a1-h4") + cs.mv("a1", "i", 0, 1) + cs.mv("a1", "j", 4, 3)
      + show("a1-h1", "a1-h3", "a1-d0", "a1-d4")),
    P(f"עכשיו שניהם בתא שתיים. {m('i < j')} כבר לא נכון, והלולאה נעצרת.",
      do=hide("a1-h1", "a1-h3") + cs.mv("a1", "i", 1, 2) + cs.mv("a1", "j", 3, 2) + show("a1-d1", "a1-d3"),
      say="עכשיו שניהם בתא שתיים. אַיי קטן מגֵ'יי כבר לא נכון, והלולאה נעצרת."),
    P("התו האמצעי לא צריך בן זוג: הוא שווה לעצמו.", do=show("a1-h2")),
    P("כל הזוגות היו שווים, ולכן זה פלינדרום. אילו זוג אחד היה שונה, היינו עוצרים מיד ומחזירים אפס.",
      do=show("e1-c1", "e1-c2"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="a1" class="h">{cs.cells("a1", list(W1) + [Z], size=60, ptrs=("i", "j"))}</div></div>',
   panel=st.card("e1-c1", "ex", f"{m(D + 'level' + D)}: שני זוגות שווים, פלינדרום")
         + st.card("e1-c2", "rule", "🔑 זוג אחד שונה: עוצרים ומחזירים 0"))

SW = []
for k, (a, b) in enumerate(swaps):
    SW.append(cs.cset("a2", a, 0, 1) + cs.cset("a2", b, 0, 1))

ex2 = Scene("ex2", "היפוך במקום", [
    P("עכשיו נהפוך את המחרוזת פְּלָנֶט בתוך עצמה, בלי מערך נוסף.", do=show("e2-code", "a2"),
      say="עכשיו נהפוך את המחרוזת פְּלָנֶט בתוך עצמה, בלי מערך נוסף."),
    P("אותה תבנית, אבל במקום להשוות, מחליפים את שני התווים של הזוג.", do=show("e2-m2", "e2-m3", "e2-m4")),
    P(f"להחלפה צריך משתנה זמני {m('t')}: אחרת התו הראשון נדרס לפני ששמרנו אותו.", do=show("e2-c1"),
      say="להחלפה צריך משתנה זמני, טִי: אחרת התו הראשון נדרס לפני ששמרנו אותו."),
    P("זוג ראשון, אפס וחמש: פֵּא וטֵית מתחלפות.", do=cs.mv("a2", "i", None, 0) + cs.mv("a2", "j", None, 5) + SW[0]),
    P("זוג שני, אחת וארבע: אֶל ואִי.", do=cs.mv("a2", "i", 0, 1) + cs.mv("a2", "j", 5, 4) + SW[1]),
    P("זוג שלישי, שתיים ושלוש: אֵיי ואֶן.", do=cs.mv("a2", "i", 1, 2) + cs.mv("a2", "j", 4, 3) + SW[2]),
    P(f"עכשיו {m('i')} עבר את {m('j')}, והלולאה נעצרת. קיבלנו טֶנָלְפּ: שלוש החלפות, חצי מהאורך.",
      do=cs.mv("a2", "i", 2, 3) + cs.mv("a2", "j", 3, 2) + show("e2-c2"),
      say="עכשיו אַיי עבר את גֵ'יי, והלולאה נעצרת. קיבלנו את המילה ההפוכה: שלוש החלפות, חצי מהאורך."),
    P(f"וה-{NUL} נשאר במקומו, כי {m('j')} התחיל מהתו האחרון, לא מסימן הסוף.", do=show("a2-h6"), hold=0.4,
      say=f"והבֶּקְסְלֶש אפס נשאר במקומו, כי גֵ'יי התחיל מהתו האחרון, לא מסימן הסוף."),
], stage='<div class="cc-stack">'
         f'<div id="e2-code" class="h">{w_c.code("e2", REV_SRC, size=28)}</div>'
         f'<div id="a2" class="h">{cs.cells("a2", R + [Z], size=50, ptrs=("i", "j"))}</div></div>',
   panel=st.card("e2-c1", "rule", f"🔑 החלפה: {m('t = s[i]; s[i] = s[j]; s[j] = t;')}")
         + st.card("e2-c2", "ex", f"{m(D + 'planet' + D + ' → ' + D + 'tenalp' + D)}: שלוש החלפות"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כתבו פונקציה שבודקת אם מחרוזת היא פלינדרום, בלי להתחשב ברווחים."),
    P("למשל נֶרְסֶס רָאן: בלי הרווח, זה נקרא אותו דבר משני הצדדים.", do=show("xarr"),
      say="למשל נֶרְסֶס רָאן: בלי הרווח, זה נקרא אותו דבר משני הצדדים."),
    P("אותה תבנית של שני אינדקסים. רק שאם אחד מהם עומד על רווח, מקדמים רק אותו, ולא משווים.",
      do=show("x-code", "xc-m3", "xc-m4")),
    P("שלושת הזוגות הראשונים שווים: אֶן, יוּ, אָר.", do=hide("xc-m3", "xc-m4") + cs.mv("xa", "i", None, 2) + cs.mv("xa", "j", None, 7)
      + show("xa-d0", "xa-d1", "xa-d9", "xa-d8"), say="שלושת הזוגות הראשונים שווים: אֶן, יוּ, ואָר."),
    P(f"עכשיו {m('j')} על הרווח. מדלגים: רק {m('j')} זז, ו-{m('i')} מחכה.",
      do=cs.mv("xa", "i", 2, 3) + cs.mv("xa", "j", 7, 6) + show("xa-d2", "xa-d7", "xc-m4"),
      say="עכשיו גֵ'יי על הרווח. מדלגים: רק גֵ'יי זז, ואַיי מחכה."),
    P("אֶס מול אֶס, שוות. ואז שניהם נפגשים על האות אִי, והתשובה אחת.", do=hide("xc-m4") + cs.mv("xa", "j", 6, 4) + cs.mv("xa", "i", 3, 4)
      + show("xa-d6", "xa-d3", "xa-d5", "x-ok"), say="אֶס מול אֶס, שוות. ואז שניהם נפגשים על האות אִי, והתשובה אחת."),
    P("המלכודת: לשכוח לדלג. אז אֶס בתא שלוש מושווית לרווח בתא שש, ומוחזר אפס.", do=show("xa-r3", "xa-r6", "x-c1"),
      say="המלכודת: לשכוח לדלג. אז האות אֶס בתא שלוש מושווית לרווח בתא שש, ומוחזר אפס."),
    P("מלכודת נוספת: להעתיק קודם את המחרוזת בלי רווחים. זה עובד, אבל דורש עוד מערך, ואין בזה צורך.",
      do=show("x-c2"), hold=0.5),
], stage='<div class="cc-stack" style="gap:18px">'
         f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=24)}</div>'
         f'<div id="xarr" class="h">{cs.cells("xa", list(XW) + [Z], size=36, ptrs=("i", "j"))}</div></div>',
   panel=w_c.stem(None, f"כתבו {m('int isPalSp(char *s)')} שמחזירה 1 אם המחרוזת פלינדרום כשמתעלמים מרווחים, אחרת 0.")
         + f'<div id="x-ok" class="h">{w_c.out("x-oko", "isPalSp(" + D + XW + D + ") == 1", hidden=False, size=26)}</div>'
         + st.card("x-c1", "trap", f"⚠️ בלי דילוג: {m(chr(39) + 's' + chr(39))} מול {m(chr(39) + ' ' + chr(39))}, ומוחזר 0")
         + st.card("x-c2", "rule", "🔑 מדלגים במקום, בלי מערך נוסף"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {m('i')} מההתחלה, {m('j')} מהתו האחרון, באורך פחות אחת.", do=show("r-1"),
      say="לסיכום: אַיי מההתחלה, גֵ'יי מהתו האחרון, במקום האורך פחות אחת."),
    P(f"הלולאה רצה כל עוד {m('i < j')}, והתו האמצעי נשאר לבד.", do=show("r-2"),
      say="הלולאה רצה כל עוד אַיי קטן מגֵ'יי, והתו האמצעי נשאר לבד."),
    P("פלינדרום: זוג שונה עוצר מיד. היפוך: מחליפים עם משתנה זמני.", do=show("r-3")),
    P("ואם צריך לדלג על תווים, מקדמים רק את האינדקס שעומד עליהם. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", SKEL_SRC, size=32) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {m('j = strlen(s) - 1')}")
         + st.card("r-2", "rule", f"🔑 {m('while (i < j)')}")
         + st.card("r-3", "ex", "פלינדרום: השוואה. היפוך: החלפה עם t")
         + st.card("r-4", "trap", "⚠️ דילוג: רק האינדקס שעל התו זז"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S05", "c_strings", "שני אינדקסים: פלינדרום והיפוך", SCENES, bank={})
