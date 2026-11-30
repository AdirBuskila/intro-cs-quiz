# -*- coding: utf-8 -*-
"""S01 · תו הוא מספר, מחרוזת נגמרת ב-'\\0' — video script (build: tools/video/vid.py S01).

Source: courses/c_strings/C01.js (goal: what a string holds in memory, and the difference between the size of the
array and the length of the string). Exam part: an original question "בסגנון מבחן" (bank={}): sizeof and strlen of
two declared arrays, char s[12] = "exam" and char t[] = "exam" -> 12 4 5 4. No free bank question fits this level
(the only free strings question, 25A-B-Q3, belongs to S09).
Avoided on purpose (C01 quiz): "abc" sizeof/strlen (Q1), 'a' + 2 with %c (Q2), char s[10] = "hi" (Q3),
"banana" with s[4] = '\0' (Q4), 'a' vs sizeof("a") (Q5), the "XXXXX" / "ok" fill (Q6), and the lesson's "hello".
Worked examples (own): char c = 'd' -> "d 100", c - 'a' = 3; char s[8] = "cat" (zero-filled tail) -> 8 3;
char s[] = "spring", s[3] = '\\0' -> "spr", strlen 3, sizeof 7.
Every printed value is asserted by a Python mirror and, where clang exists, by running the exact code (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"                                  # the terminator cell (no backslash inside f-strings)

NUL = m("'\\0'")
SAY_NUL = "בֶּקְסְלֶש אפס"


def c_strlen(cells):
    n = 0
    while cells[n] != "\\0":
        n += 1
    return n


# ---------------------------------------------------------------- idea: a char is a number
IDEA_SRC = """char c = 'd';
printf("%c %d\\n", c, c);
printf("%d", c - 'a');"""
assert ord("d") == 100 and ord("d") - ord("a") == 3 and [ord(x) for x in "abcd"] == [97, 98, 99, 100]
w_c.check("", IDEA_SRC, "d 100\n3")

# ---------------------------------------------------------------- ex1: char s[8] = "cat"
E1_SRC = """char s[8] = "cat";
printf("%d %d", (int)sizeof(s), (int)strlen(s));"""
E1 = list("cat") + [Z] * 5                 # a shorter initializer: the rest of the array is zero-filled
assert len(E1) == 8 and c_strlen(E1) == 3
w_c.check("", E1_SRC, "8 3")
w_c.check("", 'char s[8] = "cat"; int z = 1; for (int i = 3; i < 8; i++) z = z && s[i] == 0; printf("%d", z);', "1")

# ---------------------------------------------------------------- ex2: char s[] = "spring"; s[3] = '\0'
E2_SRC = """char s[] = "spring";
s[3] = '\\0';
printf("%s %d %d", s, (int)strlen(s), (int)sizeof(s));"""
E2 = list("spring") + [Z]
E2b = E2[:3] + [Z] + E2[4:]
assert len(E2) == 7 and c_strlen(E2) == 6 and c_strlen(E2b) == 3 and "".join(E2b[:3]) == "spr"
w_c.check("", E2_SRC, "spr 3 7")

# ---------------------------------------------------------------- exam (original, in exam style)
X_SRC = """char s[12] = "exam";
char t[] = "exam";
printf("%d %d %d %d", (int)sizeof(s), (int)strlen(s),
                      (int)sizeof(t), (int)strlen(t));"""
XS = list("exam") + [Z] * 8
XT = list("exam") + [Z]
ANS = f"{len(XS)} {c_strlen(XS)} {len(XT)} {c_strlen(XT)}"
assert ANS == "12 4 5 4"
w_c.check("", X_SRC, ANS)
OPTS = [("a", m("12 5 5 4")), ("b", m("12 4 4 4")), ("c", m("12 4 5 4")), ("d", m("4 4 5 4"))]
assert [o for o, h in OPTS if h == m(ANS)] == ["c"]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה מה באמת יושב בזיכרון כשכותבים מחרוזת ב-סי."),
    P("נראה שתו הוא בעצם מספר, ושכל מחרוזת נגמרת בתו מיוחד.", say="נראה שתו הוא בעצם מספר, ושכל מחרוזת נגמרת בתו מיוחד."),
    P("ובסוף נפתור שאלה בסגנון מבחן, על גודל המערך מול אורך המחרוזת.", hold=0.4),
], stage='<div class="kicker">S01 · מחרוזות ב-C</div><h1>תו הוא מספר, מחרוזת נגמרת ב-<span dir="ltr">\'\\0\'</span></h1>'
         '<p>מה מחזיקה מחרוזת בזיכרון, ומה ההבדל בין גודל המערך לאורך המחרוזת.</p>', layout="title")

idea = Scene("idea", "תו הוא מספר", [
    P(f"נתחיל מתו בודד. משתנה מסוג {m('char')} שומר מספר קטן.", do=show("i-code"),
      say="נתחיל מתו בודד. משתנה מסוג צָ'אר שומר מספר קטן."),
    P(f"האות בגרשיים, {m(chr(39) + 'd' + chr(39))}, היא רק קיצור למספר הקוד שלה בטבלת אַסְקִי.",
      say="האות בגרשיים, דִּי, היא רק קיצור למספר הקוד שלה בטבלה שנקראת אַסְקִי."),
    P("בטבלה הזו האותיות רצופות: אֵיי היא תשעים ושבע, בִּי תשעים ושמונה, וכך הלאה.",
      do=show("ia-c0", "ia-c1", "ia-c2", "ia-c3", "ia-n0", "ia-n1", "ia-n2", "ia-n3"),
      say="בטבלה הזו האותיות רצופות: אֵיי היא תשעים ושבע, בִּי תשעים ושמונה, וכך הלאה."),
    P(f"אותו תו אפשר להדפיס בשתי דרכים: עם {m('%c')} מקבלים אות, ועם {m('%d')} מקבלים את המספר.",
      do=show("ic-m1"), say="אותו תו אפשר להדפיס בשתי דרכים: עם אחוז סִי מקבלים אות, ועם אחוז דִּי מקבלים את המספר."),
    P("לכן השורה הזו מדפיסה דִּי, רווח, ואז מאה.", do=show("i-out1", "ia-h3"),
      say="לכן השורה הזו מדפיסה דִּי, רווח, ואז מאה."),
    P(f"ומכיוון שתו הוא מספר, אפשר לחסר: {m(chr(39) + 'd' + chr(39) + ' - ' + chr(39) + 'a' + chr(39))} הוא מאה פחות תשעים ושבע.",
      do=hide("ic-m1") + show("ic-m2", "ia-h0"),
      say="ומכיוון שתו הוא מספר, אפשר לחסר: דִּי פחות אֵיי, זה מאה פחות תשעים ושבע."),
    P("כלומר שלוש: המרחק של דִּי מתחילת האלפבית.", do=show("i-out2", "i-c1"), hold=0.3),
    P("החשבון הזה על תווים יחזור בכל הקורס, אז שווה לזכור אותו.", do=show("i-c2"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="i-code" class="h">{w_c.code("ic", IDEA_SRC, size=34)}</div>'
         + cs.cells("ia", list("abcd"), size=50, hidden=True, codes=[97, 98, 99, 100], idx=False)
         + '<div class="cs-row" style="gap:30px">' + w_c.out("i-out1", "d 100") + w_c.out("i-out2", "3") + '</div></div>',
   panel=st.card("i-c1", "rule", f"🔑 {m(chr(39) + 'd' + chr(39) + ' - ' + chr(39) + 'a' + chr(39) + ' == 3')}: "
                 "המקום של האות באלפבית, מאפס")
         + st.card("i-c2", "ex", f"{m('%c')} מדפיס אות, {m('%d')} מדפיס את הקוד"))

ex1 = Scene("ex1", "מחרוזת בזיכרון", [
    P(f"עכשיו מחרוזת. ב-סי אין סוג כזה: מחרוזת היא מערך של {m('char')}.", do=show("e1-code"),
      say="עכשיו מחרוזת. בסי אין סוג נתונים כזה: מחרוזת היא מערך של צָ'אר."),
    P(f"כאן הגדרנו מערך של שמונה תאים, ושמנו בו את המילה קֶט.", do=show(*[f"a1-c{k}" for k in range(8)]) + show("e1-m0"),
      say="כאן הגדרנו מערך של שמונה תאים, ושמנו בו את המילה קֶט."),
    P("שלוש האותיות נכנסות לתאים אפס, אחת ושתיים.", do=show("a1-h0", "a1-h1", "a1-h2")),
    P(f"ובתא שלוש יש תו מיוחד: {NUL}, תו שערכו אפס. הוא מסמן איפה המחרוזת נגמרת.",
      do=hide("a1-h0", "a1-h1", "a1-h2") + show("a1-h3", "e1-c1"),
      say=f"ובתא שלוש יש תו מיוחד: {SAY_NUL}, תו שערכו אפס. הוא מסמן איפה המחרוזת נגמרת."),
    P("ומה בשאר התאים? כשהמחרוזת קצרה מהמערך, שאר התאים מתמלאים גם הם באפסים.", do=hide("a1-h3")),
    P(f"עכשיו שתי שאלות שונות. {m('sizeof')} שואל כמה תאים יש במערך כולו.",
      do=hide("e1-m0") + show("e1-m1"), say="עכשיו שתי שאלות שונות. סַייז אוֹף שואל כמה תאים יש במערך כולו."),
    P("התשובה שמונה, כולל כל האפסים.", do=show("a1-all")),
    P(f"ו-{m('strlen')} שואלת כמה תווים יש לפני ה-{NUL} הראשון.",
      say=f"וסְטְר לֶן שואלת כמה תווים יש לפני ה{SAY_NUL} הראשון."),
    P("היא סופרת קֶט, נעצרת בתא שלוש, ומחזירה שלוש.", do=hide("a1-all") + show("a1-h0", "a1-h1", "a1-h2", "a1-r3")),
    P("אז ההדפסה היא שמונה ושלוש: גודל המערך ואורך המחרוזת הם שני מספרים שונים.", do=show("e1-out", "e1-c2"),
      hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="e1-code" class="h">{w_c.code("e1", E1_SRC, size=30)}</div>'
         + cs.cells("a1", E1, size=50, hidden=True)
         + w_c.out("e1-out", "8 3") + '</div>',
   panel=st.card("e1-c1", "rule", f"🔑 כל מחרוזת נגמרת ב-{NUL}, התו שערכו 0")
         + st.card("e1-c2", "ex", f"{m('sizeof(s)')}: כל התאים, כאן 8<br>{m('strlen(s)')}: התווים עד ה-{NUL}, כאן 3"))

ex2 = Scene("ex2", "להזיז את הסוף", [
    P(f"דוגמה שנייה. כשכותבים סוגריים ריקים, המערך מקבל בדיוק את מה שצריך.", do=show("e2-code", "e2-m0"),
      say="דוגמה שנייה. כשכותבים סוגריים מרובעים ריקים, המערך מקבל בדיוק את מה שצריך."),
    P(f"למילה סְפְּרִינְג יש שש אותיות, ועוד {NUL}: שבעה תאים.", do=show(*[f"a2-c{k}" for k in range(7)]) + show("a2-h6"),
      say=f"למילה סְפְּרִינְג יש שש אותיות, ועוד {SAY_NUL}: שבעה תאים."),
    P(f"עכשיו נכתוב {NUL} לתוך תא שלוש, במקום האות אַיי.", do=hide("a2-h6", "e2-m0") + show("e2-m1", "a2-h3") + cs.cset("a2", 3, 0, 1),
      say=f"עכשיו נכתוב {SAY_NUL} לתוך תא שלוש, במקום האות אַיי."),
    P(f"מה ידפיס {m('%s')}? הוא קורא תו אחר תו, ונעצר ב-{NUL} הראשון שהוא פוגש.",
      do=hide("e2-m1") + show("e2-m2"), say=f"מה ידפיס אחוז אֶס? הוא קורא תו אחר תו, ונעצר ב{SAY_NUL} הראשון שהוא פוגש."),
    P("לכן מודפס רק אֶס, פֵּא, רֵיישׁ. והאורך עכשיו שלוש.", do=show("a2-d4", "a2-d5", "a2-d6"),
      say="לכן מודפס רק אֶס, פֵּא, רֵיישׁ. והאורך עכשיו שלוש."),
    P("האותיות אֶן וגִ'י עדיין בזיכרון, אבל אף אחד כבר לא מגיע אליהן.", hold=0.2),
    P(f"ו-{m('sizeof')}? המערך לא התכווץ. הוא עדיין שבעה תאים.", do=show("e2-out", "e2-c1"),
      say="וסַייז אוֹף? המערך לא התכווץ. הוא עדיין שבעה תאים."),
    P(f"החוק: האורך נקבע לפי המקום של ה-{NUL}, לא לפי גודל המערך.", do=show("e2-c2"), hold=0.4,
      say=f"החוק: האורך נקבע לפי המקום של ה{SAY_NUL}, לא לפי גודל המערך."),
], stage='<div class="cc-stack">'
         f'<div id="e2-code" class="h">{w_c.code("e2", E2_SRC, size=28)}</div>'
         + cs.cells("a2", [E2[0], E2[1], E2[2], [E2[3], "\\0"], E2[4], E2[5], E2[6]], size=54, hidden=True)
         + w_c.out("e2-out", "spr 3 7") + '</div>',
   panel=st.card("e2-c1", "ex", f"{m('strlen(s)')} הוא 3, {m('sizeof(s)')} נשאר 7")
         + st.card("e2-c2", "rule", f"🔑 האורך = כמה תווים לפני ה-{NUL} <b>הראשון</b>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: מה מדפיס הקוד?", do=show("x-code")),
    P(f"שני מערכים עם אותה מילה. ל-{m('s')} ביקשנו שנים עשר תאים, ול-{m('t')} לא כתבנו גודל.",
      do=show("xc-m0", "xc-m1"), say="שני מערכים עם אותה מילה. לאֶס ביקשנו שנים עשר תאים, ולטִי לא כתבנו גודל."),
    P(f"נצייר את {m('s')}: ארבע אותיות, ואחריהן שמונה אפסים.", do=hide("xc-m1") + show("xs"),
      say="נצייר את אֶס: ארבע אותיות, ואחריהן שמונה אפסים."),
    P(f"אז {m('sizeof(s)')} הוא שנים עשר, ו-{m('strlen(s)')} הוא ארבע.", do=hide("xc-m0") + show("xc-m2", "x-v1"),
      say="אז סַייז אוֹף של אֶס הוא שנים עשר, וסְטְר לֶן של אֶס הוא ארבע."),
    P(f"עכשיו {m('t')}. הגודל נקבע לפי המילה: ארבע אותיות ועוד {NUL}.", do=hide("xc-m2") + show("xt", "xc-m1"),
      say=f"עכשיו טִי. הגודל נקבע לפי המילה: ארבע אותיות ועוד {SAY_NUL}."),
    P(f"לכן {m('sizeof(t)')} הוא חמש, ו-{m('strlen(t)')} הוא ארבע.", do=hide("xc-m1") + show("xc-m3", "x-v2"),
      say="לכן סַייז אוֹף של טִי הוא חמש, וסְטְר לֶן של טִי הוא ארבע."),
    P("התשובה: שתים עשרה, ארבע, חמש, ארבע.", do=show("q-ok-c"), hold=0.3),
    P(f"המלכודת הראשונה: לשכוח שגם במערך בלי גודל יש תא ל-{NUL}, ולכתוב ארבע במקום חמש.",
      do=show("q-x-b", "q-n-b"), say=f"המלכודת הראשונה: לשכוח שגם במערך בלי גודל יש תא ל{SAY_NUL}, ולכתוב ארבע במקום חמש."),
    P(f"והשנייה: לספור את ה-{NUL} באורך. {m('strlen')} אף פעם לא סופרת אותו.",
      do=show("q-x-a", "q-n-a", "q-x-d"), hold=0.5,
      say=f"והשנייה: לספור את ה{SAY_NUL} באורך. סְטְר לֶן אף פעם לא סופרת אותו."),
], stage='<div class="cc-stack" style="gap:20px">'
         f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=25)}</div>'
         f'<div id="xs" class="h">{cs.cells("xsa", XS, size=34)}</div>'
         f'<div id="xt" class="h">{cs.cells("xta", XT, size=34)}</div>'
         '<div class="cs-row" style="gap:30px">' + w_c.out("x-v1", "12 4") + w_c.out("x-v2", "5 4") + '</div></div>',
   panel=w_c.stem(None, "מה מדפיס הקוד?")
         + st.options("q", OPTS, notes={"b": "שכח את ה-<code>'\\0'</code>", "a": "ספר את ה-<code>'\\0'</code>"}))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {m('char')} הוא מספר. האותיות רצופות, ולכן אפשר לחשב איתן.", do=show("r-1"),
      say="לסיכום: צָ'אר הוא מספר. האותיות רצופות, ולכן אפשר לחשב איתן."),
    P(f"מחרוזת היא מערך של תווים שנגמר ב-{NUL}, התו שערכו אפס.", do=show("r-2"),
      say=f"מחרוזת היא מערך של תווים שנגמר ב{SAY_NUL}, התו שערכו אפס."),
    P(f"{m('sizeof')} סופר את כל תאי המערך, ו-{m('strlen')} סופרת רק עד ה-{NUL} הראשון.", do=show("r-3"),
      say=f"סַייז אוֹף סופר את כל תאי המערך, וסְטְר לֶן סופרת רק עד ה{SAY_NUL} הראשון."),
    P("ומחרוזת באורך n צריכה לפחות n+1 תאים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say="ומחרוזת באורך אֶן צריכה לפחות אֶן ועוד אחד תאים. נתראה בשלב הבא."),
], stage='<div class="cc-stack">' + cs.cells("ra", E1, size=56) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {m('char')} הוא מספר: {m(chr(39) + 'd' + chr(39) + ' - ' + chr(39) + 'a' + chr(39) + ' == 3')}")
         + st.card("r-2", "rule", f"🔑 מחרוזת נגמרת ב-{NUL}")
         + st.card("r-3", "ex", f"{m('sizeof')}: תאים. {m('strlen')}: תווים עד {NUL}")
         + st.card("r-4", "trap", "⚠️ מחרוזת באורך n צריכה n+1 תאים"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S01", "c_strings", "תו הוא מספר, מחרוזת נגמרת ב-'\\0'", SCENES, bank={})
