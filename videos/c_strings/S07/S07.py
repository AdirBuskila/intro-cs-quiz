# -*- coding: utf-8 -*-
"""S07 · אינדקס שנגזר מהנתונים — video script (build: tools/video/vid.py S07).

Source: courses/c_strings/C07.js (goal: count differences, sums and two-digit numbers of adjacent pairs, find the
most common). Exam part: an original question "בסגנון מבחן" (bank={}): the most common signed step
s[i+1] - s[i] between adjacent digits (-9..9, so the index is d + 9 in 19 cells), smallest on a tie:
"0123210" -> six steps, +1 three times and -1 three times -> -1. Traps: a negative index (cnt[-1]) and returning
best instead of best - 9.
Changed from the plan on purpose: the plan's examples (most common two-digit number of "31313", absolute
differences of adjacent letters) are exactly the boss-quiz questions 24A-B-Q2 and 24A-A-Q2 of this course, so they
are not solved here. Also avoided (C07 quiz): "abdeg" with abs (Q1), '0' / '7' as 07 (Q2), commonSum (sum of two
digits) and "1928374" (Q3, Q4), "3412" (Q5). The exam's max search uses the same strict > as the lesson.
Worked examples (own): the pair of letters as one index (s[i]-'a')*26 + (s[i+1]-'a') in 676 cells for "banana":
ba 26 once, an 13 twice, na 338 twice; the max search with > returns 13, decoded as 'a' + 13/26, 'a' + 13%26 = "an".
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"
D = chr(34)
Q = chr(39)
NUL = m("'\\0'")
SAY_NUL = "בֶּקְסְלֶש אפס"

# ---------------------------------------------------------------- ex1 + ex2: letter pairs of "banana"
PAIR_SRC = """int cnt[676] = {0};
for (int i = 0; s[i + 1] != '\\0'; i++)
    cnt[(s[i] - 'a') * 26 + (s[i + 1] - 'a')]++;"""
BEST_SRC = """int best = 0;
for (int k = 1; k < 676; k++)
    if (cnt[k] > cnt[best])
        best = k;
