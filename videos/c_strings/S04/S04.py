# -*- coding: utf-8 -*-
"""S04 · פונקציות string.h והעתקה — video script (build: tools/video/vid.py S04).

Source: courses/c_strings/C04.js (goal: compare, copy and allocate strings correctly; strcpy, strcat, strcmp).
Exam part: an original "find the bugs" question "בסגנון מבחן" (bank={}): smaller(a, b) should return a new copy of
the string that comes first in dictionary order; it compares with b < a (addresses) and allocates strlen(src) bytes
(no room for '\\0'). Fixed version: strcmp(b, a) < 0 and malloc(strlen(src) + 1).
Avoided on purpose (C04 quiz): the abstract "which expression is true when equal" (Q1), "ab" / strcpy "xyz" /
strcat "!" (Q2), the copy() / dup() function with its malloc blank, its line order and its c = s bug (Q3, Q5, Q6:
no one-string copy function is shown), char s[] vs char *s vs const (Q4).
Worked examples (own): strcmp signs on "abc"/"abd", "ab"/"abc", "b"/"abc"; join("sun", "day") with
malloc(strlen(a) + strlen(b) + 1) = 7 bytes, strcpy then strcat -> "sunday".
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


def s_(x):
    return m(D + x + D)


def sgn(a, b):
    return (a > b) - (a < b)


# ---------------------------------------------------------------- ex1: strcmp
assert sgn("abc", "abd") == -1 and sgn("ab", "abc") == -1 and sgn("b", "abc") == 1 and sgn("abc", "abc") == 0
w_c.check("", 'printf("%d %d %d %d", strcmp("abc", "abd") < 0, strcmp("ab", "abc") < 0, strcmp("b", "abc") > 0, '
          'strcmp("abc", "abc") == 0);', "1 1 1 1")
assert ord("c") < ord("d") and 0 < ord("c")

# ---------------------------------------------------------------- ex2: join
JOIN_SRC = """char *join(char *a, char *b) {
    char *c = (char*)malloc(strlen(a) + strlen(b) + 1);
    strcpy(c, a);
    strcat(c, b);
    return c;
}"""
assert len("sun") + len("day") + 1 == 7 and "sun" + "day" == "sunday"
w_c.check(JOIN_SRC, 'char *c = join("sun", "day"); printf("%s %d", c, (int)strlen(c)); free(c);', "sunday 6")
J = [["?", "s"], ["?", "u"], ["?", "n"], ["?", "\\0", "d"], ["?", "a"], ["?", "y"], ["?", "\\0"]]

# ---------------------------------------------------------------- exam (original): find the bugs
BAD_SRC = """char *smaller(char *a, char *b) {
    char *src = a;
    if (b < a)
        src = b;
    char *c = (char*)malloc(strlen(src));
    strcpy(c, src);
    return c;
}"""
GOOD_SRC = BAD_SRC.replace("if (b < a)", "if (strcmp(b, a) < 0)").replace("malloc(strlen(src))", "malloc(strlen(src) + 1)")
assert GOOD_SRC.count("strcmp(b, a) < 0") == 1 and GOOD_SRC.count("strlen(src) + 1") == 1
assert min("pear", "apple") == "apple" and len("apple") + 1 == 6
w_c.check(GOOD_SRC, 'char *c = smaller("pear", "apple"); char *d = smaller("kiwi", "lime"); printf("%s %s", c, d);',
          "apple kiwi")
FIX1 = "if (strcmp(b, a) < 0)"
FIX2 = "malloc(strlen(src) + 1)"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את הפונקציות המוכנות של סי למחרוזות.", say="בסרטון הזה נכיר את הפונקציות המוכנות של סי למחרוזות."),
    P("נשווה מחרוזות, נעתיק ונחבר אותן, ונקצה להן מקום בזיכרון בגודל הנכון."),
    P("ובסוף נמצא שתי שגיאות בפונקציה, בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">S04 · מחרוזות ב-C</div><h1>פונקציות string.h והעתקה</h1>'
         '<p>להשוות, להעתיק ולהקצות מחרוזות נכון: strcpy, strcat, strcmp.</p>', layout="title")

idea = Scene("idea", "ארבע פונקציות", [
    P(f"הקובץ {m('string.h')} נותן פונקציות מוכנות. כל אחת מהן היא בעצם לולאה עד ה-{NUL}.", do=show("i-t"),
      say=f"הקובץ סְטְרִינְג נְקוּדָה אֵייץ' נותן פונקציות מוכנות. כל אחת מהן היא בעצם לולאה עד ה{SAY_NUL}."),
    P(f"{m('strlen')} סופרת תווים. את זה כבר ראינו.", do=show("i-r0"), say="סְטְר לֶן סופרת תווים. את זה כבר ראינו."),
    P(f"{m('strcpy')} מעתיקה מחרוזת אל היעד, כולל ה-{NUL}, ודורסת את מה שהיה שם.", do=show("i-r1"),
      say=f"סְטְר קוֹפִּי מעתיקה מחרוזת אל היעד, כולל ה{SAY_NUL}, ודורסת את מה שהיה שם."),
    P(f"{m('strcat')} מוסיפה מחרוזת אחרי הסוף הנוכחי של היעד.", do=show("i-r2"),
      say="סְטְר קֶט מוסיפה מחרוזת אחרי הסוף הנוכחי של היעד."),
    P(f"ו-{m('strcmp')} משווה לפי סדר המילון: אפס אם שוות, שלילי אם הראשונה קודמת, חיובי אם היא אחרי.",
      do=show("i-r3"), say="וסְטְר קוֹמְפֵּר משווה לפי סדר המילון: אפס אם שוות, שלילי אם הראשונה קודמת, חיובי אם היא אחרי."),
    P("ושימו לב: אף אחת מהן לא בודקת שיש מספיק מקום ביעד. זה התפקיד שלכם.", do=show("i-c1"), hold=0.4),
], stage='<div id="i-t" class="h" style="width:100%"><div class="cc-code" dir="ltr" style="font-size:30px;line-height:1.9">'
         '<div id="i-r0" class="h">strlen(s)       <span class="cc-cm">// chars before \'\\0\'</span></div>'
         '<div id="i-r1" class="h">strcpy(dst, src) <span class="cc-cm">// dst = src</span></div>'
         '<div id="i-r2" class="h">strcat(dst, src) <span class="cc-cm">// dst = dst + src</span></div>'
         '<div id="i-r3" class="h">strcmp(a, b)     <span class="cc-cm">// 0, &lt; 0, &gt; 0</span></div></div></div>',
   panel=st.card("i-c1", "trap", f"⚠️ {m('strcpy')} ו-{m('strcat')} לא בודקות גבולות: היעד חייב מקום גם ל-{NUL}"))

ex1 = Scene("ex1", "השוואה עם strcmp", [
    P(f"איך {m('strcmp')} משווה? היא עוברת תו אחר תו, עד ההבדל הראשון.", do=show("c1"),
      say="איך סְטְר קוֹמְפֵּר משווה? היא עוברת תו אחר תו, עד ההבדל הראשון."),
    P("אֵיי בִּי סִי מול אֵיי בִּי דִּי: שתי האותיות הראשונות שוות.", do=show("ca-h0", "ca-h1", "cb-h0", "cb-h1")),
    P("בתא שתיים, סִי מול דִּי. סִי קטנה יותר, ולכן התוצאה שלילית: הראשונה קודמת.",
      do=hide("ca-h0", "ca-h1", "cb-h0", "cb-h1") + show("ca-r2", "cb-r2", "e1-v1")),
    P(f"ומה אם מחרוזת אחת נגמרת קודם? אֵיי בִּי מול אֵיי בִּי סִי.", do=show("c2")),
    P(f"בתא שתיים, {NUL} מול סִי. ה-{NUL} הוא אפס, הקטן מכולם, ולכן שוב שלילי.",
      do=show("cc-r2", "cd-r2", "e1-v2"), say=f"בתא שתיים, {SAY_NUL} מול סִי. ה{SAY_NUL} הוא אפס, הקטן מכולם, ולכן שוב שלילי."),
    P("ובִּי מול אֵיי בִּי סִי? כבר בתא הראשון בִּי גדולה מאֵיי, ולכן חיובי. האורך לא משנה.",
      do=show("c3", "ce-r0", "cf-r0", "e1-v3")),
    P(f"ואם הן שוות לגמרי, מקבלים אפס. לכן שוויון בודקים כך: {m('strcmp(a, b) == 0')}.",
      do=show("e1-c1"), say="ואם הן שוות לגמרי, מקבלים אפס. לכן שוויון בודקים כך: סְטְר קוֹמְפֵּר שווה שווה אפס."),
    P(f"ולמה לא פשוט סימן שווה שווה בין המחרוזות? כי שם מחרוזת הוא כתובת של מערך.", do=show("e1-c2")),
    P("השוואה כזו בודקת אם זה אותו מערך בזיכרון, ולא אם יש בו אותן אותיות.", hold=0.4),
], stage='<div class="cc-stack" style="gap:18px">'
         + f'<div id="c1" class="h">{cs.row(cs.cells("ca", list("abc") + [Z], size=40), cs.cells("cb", list("abd") + [Z], size=40), w_c.out("e1-v1", "< 0"), gap=34)}</div>'
         + f'<div id="c2" class="h">{cs.row(cs.cells("cc", list("ab") + [Z, ""], size=40), cs.cells("cd", list("abc") + [Z], size=40), w_c.out("e1-v2", "< 0"), gap=34)}</div>'
         + f'<div id="c3" class="h">{cs.row(cs.cells("ce", ["b", Z, "", ""], size=40), cs.cells("cf", list("abc") + [Z], size=40), w_c.out("e1-v3", "> 0"), gap=34)}</div>'
         + '</div>',
   panel=st.card("e1-c1", "rule", f"🔑 תוכן שווה: {m('strcmp(a, b) == 0')}")
         + st.card("e1-c2", "trap", f"⚠️ {m('a == b')} משווה כתובות, לא אותיות"))

ex2 = Scene("ex2", "מחרוזת חדשה", [
    P("עכשיו נבנה מחרוזת חדשה בזיכרון דינמי: החיבור של שתי מחרוזות.", do=show("e2-code")),
    P(f"כמה בתים לבקש? כל התווים של שתיהן, ועוד אחד בשביל ה-{NUL}.", do=show("e2-m1"),
      say=f"כמה בתים לבקש? כל התווים של שתיהן, ועוד אחד בשביל ה{SAY_NUL}."),
    P("סָן ודֵיי: שלוש ועוד שלוש ועוד אחת, שבעה בתים. בהתחלה יש בהם זבל.", do=show(*[f"j-c{k}" for k in range(7)]),
      say="סָן ודֵיי: שלוש ועוד שלוש ועוד אחת, שבעה בתים. בהתחלה יש בהם זבל."),
    P(f"{m('strcpy')} מעתיקה את סָן, וגם את ה-{NUL} שלה.", do=hide("e2-m1") + show("e2-m2")
      + cs.cset("j", 0, 0, 1) + cs.cset("j", 1, 0, 1) + cs.cset("j", 2, 0, 1) + cs.cset("j", 3, 0, 1),
      say=f"סְטְר קוֹפִּי מעתיקה את סָן, וגם את ה{SAY_NUL} שלה."),
    P(f"{m('strcat')} מוצאת את ה-{NUL}, וכותבת ממנו את דֵיי, עם סימן סוף חדש.",
      do=hide("e2-m2") + show("e2-m3") + cs.cset("j", 3, 1, 2) + cs.cset("j", 4, 0, 1) + cs.cset("j", 5, 0, 1) + cs.cset("j", 6, 0, 1),
      say=f"סְטְר קֶט מוצאת את ה{SAY_NUL}, וכותבת את דֵיי החל ממנו, עם {SAY_NUL} חדש בסוף."),
    P("התוצאה: סַנְדֵיי, שש אותיות בשבעה בתים. בדיוק.", do=hide("e2-m3") + show("j-all", "e2-c1"),
      say="התוצאה: סַנְדֵיי, שש אותיות בשבעה בתים. בדיוק."),
    P(f"בלי הפלוס אחת, ה-{NUL} היה נכתב בית אחד אחרי הזיכרון שקיבלנו.", do=show("e2-c2"),
      say=f"בלי הפלוס אחת, ה{SAY_NUL} היה נכתב בית אחד אחרי הזיכרון שקיבלנו."),
    P("ואז הקוד אולי ירוץ פעם אחת, ויקרוס בפעם אחרת. זו שגיאה גם אם לא רואים אותה.", hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="e2-code" class="h">{w_c.code("e2", JOIN_SRC, size=27)}</div>'
         + cs.cells("j", J, size=50, hidden=True) + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 מחרוזת באורך n צריכה {m('n + 1')} בתים")
         + st.card("e2-c2", "trap", f"⚠️ בלי {m('+ 1')}: ה-{NUL} נכתב מחוץ להקצאה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: הפונקציה אמורה להחזיר עותק חדש של המחרוזת שקודמת במילון. יש בה שתי שגיאות.",
      do=show("x-code")),
    P(f"נריץ בראש על פֵּייר ואַפֶּל. אַפֶּל קודמת, אז היא זו שצריכה לחזור.",
      say="נריץ בראש על פֵּייר ואַפֶּל. אַפֶּל קודמת, אז היא זו שצריכה לחזור."),
    P(f"שגיאה ראשונה: {m('b < a')}. זה משווה את הכתובות של המחרוזות, ולא את התוכן שלהן.",
      do=show("xc-x2", "x-b1"), say="שגיאה ראשונה: בִּי קטן מאֵיי. זה משווה את הכתובות של המחרוזות, ולא את התוכן שלהן."),
    P("התוצאה תלויה במקום שהמחרוזות קיבלו בזיכרון, לא באותיות. התיקון: סְטְר קוֹמְפֵּר קטן מאפס.",
      do=show("x-f1"), say="התוצאה תלויה במקום שהמחרוזות קיבלו בזיכרון, לא באותיות. התיקון: סְטְר קוֹמְפֵּר קטן מאפס."),
    P(f"שגיאה שנייה: ההקצאה. אַפֶּל היא חמש אותיות, וביקשנו רק חמישה בתים.",
      do=show("xc-x4", "x-b2"), say="שגיאה שנייה: ההקצאה. אַפֶּל היא חמש אותיות, וביקשנו רק חמישה בתים."),
    P(f"אבל {m('strcpy')} כותבת שישה: חמש אותיות ועוד {NUL}. התיקון: פלוס אחת.",
      do=show("x-f2"), say=f"אבל סְטְר קוֹפִּי כותבת שישה: חמש אותיות ועוד {SAY_NUL}. התיקון: פלוס אחת."),
    P("עם שני התיקונים, הפונקציה מחזירה עותק חדש של אַפֶּל.", do=show("x-ok"), hold=0.3,
      say="עם שני התיקונים, הפונקציה מחזירה עותק חדש של אַפֶּל."),
    P("המלכודת: שתי השגיאות האלה עוברות קומפילציה, ולפעמים אפילו נותנות תשובה נכונה. לכן מחפשים אותן בעין.",
      do=show("x-c3"), hold=0.5),
], stage='<div class="cc-stack">'
         f'<div id="x-code" class="h">{w_c.code("xc", BAD_SRC, size=27)}</div>'
         f'<div id="x-f1" class="h">{w_c.out("x-f1o", FIX1, hidden=False, size=26)}</div>'
         + f'<div id="x-f2" class="h">{w_c.out("x-f2o", FIX2, hidden=False, size=26)}</div>'
         + f'<div id="x-ok" class="h">{w_c.out("x-oko", "smaller(" + D + "pear" + D + ", " + D + "apple" + D + ") -> " + D + "apple" + D, hidden=False, size=24)}</div>'
         + '</div>',
   panel=w_c.stem(None, f"{m('smaller(a, b)')} אמורה להחזיר עותק חדש של המחרוזת שקודמת במילון. מצאו שתי שגיאות.")
         + st.card("x-b1", "trap", f"⚠️ {m('b < a')}: השוואת כתובות")
         + st.card("x-b2", "trap", f"⚠️ {m('malloc(strlen(src))')}: אין מקום ל-{NUL}")
         + st.card("x-c3", "rule", "🔑 שתי השגיאות עוברות קומפילציה"))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: {m('strcpy')} מעתיקה, {m('strcat')} מוסיפה בסוף, ושתיהן סומכות על מקום ביעד.", do=show("r-1"),
      say="לסיכום: סְטְר קוֹפִּי מעתיקה, סְטְר קֶט מוסיפה בסוף, ושתיהן סומכות על כך שיש מקום ביעד."),
    P(f"{m('strcmp')} משווה תוכן לפי סדר המילון, ואפס פירושו שוות.", do=show("r-2"),
      say="סְטְר קוֹמְפֵּר משווה תוכן לפי סדר המילון, ואפס פירושו שהן שוות."),
    P("סימן שווה שווה בין מחרוזות משווה כתובות, לא אותיות.", do=show("r-3")),
    P(f"וכשמקצים מחרוזת, תמיד מוסיפים בית אחד ל-{NUL}. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say=f"וכשמקצים מחרוזת, תמיד מוסיפים בית אחד ל{SAY_NUL}. נתראה בשלב הבא."),
], stage='<div class="cc-stack">' + w_c.code("rc", JOIN_SRC, size=27) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {m('strcpy')}: דורסת. {m('strcat')}: מוסיפה")
         + st.card("r-2", "rule", f"🔑 {m('strcmp(a, b) == 0')}: אותו תוכן")
         + st.card("r-3", "trap", f"⚠️ {m('a == b')}: אותה כתובת")
         + st.card("r-4", "ex", f"הקצאה: אורך ועוד 1 בשביל {NUL}"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S04", "c_strings", "פונקציות string.h והעתקה", SCENES, bank={})
