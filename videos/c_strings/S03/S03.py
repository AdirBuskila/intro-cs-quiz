# -*- coding: utf-8 -*-
"""S03 · אותיות וספרות כמספרים — video script (build: tools/video/vid.py S03).

Source: courses/c_strings/C03.js (goal: range checks on characters, digit to value, letter to index, a number built
from a string). Exam part: an original question "בסגנון מבחן" (bank={}): write int toNum(char *s) for a string of
digits that may start with '-'; traced on "-305", with the trap of forgetting to skip the sign (returns 2695).
Avoided on purpose (C03 quiz): '7' - '0' + 1 (Q1), 'a' + 3 / 'z' - 2 (Q2), isDigit and its four ranges (Q3),
toUpper and c - 'a' + 'A' (Q4: no case conversion is shown at all), toInt and its order / its missing - '0' bug
(Q5, Q6: the loop here is a different function, with a pointer, and the "no - '0'" bug is not shown), "472".
Worked examples (own): upperIndex(c) with the range 'A'..'Z': 'H' -> 7, 'Z' -> 25, 'h' -> -1, '7' -> -1;
"4096" -> 4096 by v = v * 10 + (*p - '0'): 4, 40, 409, 4096.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"                                  # the terminator cell (no backslash inside f-strings)

Q = chr(39)


def ch(c):
    return m(Q + c + Q)


# ---------------------------------------------------------------- ex1: upperIndex
UP_SRC = """int upperIndex(char c) {
    if (c >= 'A' && c <= 'Z')
        return c - 'A';
    return -1;
}"""


def up_py(c):
    return ord(c) - 65 if 65 <= ord(c) <= 90 else -1


assert [up_py(c) for c in "HZh7"] == [7, 25, -1, -1] and ord("H") == 72 and ord("h") == 104 and ord("Z") == 90
w_c.check(UP_SRC, 'printf("%d %d %d %d", upperIndex(' + "'H'), upperIndex('Z'), upperIndex('h'), upperIndex('7'));",
          "7 25 -1 -1")
LET = list("ABCDEFGH")
assert [ord(c) for c in LET] == list(range(65, 73))

# ---------------------------------------------------------------- ex2: "4096"
NUM_SRC = """char *p = "4096";
int v = 0;
while (*p) {
    v = v * 10 + (*p - '0');
    p++;
}"""
vals = [0]
for d in "4096":
    vals.append(vals[-1] * 10 + (ord(d) - 48))
assert vals == [0, 4, 40, 409, 4096] and [ord(d) for d in "4096"] == [52, 48, 57, 54]
w_c.check("", NUM_SRC + ' printf("%d", v);', "4096")

# ---------------------------------------------------------------- exam (original)
X_SRC = """int toNum(char *s) {
    int sign = 1, v = 0, i = 0;
    if (s[0] == '-') {
        sign = -1;
        i = 1;
    }
    for (; s[i] != '\\0'; i++)
        v = v * 10 + (s[i] - '0');
    return sign * v;
}"""


def to_num(s, skip=True):
    sign, v, i = 1, 0, 0
    if s[0] == "-":
        sign = -1
        i = 1 if skip else 0
    while i < len(s):
        v = v * 10 + (ord(s[i]) - 48)
        i += 1
    return sign * v


assert to_num("-305") == -305 and to_num("72") == 72 and to_num("0") == 0
assert to_num("-305", skip=False) == 2695 and ord("-") - ord("0") == -3       # the sign read as a "digit" -3
BUG = X_SRC.replace("        i = 1;\n", "")
w_c.check(X_SRC, 'printf("%d %d %d", toNum("-305"), toNum("72"), toNum("0"));', "-305 72 0")
w_c.check(BUG, 'printf("%d", toNum("-305"));', "2695")
TR = [0, 3, 30, 305]
v = 0
for k, d in enumerate("305"):
    v = v * 10 + int(d)
    assert v == TR[k + 1]

OK_TXT = 'toNum("-305") == -305'
BAD_TXT = 'toNum("-305") == 2695'

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בשלב הקודם ראינו שתו הוא מספר. עכשיו נעשה עם זה חשבון."),
    P("נבדוק אם תו הוא אות גדולה, נמצא את המקום שלה באלפבית, ונבנה מספר מתוך מחרוזת של ספרות."),
    P("ובסוף נפתור שאלה בסגנון מבחן: מחרוזת עם סימן מינוס.", hold=0.4),
], stage='<div class="kicker">S03 · מחרוזות ב-C</div><h1>אותיות וספרות כמספרים</h1>'
         '<p>בדיקת טווח של תווים, ספרה לערך, אות לאינדקס, ומספר ממחרוזת.</p>', layout="title")

idea = Scene("idea", "אות גדולה ואינדקס", [
    P(f"האותיות הגדולות ברצף בטבלה: {ch('A')} הוא 65, {ch('B')} הוא 66, וכך הלאה.",
      do=show(*[f"ia-c{k}" for k in range(8)]) + show(*[f"ia-n{k}" for k in range(8)]),
      say="האותיות הגדולות יושבות ברצף בטבלה: אֵיי גדולה היא שישים וחמש, בִּי גדולה שישים ושש, וכך הלאה."),
    P("לכן תו הוא אות גדולה אם הוא בין אֵיי גדולה לזֶד גדולה, כולל שני הקצוות.", do=show("i-code", "ic-m1"),
      say="לכן תו הוא אות גדולה אם הוא בין אֵיי גדולה לזֶד גדולה, כולל שני הקצוות."),
    P(f"ושני התנאים חייבים להתקיים יחד: גם גדול או שווה, וגם קטן או שווה. לכן {m('&&')}.",
      do=show("i-c1"), say="ושני התנאים חייבים להתקיים יחד: גם גדול או שווה, וגם קטן או שווה. לכן וגם, שני אמפרסנדים."),
    P(f"ואם זו אות גדולה, {m('c - ' + Q + 'A' + Q)} הוא המקום שלה באלפבית, מאפס.", do=hide("ic-m1") + show("ic-m2"),
      say="ואם זו אות גדולה, סִי פחות אֵיי גדולה הוא המקום שלה באלפבית, מאפס."),
    P(f"למשל {ch('H')}: שבעים ושתיים פחות שישים וחמש, שבע. ובאמת, אֵייץ' בתא שבע.", do=show("ia-h7", "i-c2"),
      say="למשל אֵייץ' גדולה: שבעים ושתיים פחות שישים וחמש, שבע. ובאמת, אֵייץ' בתא שבע."),
    P(f"ומה עם {ch('h')} קטנה? הקוד שלה מאה וארבע, מחוץ לטווח, ולכן מוחזר מינוס אחת.",
      do=hide("ic-m2") + show("ic-m3", "i-c3"),
      say="ומה עם אֵייץ' קטנה? הקוד שלה מאה וארבע, מחוץ לטווח, ולכן מוחזר מינוס אחת."),
    P(f"גם הספרה {ch('7')} מחוץ לטווח: היא אות? לא. מינוס אחת.", hold=0.4,
      say="גם התו שבע מחוץ לטווח. האם הוא אות גדולה? לא. מינוס אחת."),
], stage='<div class="cc-stack">'
         f'<div id="i-code" class="h">{w_c.code("ic", UP_SRC, size=32)}</div>'
         + cs.cells("ia", LET, size=46, hidden=True, codes=list(range(65, 73))) + '</div>',
   panel=st.card("i-c1", "rule", f"🔑 טווח: {m('c >= ' + Q + 'A' + Q + ' && c <= ' + Q + 'Z' + Q)}")
         + st.card("i-c2", "ex", f"{m(Q + 'H' + Q + ' - ' + Q + 'A' + Q + ' == 7')}")
         + st.card("i-c3", "trap", f"⚠️ {ch('h')} הוא 104: לא בטווח של הגדולות"))

ex2 = Scene("ex2", "ממחרוזת למספר", [
    P(f"עכשיו ספרות. גם הן ברצף: {ch('0')} הוא ארבעים ושמונה, ו-{ch('4')} הוא חמישים ושתיים.",
      do=show("e2-arr") + show(*[f"a2-n{k}" for k in range(4)]),
      say="עכשיו ספרות. גם הן ברצף: התו אפס הוא ארבעים ושמונה, והתו ארבע הוא חמישים ושתיים."),
    P(f"לכן הערך של ספרה הוא התו פחות {ch('0')}: חמישים ושתיים פחות ארבעים ושמונה, ארבע.", do=show("e2-c1"),
      say="לכן הערך של ספרה הוא התו פחות התו אפס: חמישים ושתיים פחות ארבעים ושמונה, ארבע."),
    P("ואיך בונים מספר שלם? קוראים משמאל לימין. בכל ספרה, כופלים את מה שנצבר בעשר, ומוסיפים את הספרה.",
      do=show("e2-code", "e2-m3", "v2")),
    P("מתחילים באפס. אחרי הספרה ארבע: אפס כפול עשר ועוד ארבע, ארבע.", do=cs.mv("a2", "p", None, 0) + cs.kset("v2", 0, 0, 1)),
    P("אחרי אפס: ארבע כפול עשר, ארבעים.", do=cs.mv("a2", "p", 0, 1) + cs.kset("v2", 0, 1, 2)),
    P("אחרי תשע: ארבע מאות ותשע.", do=cs.mv("a2", "p", 1, 2) + cs.kset("v2", 0, 2, 3)),
    P("ואחרי שש: ארבעת אלפים תשעים ושש.", do=cs.mv("a2", "p", 2, 3) + cs.kset("v2", 0, 3, 4)),
    P("הכפל בעשר מזיז את מה שכבר נצבר מקום אחד שמאלה, ומפנה מקום לספרה החדשה.", do=show("e2-c2"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="e2-code" class="h">{w_c.code("e2", NUM_SRC, size=30)}</div>'
         + cs.row(f'<div id="e2-arr" class="h">{cs.cells("a2", list("4096") + [Z], size=50, codes=[52, 48, 57, 54, 0], ptrs=("p",))}</div>',
                  cs.counters("v2", ["v"], [vals], size=44, hidden=True, width=150), gap=50) + '</div>',
   panel=st.card("e2-c1", "rule", f"🔑 ערך של ספרה: {m('c - ' + Q + '0' + Q)}")
         + st.card("e2-c2", "ex", m("0 → 4 → 40 → 409 → 4096")))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: כתבו פונקציה שמקבלת מחרוזת של ספרות, שאולי מתחילה במינוס, ומחזירה את המספר."),
    P("נתחיל מהסימן. אם התו הראשון הוא מינוס, שומרים סימן שלילי, ומתחילים לקרוא מתא אחת.",
      do=show("x-code", "xc-m2", "xc-m3", "xc-m4")),
    P("משם זו בדיוק הלולאה שראינו: כופלים בעשר ומוסיפים ספרה.", do=hide("xc-m2", "xc-m3", "xc-m4") + show("xc-m6", "xc-m7")),
    P("ובסוף מכפילים בסימן.", do=hide("xc-m6", "xc-m7") + show("xc-m8")),
    P("נריץ על מינוס שלוש מאות וחמש. הסימן מינוס אחת, והקריאה מתחילה בספרה שלוש.",
      do=hide("xc-m8") + show("xarr") + cs.mv("xa", "i", None, 1) + show("xa-d0")),
    P("שלוש, שלושים, שלוש מאות וחמש. ובסוף, כפול מינוס אחת: מינוס שלוש מאות וחמש.",
      do=cs.mv("xa", "i", 1, 3) + show("x-t1", "x-ok"), hold=0.3),
    P("המלכודת: לשכוח לדלג על המינוס, ולהתחיל את הלולאה מתא אפס.", do=show("xc-x4", "x-t2")),
    P("אז גם המינוס נקרא כספרה: ארבעים וחמש פחות ארבעים ושמונה, מינוס שלוש.", do=show("xa-r0")),
    P("החשבון יוצא מינוס אלפיים שש מאות תשעים וחמש, ואחרי הכפל בסימן, מספר חיובי ושגוי.",
      do=show("x-bad")),
    P("לכן תמיד מריצים את הפתרון ביד על הדוגמה, ובמיוחד על מקרה הקצה של הסימן.", do=show("x-c3"), hold=0.5),
], stage='<div class="cc-stack" style="gap:20px">'
         f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=25)}</div>'
         f'<div id="xarr" class="h">{cs.cells("xa", list("-305") + [Z], size=40, ptrs=("i",))}</div>'
         + cs.row(f'<div id="x-ok" class="h">{w_c.out("x-okb", OK_TXT, hidden=False, size=26)}</div>',
                  f'<div id="x-bad" class="h">{w_c.out("x-badb", BAD_TXT, hidden=False, size=26)}</div>', gap=24) + '</div>',
   panel=w_c.stem(None, f"כתבו {m('int toNum(char *s)')}: מחרוזת ספרות, אולי עם {ch('-')} בהתחלה. למשל "
                  f"{m(chr(34) + '-305' + chr(34))} נותנת 305-.", )
         + st.card("x-t1", "ex", m("v: 3 → 30 → 305"))
         + st.card("x-t2", "trap", f"⚠️ בלי {m('i = 1')} המינוס נקרא כ-{m(Q + '-' + Q + ' - ' + Q + '0' + Q + ' == -3')}")
         + st.card("x-c3", "rule", "🔑 מריצים ביד על הדוגמה, כולל מקרה הקצה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: אותיות וספרות הן רצפים בטבלה, ולכן בודקים טווח עם שני תנאים וגם.", do=show("r-1")),
    P(f"המקום של אות גדולה הוא {m('c - ' + Q + 'A' + Q)}, והערך של ספרה הוא {m('c - ' + Q + '0' + Q)}.", do=show("r-2"),
      say="המקום של אות גדולה הוא סִי פחות אֵיי גדולה, והערך של ספרה הוא סִי פחות התו אפס."),
    P("מספר ממחרוזת: כופלים בעשר ומוסיפים ספרה, משמאל לימין.", do=show("r-3")),
    P("ומקרי קצה, כמו סימן מינוס, מטפלים בהם לפני הלולאה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", NUM_SRC, size=34) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 טווח: שני תנאים עם {m('&&')}")
         + st.card("r-2", "rule", f"🔑 {m('c - ' + Q + 'A' + Q)}: מקום. {m('c - ' + Q + '0' + Q)}: ערך")
         + st.card("r-3", "ex", m("v = v * 10 + digit"))
         + st.card("r-4", "trap", "⚠️ סימן: מטפלים בו לפני הלולאה"))

SCENES = [title, idea, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S03", "c_strings", "אותיות וספרות כמספרים", SCENES, bank={})