printf("%c%c", 'a' + best / 26, 'a' + best % 26);"""
W = "banana"
idx = [(ord(W[i]) - 97) * 26 + (ord(W[i + 1]) - 97) for i in range(len(W) - 1)]
assert idx == [26, 13, 338, 13, 338] and 26 * 26 == 676 and (25 * 26 + 25) == 675
cnt = [0] * 676
for x in idx:
    cnt[x] += 1
best = 0
for k in range(1, 676):
    if cnt[k] > cnt[best]:
        best = k
assert best == 13 and cnt[13] == cnt[338] == 2 and chr(97 + best // 26) + chr(97 + best % 26) == "an"
w_c.check("", 'char s[] = "banana"; ' + PAIR_SRC + " " + BEST_SRC, "an")
LP = ["an", "ba", "na"]                          # boxes on stage, in index order
IP = {13: 0, 26: 1, 338: 2}
VP = [[0, 1, 2], [0, 1], [0, 1, 2]]

# ---------------------------------------------------------------- exam (original)
X_SRC = """int commonStep(char *s) {
    int cnt[19] = {0}, best = 0, i;
    for (i = 0; s[i + 1] != '\\0'; i++)
        cnt[(s[i + 1] - '0') - (s[i] - '0') + 9]++;
    for (i = 1; i < 19; i++)
        if (cnt[i] > cnt[best])
            best = i;
    return best - 9;
}"""


def common_step(s):
    c = [0] * 19
    for i in range(len(s) - 1):
        c[int(s[i + 1]) - int(s[i]) + 9] += 1
    b = 0
    for i in range(1, 19):
        if c[i] > c[b]:
            b = i
    return b - 9, c


XW = "0123210"
r, xc = common_step(XW)
steps = [int(XW[i + 1]) - int(XW[i]) for i in range(len(XW) - 1)]
assert steps == [1, 1, 1, -1, -1, -1] and r == -1 and xc[8] == 3 and xc[10] == 3
assert common_step("97531")[0] == -2 and common_step("1234")[0] == 1 and -9 + 9 == 0 and 9 + 9 == 18
w_c.check(X_SRC, 'printf("%d %d %d", commonStep("0123210"), commonStep("97531"), commonStep("1234"));', "-1 -2 1")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בשלב הקודם ספרנו אותיות. עכשיו נספור דברים שמחשבים מהמחרוזת: זוגות של תווים צמודים."),
    P("הטריק זהה: מערך מונים, אבל האינדקס שלו נגזר מהנתונים."),
    P("ובסוף נפתור שאלה בסגנון מבחן: הצעד השכיח בין ספרות צמודות.", hold=0.4),
], stage='<div class="kicker">S07 · מחרוזות ב-C</div><h1>אינדקס שנגזר מהנתונים</h1>'
         '<p>לספור ערכים של זוגות צמודים, ולמצוא את השכיח.</p>', layout="title")

idea = Scene("idea", "שלושה צעדים", [
    P("כל שאלה כזו נפתרת בשלושה צעדים.", do=show("i-c1")),
    P("ראשית, טווח הערכים. הוא קובע כמה תאים צריך במערך.", do=show("i-c2")),
    P("שנית, ביטוי שמחשב את האינדקס מתוך שני התווים.", do=show("i-c3")),
    P(f"ושלישית, מעבר על הזוגות הצמודים: התו {m('s[i]')} והתו שאחריו.", do=show("i-c4"),
      say="ושלישית, מעבר על הזוגות הצמודים: התו במקום אַיי, והתו שאחריו."),
    P(f"הלולאה נעצרת כש-{m('s[i + 1]')} הוא ה-{NUL}. ב-n תווים יש n-1 זוגות.",
      do=show("i-c5"), hold=0.4, say=f"לכן הלולאה נעצרת כשאין תו הבא, כלומר כשהתו הבא הוא ה{SAY_NUL}. במחרוזת של אֶן תווים יש אֶן פחות אחת זוגות."),
], stage='<div class="cc-stack" style="gap:16px;align-items:stretch;width:900px">'
         + st.card("i-c1", "plain", "<b>שלושה צעדים</b>")
         + st.card("i-c2", "rule", "1. טווח הערכים ← גודל המערך")
         + st.card("i-c3", "rule", "2. ביטוי שמחשב אינדקס מהזוג")
         + st.card("i-c4", "rule", f"3. מעבר על הזוגות {m('s[i], s[i + 1]')}")
         + '</div>',
   panel=st.card("i-c5", "trap", f"⚠️ תנאי העצירה: {m('s[i + 1] != ' + Q + chr(92) + '0' + Q)}"))

PS = []
for k, x in enumerate(idx):
    b = IP[x]
    v = sum(1 for y in idx[:k + 1] if y == x)
    PS.append(cs.mv("a1", "i", k - 1 if k else None, k) + cs.kset("k1", b, v - 1, v))

ex1 = Scene("ex1", "זוג אותיות כאינדקס", [
    P("נספור זוגות של אותיות צמודות ב-בָּנָנָה. כמה זוגות שונים יכולים להיות? עשרים ושש כפול עשרים ושש: שש מאות שבעים ושש.",
      do=show("e1-code", "e1-m0", "a1"), say="נספור זוגות של אותיות צמודות במילה בָּנָנָה. כמה זוגות שונים יכולים להיות? עשרים ושש כפול עשרים ושש: שש מאות שבעים ושש."),
    P("האינדקס: המקום של האות הראשונה כפול עשרים ושש, ועוד המקום של השנייה. כמו מספר דו ספרתי, בבסיס עשרים ושש.",
      do=hide("e1-m0") + show("e1-m2", "e1-c1")),
    P("הזוג בִּי אֵיי: אחת כפול עשרים ושש ועוד אפס, תא עשרים ושש.", do=PS[0] + show("k1", "a1-h0", "a1-h1")),
    P("אֵיי אֶן: אפס ועוד שלוש עשרה, תא שלוש עשרה. ואֶן אֵיי: תא שלוש מאות שלושים ושמונה.",
      do=hide("a1-h0") + PS[1] + PS[2] + show("a1-h2")),
    P("ואז שוב אֵיי אֶן, ושוב אֶן אֵיי.", do=hide("a1-h1", "a1-h2") + PS[3] + PS[4]),
    P(f"חמישה זוגות, לשש אותיות. והלולאה עצרה כי אחרי ה-אֵיי האחרונה בא ה-{NUL}.",
      do=cs.mv("a1", "i", 4, 5) + show("a1-r6"), hold=0.4, say=f"חמישה זוגות, לשש אותיות. והלולאה עצרה כי אחרי האֵיי האחרונה בא ה{SAY_NUL}."),
], stage='<div class="cc-stack" style="gap:28px">'
         f'<div id="e1-code" class="h">{w_c.code("e1", PAIR_SRC, size=26)}</div>'
         + cs.row(f'<div id="a1" class="h">{cs.cells("a1", list(W) + [Z], size=46, ptrs=("i",))}</div>',
                  cs.counters("k1", [m(x) for x in LP], VP, size=40, hidden=True, sub=["13", "26", "338"]), gap=50) + '</div>',
   panel=st.card("e1-c1", "rule", f"🔑 {m('(a - ' + Q + 'a' + Q + ') * 26 + (b - ' + Q + 'a' + Q + ')')}: 0 עד 675"))

ex2 = Scene("ex2", "הערך השכיח", [
    P("עכשיו מוצאים את הזוג השכיח: מחפשים את האינדקס עם המונה הגדול ביותר.", do=show("e2-code", "e2-m0", "e2-m1", "e2-m2", "e2-m3")),
    P(f"שימו לב: {m('best')} הוא האינדקס עצמו, כלומר הערך השכיח. לא כמה פעמים הוא הופיע.", do=show("e2-c1"),
      say="שימו לב: בֶּסְט הוא האינדקס עצמו, כלומר הערך השכיח. לא כמה פעמים הוא הופיע."),
    P("כאן יש תיקו: אֵיי אֶן ואֶן אֵיי מופיעים פעמיים כל אחד.", do=show("k2-h0", "k2-h2")),
    P(f"החיפוש עולה מאפס, ותא שלוש עשרה מגיע ראשון. תא שלוש מאות שלושים ושמונה שווה לו, אבל לא גדול ממש, ולכן לא מחליף אותו.",
      do=hide("k2-h2"), hold=0.2),
    P("כך, עם גדול ממש, בתיקו נשאר הערך הקטן.", do=show("e2-c2")),
    P("ובסוף מפרקים את האינדקס בחזרה: חלקי עשרים ושש זו האות הראשונה, והשארית היא השנייה.", do=hide("e2-m0", "e2-m1", "e2-m2", "e2-m3") + show("e2-m4")),
    P("שלוש עשרה חלקי עשרים ושש זה אפס, כלומר אֵיי. והשארית שלוש עשרה, כלומר אֶן. מודפס אֵיי אֶן.", do=show("e2-out"), hold=0.4),
], stage='<div class="cc-stack" style="gap:28px">'
         f'<div id="e2-code" class="h">{w_c.code("e2", BEST_SRC, size=26)}</div>'
         + cs.counters("k2", [m(x) for x in LP], [2, 1, 2], size=40, sub=["13", "26", "338"]) + w_c.out("e2-out", "an") + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 {m('best')} הוא הערך, {m('cnt[best]')} הוא כמה פעמים")
         + st.card("e2-c2", "rule", f"🔑 {m('>')} ממש: בתיקו נשאר הקטן"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מחרוזת של ספרות. הצעד בין שתי ספרות צמודות הוא הספרה השנייה פחות הראשונה."),
    P("כתבו פונקציה יעילה שמחזירה את הצעד השכיח ביותר, ובתיקו את הקטן."),
    P("צעד ראשון, הטווח: מתשע פחות אפס, עד אפס פחות תשע. כלומר ממינוס תשע עד תשע: תשעה עשר ערכים.", do=show("x-c1")),
    P("אבל אינדקס במערך לא יכול להיות שלילי. לכן מזיזים: אינדקס הוא הצעד ועוד תשע, מאפס עד שמונה עשרה.",
      do=show("x-code", "xc-m3", "x-c2")),
    P("וכשמחזירים, מורידים את התשע בחזרה.", do=hide("xc-m3") + show("xc-m7")),
    P("נריץ על אפס אחת שתיים שלוש שתיים אחת אפס. שלושה צעדים של פלוס אחת, ושלושה של מינוס אחת.",
      do=hide("xc-m7") + show("xarr", "kx")),
    P("תיקו. מינוס אחת יושב בתא שמונה, ופלוס אחת בתא עשר. החיפוש פוגש קודם את תא שמונה.", do=show("kx-h0")),
    P("ולכן מוחזר שמונה פחות תשע: מינוס אחת, הצעד הקטן מבין השניים.", do=show("x-ok"), hold=0.3),
    P("שתי מלכודות: לכתוב את הצעד ישר כאינדקס, ולצאת מהמערך עם אינדקס שלילי. או לשכוח להוריד תשע בסוף.",
      do=show("x-c3"), hold=0.5),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=24)}</div>'
         + cs.row(f'<div id="xarr" class="h">{cs.cells("xa", list(XW) + [Z], size=34)}</div>',
                  cs.counters("kx", ["-1", "+1"], [3, 3], size=34, hidden=True, sub=["8", "10"]), gap=40) + '</div>',
   panel=w_c.stem(None, f"צעד = {m('s[i + 1] - s[i]')} (כערכי ספרות). כתבו {m('int commonStep(char *s)')}: "
                  "הצעד השכיח, ובתיקו הקטן. בסדר גודל של n.")
         + st.card("x-c1", "rule", "🔑 טווח: 9- עד 9, כלומר 19 תאים")
         + st.card("x-c2", "rule", f"🔑 אינדקס = צעד {m('+ 9')}")
         + f'<div id="x-ok" class="h">{w_c.out("x-oko", "commonStep(" + D + XW + D + ") == -1", hidden=False, size=24)}</div>'
         + st.card("x-c3", "trap", f"⚠️ {m('cnt[-1]')} יוצא מהמערך; ובסוף {m('best - 9')}"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשסופרים ערך שמחשבים מזוג תווים, האינדקס של המונה הוא הערך עצמו.", do=show("r-1")),
    P("הטווח קובע את גודל המערך. ערכים שליליים מזיזים, ומזיזים בחזרה בסוף.", do=show("r-2")),
    P(f"לולאה על זוגות נעצרת כשהתו הבא הוא {NUL}.", do=show("r-3"), say=f"לולאה על זוגות נעצרת כשהתו הבא הוא {SAY_NUL}."),
    P("והשכיח: חיפוש מקסימום על המונים, עם גדול ממש כדי שבתיקו יישאר הקטן. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", PAIR_SRC, size=26) + '</div>',
   panel=st.card("r-1", "rule", "🔑 אינדקס המונה = הערך שסופרים")
         + st.card("r-2", "rule", "🔑 טווח ← גודל; שלילי ← הזזה")
         + st.card("r-3", "ex", m("s[i + 1] != '\\0'"))
         + st.card("r-4", "trap", f"⚠️ {m('best')} הוא הערך, ובתיקו {m('>')} ממש"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S07", "c_strings", "אינדקס שנגזר מהנתונים", SCENES, bank={})
