# -*- coding: utf-8 -*-
"""S08 · כתיבה במקום: קורא וכותב — video script (build: tools/video/vid.py S08).

Source: courses/c_strings/C08.js (goal: filter and shorten a string inside itself, and mark characters already
written). Exam part: an original question "בסגנון מבחן" (bank={}): removeAll(s, del) deletes from s every letter
that appears in del, in O(n + m): mark the letters of del in mark[26], then reader / writer; "committee" with "mt"
-> "coiee". Traps: a loop over del inside the loop over s (O(n*m)), and a missing s[w] = '\\0'.
Changed from the plan on purpose: "drop repeated letters keeping the first" is the boss-quiz question 22A-A-Q3
(removeDuplicates), so the second example keeps at most two copies of each letter instead.
Also avoided (C08 quiz): removeSpaces on "a b  c" / "a b c" and its order and s[i] = s[w] bug (Q1-Q3), collapse of
runs "aabccc" (Q4), the pointer version on "xaxbx" (Q5), keepRepeated "abcabdd" and zeroing its counter (Q6), and
the boss items 23A-A-Q2 (exactly three times) and 22A-A-Q3.
Worked examples (own): remove digits from "a1b2c" -> "abc" with i / w, and what the cells hold after it
(a b c \\0 c \\0); keepTwo("aaabbbbc") -> "aabbc" with a counter of copies already written.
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

# ---------------------------------------------------------------- ex1: remove digits
DIG_SRC = """void noDigits(char *s) {
    int i, w = 0;
    for (i = 0; s[i] != '\\0'; i++) {
        if (s[i] < '0' || s[i] > '9') {
            s[w] = s[i];
            w++;
        }
    }
    s[w] = '\\0';
}"""


def filt(s, keep):
    a = list(s) + [None]
    w, log = 0, []
    for i in range(len(s)):
        if keep(a[i], i):
            a[w] = a[i]
            log.append((i, w))
            w += 1
    a[w] = None
    return a, log


A1, LOG1 = filt("a1b2c", lambda c, i: not c.isdigit())
assert LOG1 == [(0, 0), (2, 1), (4, 2)] and A1 == ["a", "b", "c", None, "c", None]
w_c.check(DIG_SRC, 'char s[] = "a1b2c"; noDigits(s); printf("%s %d %c", s, (int)strlen(s), s[4]);', "abc 3 c")
C1 = ["a", ["1", "b"], ["b", "c"], ["2", Z], "c", Z]

# ---------------------------------------------------------------- ex2: keep at most two copies
TWO_SRC = """void keepTwo(char *s) {
    int seen[26] = {0}, w = 0;
    for (int i = 0; s[i] != '\\0'; i++)
        if (seen[s[i] - 'a'] < 2) {
            s[w++] = s[i];
            seen[s[i] - 'a']++;
        }
    s[w] = '\\0';
}"""
W2 = "aaabbbbc"
seen = [0] * 26
kept = []
for i, c in enumerate(W2):
    if seen[ord(c) - 97] < 2:
        kept.append(i)
        seen[ord(c) - 97] += 1
assert kept == [0, 1, 3, 4, 7] and "".join(W2[k] for k in kept) == "aabbc" and seen[:3] == [2, 2, 1]
w_c.check(TWO_SRC, 'char s[] = "aaabbbbc"; keepTwo(s); printf("%s", s);', "aabbc")
C2 = ["a", "a", ["a", "b"], "b", ["b", "c"], ["b", Z], "b", "c", Z]

# ---------------------------------------------------------------- exam (original)
X_SRC = """void removeAll(char *s, char *del) {
    int mark[26] = {0}, i, w = 0;
    for (i = 0; del[i] != '\\0'; i++)
        mark[del[i] - 'a'] = 1;
    for (i = 0; s[i] != '\\0'; i++)
        if (!mark[s[i] - 'a'])
            s[w++] = s[i];
    s[w] = '\\0';
}"""
XS, XD = "committee", "mt"
XR = "".join(c for c in XS if c not in XD)
assert XR == "coiee" and len(XS) == 9
w_c.check(X_SRC, 'char s[] = "committee"; removeAll(s, "mt"); char t[] = "banana"; removeAll(t, "xyz"); '
          'printf("%s %s", s, t);', "coiee banana")
XA, XLOG = filt(XS, lambda c, i: c not in XD)
assert [i for i, _ in XLOG] == [0, 1, 4, 7, 8]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמחק תווים ממחרוזת, בתוך המחרוזת עצמה, בלי מערך חדש."),
    P("נכיר שני אינדקסים שרצים על אותו מערך: קורא וכותב."),
    P("ובסוף נפתור שאלה בסגנון מבחן: למחוק את כל האותיות של מחרוזת אחרת.", hold=0.4),
], stage='<div class="kicker">S08 · מחרוזות ב-C</div><h1>כתיבה במקום: קורא וכותב</h1>'
         '<p>לסנן ולקצר מחרוזת בתוך עצמה, ולסמן תווים שכבר נכתבו.</p>', layout="title")

idea = Scene("idea", "קורא וכותב", [
    P(f"הרעיון: {m('i')} הוא הקורא. הוא עובר על כל התווים, אחד אחד.", do=show("i-c1"),
      say="הרעיון: אַיי הוא הקורא. הוא עובר על כל התווים, אחד אחד."),
    P(f"{m('w')} הוא הכותב. הוא מסמן איפה ייכתב התו הבא שנשמור.", do=show("i-c2"),
      say="דַאבֶּל יוּ הוא הכותב. הוא מסמן איפה ייכתב התו הבא שנשמור."),
    P("הקורא מתקדם תמיד. הכותב מתקדם רק כשתו נשמר.", do=show("i-c3")),
    P("לכן הכותב אף פעם לא עוקף את הקורא, וכתיבה לא דורסת תו שעוד לא נקרא.", do=show("i-c4")),
    P(f"ובסוף כותבים {NUL} במקום של הכותב: המחרוזת החדשה קצרה יותר.", do=show("i-c5"), hold=0.4,
      say=f"ובסוף כותבים {SAY_NUL} במקום של הכותב: המחרוזת החדשה קצרה יותר."),
], stage='<div class="cc-stack" style="gap:16px;align-items:stretch;width:900px">'
         + st.card("i-c1", "rule", f"{m('i')}: הקורא, עובר על הכול")
         + st.card("i-c2", "rule", f"{m('w')}: הכותב, המקום של התו הבא")
         + st.card("i-c3", "ex", f"{m('i++')} תמיד; {m('w++')} רק כשנשמר")
         + st.card("i-c4", "ex", f"{m('w <= i')}: לא דורסים תו שלא נקרא")
         + st.card("i-c5", "trap", f"⚠️ בסוף: {m('s[w] = ' + Q + chr(92) + '0' + Q)}") + '</div>')

ex1 = Scene("ex1", "למחוק ספרות", [
    P("נמחק את הספרות מהמחרוזת אֵיי אחת בִּי שתיים סִי.", do=show("e1-code", "a1")),
    P(f"{m('i')} ו-{m('w')} מתחילים באפס. אֵיי היא לא ספרה: נכתבת בתא אפס, במקומה, ו-{m('w')} עובר לאחת.",
      do=show("e1-m4", "e1-m5") + cs.mv("a1", "i", None, 0) + cs.mv("a1", "w", None, 0) + cs.mv("a1", "w", 0, 1),
      say="אַיי ודַאבֶּל יוּ מתחילים באפס. אֵיי היא לא ספרה: נכתבת בתא אפס, במקומה, ודַאבֶּל יוּ עובר לאחת."),
    P(f"אחת היא ספרה. מדלגים: רק {m('i')} מתקדם.", do=hide("e1-m4", "e1-m5") + show("e1-m3") + cs.mv("a1", "i", 0, 1) + show("a1-d1"),
      say="אחת היא ספרה. מדלגים: רק אַיי מתקדם."),
    P(f"בִּי נשמרת: היא נכתבת בתא של הכותב, תא אחת, על הספרה.", do=hide("e1-m3") + show("e1-m4", "e1-m5") + cs.mv("a1", "i", 1, 2)
      + cs.cset("a1", 1, 0, 1) + hide("a1-d1") + cs.mv("a1", "w", 1, 2)),
    P("שתיים מדלגים, וסִי נכתבת בתא שתיים.", do=cs.mv("a1", "i", 2, 4) + cs.cset("a1", 2, 0, 1) + cs.mv("a1", "w", 2, 3)),
    P(f"הקורא הגיע ל-{NUL}. עכשיו כותבים {NUL} בתא של הכותב, תא שלוש.",
      do=hide("e1-m4", "e1-m5") + show("e1-m8") + cs.mv("a1", "i", 4, 5) + cs.cset("a1", 3, 0, 1),
      say=f"הקורא הגיע ל{SAY_NUL}. עכשיו כותבים {SAY_NUL} בתא של הכותב, תא שלוש."),
    P("התוצאה אֵיי בִּי סִי. והזנב הישן, סִי בתא ארבע, נשאר בזיכרון, אבל כבר אחרי הסוף.", do=show("a1-d4", "a1-d5", "e1-c1")),
    P(f"בלי השורה האחרונה, הזנב הזה היה מודפס. לכן ה-{NUL} בסוף הוא חובה.", do=show("e1-c2"), hold=0.4,
      say=f"בלי השורה האחרונה, הזנב הזה היה מודפס. לכן ה{SAY_NUL} בסוף הוא חובה."),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="e1-code" class="h">{w_c.code("e1", DIG_SRC, size=24)}</div>'
         f'<div id="a1" class="h">{cs.cells("a1", C1, size=48, ptrs=("i", "w"))}</div></div>',
   panel=st.card("e1-c1", "ex", m(D + 'a1b2c' + D + ' → ' + D + 'abc' + D))
         + st.card("e1-c2", "rule", f"🔑 כותבים ל-{m('s[w]')}, קוראים מ-{m('s[i]')}, ובסוף {m('s[w] = ' + Q + chr(92) + '0' + Q)}"))

ex2 = Scene("ex2", "לסמן מה נכתב", [
    P("לפעמים ההחלטה תלויה במה שכבר נכתב. למשל: להשאיר מכל אות לכל היותר שני עותקים.", do=show("e2-code", "a2")),
    P("נחזיק מונה לכל אות: כמה עותקים שלה כבר כתבנו. תו נשמר רק אם המונה שלו קטן משתיים.",
      do=show("e2-m3", "k2")),
    P("שתי האֵיי הראשונות נשמרות, והמונה של אֵיי מגיע לשתיים.", do=hide("e2-m3") + show("e2-m4", "e2-m5")
      + cs.kset("k2", 0, 0, 2) + cs.mv("a2", "i", None, 1) + cs.mv("a2", "w", None, 2)),
    P("האֵיי השלישית נכשלת בתנאי, ומדלגים עליה.", do=hide("e2-m4", "e2-m5") + show("e2-m3", "a2-d2") + cs.mv("a2", "i", 1, 2)),
    P("שתי הבִּי הראשונות נכתבות בתאים שתיים ושלוש, ושתי האחרונות נזרקות.",
      do=hide("e2-m3", "a2-d2") + cs.cset("a2", 2, 0, 1) + cs.kset("k2", 1, 0, 2) + cs.mv("a2", "i", 2, 6) + cs.mv("a2", "w", 2, 4)),
    P(f"סִי נכתבת בתא ארבע, ובסוף {NUL} בתא חמש. התוצאה: אֵיי אֵיי בִּי בִּי סִי.",
      do=cs.cset("a2", 4, 0, 1) + cs.kset("k2", 2, 0, 1) + cs.mv("a2", "i", 6, 8) + cs.mv("a2", "w", 4, 5) + cs.cset("a2", 5, 0, 1)
      + show("a2-d6", "a2-d7", "a2-d8", "e2-c1"), say=f"סִי נכתבת בתא ארבע, ובסוף {SAY_NUL} בתא חמש. התוצאה: אֵיי אֵיי בִּי בִּי סִי."),
    P("המונים כאן הם הסימון: הם זוכרים מה כבר נכתב, וכך מעבר אחד מספיק.", do=show("e2-c2"), hold=0.4),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="e2-code" class="h">{w_c.code("e2", TWO_SRC, size=24)}</div>'
         + cs.row(f'<div id="a2" class="h">{cs.cells("a2", C2, size=40, ptrs=("i", "w"))}</div>',
                  cs.counters("k2", ["a", "b", "c"], [[0, 1, 2], [0, 1, 2], [0, 1]], size=34, hidden=True), gap=36) + '</div>',
   panel=st.card("e2-c1", "ex", m(D + W2 + D + ' → ' + D + 'aabbc' + D))
         + st.card("e2-c2", "rule", "🔑 מערך עזר זוכר מה כבר נכתב"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: למחוק מ-{m('s')} כל אות שמופיעה ב-{m('del')}, בסדר גודל של n ועוד m.",
      say="שאלה בסגנון מבחן: כתבו פונקציה שמוחקת מאֶס כל אות שמופיעה במחרוזת דֶל. בסדר גודל של אֶן ועוד אֶם."),
    P("הפתרון הנאיבי: לכל תו, לעבור על כל דֶל. זה אֶן כפול אֶם. אפשר יותר טוב.", do=show("x-c1")),
    P("קודם מסמנים: מערך של עשרים ושש, ובו אחת לכל אות של דֶל. מעבר אחד על דֶל.", do=show("x-code", "xc-m2", "xc-m3")),
    P("ואז קורא וכותב על אֶס: שומרים רק תו שלא מסומן. כל בדיקה היא תא אחד במערך.", do=hide("xc-m2", "xc-m3") + show("xc-m5", "xc-m6")),
    P("נריץ על קוֹמִיטִי עם אֶם וטִי. סִי ואוֹ נשמרות, שתי האֶם נמחקות.", do=hide("xc-m5", "xc-m6") + show("xarr", "xa-d2", "xa-d3"),
      say="נריץ על המילה קוֹמִיטִי, עם האותיות אֶם וטִי. סִי ואוֹ נשמרות, שתי האֶם נמחקות."),
    P("אִי נשמרת, שתי הטִי נמחקות, ושתי האִי בסוף נשמרות.", do=show("xa-d5", "xa-d6")),
    P(f"ואחרי {NUL} בתא חמש, נשאר קוֹאִיִי: חמש אותיות.", do=show("x-ok"), hold=0.2,
      say=f"ואחרי {SAY_NUL} בתא חמש, נשארות חמש אותיות: סִי, אוֹ, אִי, אִי, אִי."),
    P(f"המלכודות: לולאה על {m('del')} בתוך הלולאה, שמאבדת את היעילות. ולשכוח את ה-{NUL} בסוף.",
      do=show("x-c2"), hold=0.5, say=f"המלכודות: לולאה על דֶל בתוך הלולאה, שמאבדת את היעילות. ולשכוח את ה{SAY_NUL} בסוף."),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=24)}</div>'
         f'<div id="xarr" class="h">{cs.cells("xa", list(XS) + [Z], size=40)}</div></div>',
   panel=w_c.stem(None, f"כתבו {m('void removeAll(char *s, char *del)')}: מחיקה מ-{m('s')} של כל אות שב-{m('del')}. "
                  "אותיות קטנות, n + m.")
         + st.card("x-c1", "trap", "⚠️ לולאה בתוך לולאה: n·m")
         + f'<div id="x-ok" class="h">{w_c.out("x-oko", "s = " + D + XR + D, hidden=False, size=26)}</div>'
         + st.card("x-c2", "rule", f"🔑 סימון ב-{m('mark[26]')}, קורא וכותב, ו-{NUL} בסוף"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי למחוק תווים במקום, קורא שעובר על הכול, וכותב שמתקדם רק כשתו נשמר.", do=show("r-1")),
    P(f"כותבים ל-{m('s[w]')}, קוראים מ-{m('s[i]')}, ובסוף {NUL} במקום של הכותב.", do=show("r-2"),
      say=f"כותבים לתא של הכותב, קוראים מהתא של הקורא, ובסוף {SAY_NUL} במקום של הכותב."),
    P("וכשההחלטה תלויה במה שכבר נכתב, או ברשימת אותיות, מערך עזר של עשרים ושש זוכר את זה.", do=show("r-3")),
    P("הכול במעבר אחד או שניים, בזמן ליניארי. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", DIG_SRC, size=26) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {m('i')} קורא, {m('w')} כותב")
         + st.card("r-2", "trap", f"⚠️ {m('s[w] = ' + Q + chr(92) + '0' + Q)} בסוף")
         + st.card("r-3", "rule", "🔑 מערך עזר: מה נכתב, מה מסומן")
         + st.card("r-4", "ex", "מעבר אחד או שניים: O(n)"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S08", "c_strings", "כתיבה במקום: קורא וכותב", SCENES, bank={})
