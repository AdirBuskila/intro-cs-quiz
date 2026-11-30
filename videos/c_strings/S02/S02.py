# -*- coding: utf-8 -*-
"""S02 · לעבור על מחרוזת — video script (build: tools/video/vid.py S02).

Source: courses/c_strings/C02.js (goal: a loop that walks a string and counts characters, and what strlen costs).
Exam part: an original question "בסגנון מבחן" (bank={}): f(s) adds strlen(s + i) for every i; what does f("abcd")
return (10) and what is its time complexity (O(n^2), although the loop condition itself is s[i] != '\\0').
Avoided on purpose (C02 quiz): countChar / "mississippi" (Q1), myStrlen (Q2), countSpaces and the = / == bug (Q3),
"abc" with i <= strlen (Q4), the count() loop with i < strlen(s) (Q5). The plan's "count spaces" example was replaced
by counting dots, so the spaces function of Q3 never appears.
Worked examples (own): countDots("x.y..z") = 3, traced cell by cell; a loop that replaces spaces by '_' with
i < strlen(s) in its condition: about n*n steps (n = 1000 -> about a million) and the fix (len once / s[i] != '\\0').
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"                                  # the terminator cell (no backslash inside f-strings)

NUL = m("'\\0'")
SAY_NUL = "בֶּקְסְלֶש אפס"

LOOP_SRC = """for (int i = 0; s[i] != '\\0'; i++) {
    // use s[i]
}"""
PTR_SRC = """while (*s) {
    // use *s
    s++;
}"""

# ---------------------------------------------------------------- ex1: countDots
DOTS_SRC = """int countDots(char *s) {
    int n = 0;
    for (int i = 0; s[i] != '\\0'; i++)
        if (s[i] == '.')
            n++;
    return n;
}"""
WORD = "x.y..z"
seen = []
n = 0
for ch in WORD:
    if ch == ".":
        n += 1
    seen.append(n)
assert seen == [0, 1, 1, 2, 3, 3] and n == 3
w_c.check(DOTS_SRC, 'printf("%d %d", countDots("x.y..z"), countDots(""));', "3 0")
E1 = list(WORD) + [Z]

# ---------------------------------------------------------------- ex2: strlen in the condition
SLOW_SRC = """for (int i = 0; i < strlen(s); i++)
    if (s[i] == ' ')
        s[i] = '_';"""
FAST_SRC = """int len = strlen(s);
for (int i = 0; i < len; i++)
    if (s[i] == ' ')
        s[i] = '_';"""
w_c.check("", 'char s[] = "to be or"; ' + SLOW_SRC + ' printf("%s ", s); char t[] = "a b"; { char *s = t; '
          + FAST_SRC + ' } printf("%s", t);', "to_be_or a_b")


def slow_steps(n):           # every check of the condition walks the whole string: n + 1 checks, n chars each
    return (n + 1) * n


assert slow_steps(1000) == 1_001_000 and slow_steps(1000) // 1000 == 1001   # about a million, vs a thousand

# ---------------------------------------------------------------- exam (original)
F_SRC = """int f(char *s) {
    int total = 0;
    for (int i = 0; s[i] != '\\0'; i++)
        total += strlen(s + i);
    return total;
}"""


def f_py(s):
    return sum(len(s[i:]) for i in range(len(s)))


def f_steps(n):              # strlen(s + i) walks n - i characters
    return sum(n - i for i in range(n))


assert f_py("abcd") == 4 + 3 + 2 + 1 == 10
assert all(f_steps(n) == n * (n + 1) // 2 for n in range(50))
w_c.check(F_SRC, 'printf("%d %d", f("abcd"), f("x"));', "10 1")
OPTS = [("a", m("O(n)")), ("b", m("O(n²)")), ("c", m("O(n log n)")), ("d", m("O(1)"))]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב את הלולאה הכי חשובה בקורס: לולאה שעוברת על מחרוזת."),
    P("נספור איתה תווים, ונבין כמה זמן עולה הפונקציה סְטְר לֶן.", say="נספור איתה תווים, ונבין כמה זמן עולה הפונקציה סְטְר לֶן."),
    P("ובסוף נפתור שאלה בסגנון מבחן על סיבוכיות.", hold=0.4),
], stage='<div class="kicker">S02 · מחרוזות ב-C</div><h1>לעבור על מחרוזת</h1>'
         '<p>לולאה שעוברת על מחרוזת וסופרת תווים, ומה עולה strlen.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P(f"איך יודעים איפה מחרוזת נגמרת? לפי ה-{NUL}. לא צריך לדעת את האורך מראש.",
      say=f"איך יודעים איפה מחרוזת נגמרת? לפי ה{SAY_NUL}. לא צריך לדעת את האורך מראש."),
    P(f"לכן הלולאה מתחילה מאינדקס אפס, ורצה כל עוד התו הנוכחי הוא לא {NUL}.", do=show("i-code", "ic-m0"),
      say=f"לכן הלולאה מתחילה מאינדקס אפס, ורצה כל עוד התו הנוכחי הוא לא {SAY_NUL}."),
    P(f"התנאי הזה עוצר בדיוק בסוף, ולא יוצא מהמערך.", do=show("i-c1")),
    P(f"ואותה לולאה אפשר לכתוב גם עם מצביע: כל עוד {m('*s')} הוא לא אפס, מתקדמים.",
      do=hide("ic-m0") + show("i-code2", "i-c2"),
      say="ואותה לולאה אפשר לכתוב גם עם מצביע: כל עוד הכוכבית אֶס היא לא אפס, מתקדמים צעד."),
    P("שתי הצורות עושות אותו דבר. בסרטון הזה נשתמש באינדקס.", hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="i-code" class="h">{w_c.code("ic", LOOP_SRC, size=32)}</div>'
         f'<div id="i-code2" class="h">{w_c.code("ic2", PTR_SRC, size=32)}</div>'
         '</div>',
   panel=st.card("i-c1", "rule", f"🔑 עוצרים כשפוגשים {NUL}")
         + st.card("i-c2", "ex", f"{m('*s')} הוא 0 בדיוק בסוף המחרוזת"))

STEPS = [(0, "x", None), (1, ".", (0, 1)), (2, "y", None), (3, ".", (1, 2)), (4, ".", (2, 3)), (5, "z", None)]


def step_do(k, inc):
    d = cs.mv("a1", "i", k - 1 if k else None, k)
    if inc:
        d += cs.kset("n1", 0, *inc)
    return d


ex1 = Scene("ex1", "דוגמה: ספירה", [
    P("נספור כמה נקודות יש במחרוזת. המתכון: מאפסים מונה, עוברים על כל התווים, ומעלים את המונה בכל התאמה.",
      do=show("e1-code")),
    P(f"המונה {m('n')} מתחיל באפס, ו-{m('i')} מתחיל בתא הראשון: אִקְס. זו לא נקודה.",
      do=show("e1-m1", "n1") + step_do(0, None), say="המונה אֶן מתחיל באפס, ואַיי מתחיל בתא הראשון: אִקְס. זו לא נקודה."),
    P(f"תא אחת: נקודה. המונה עולה לאחת.", do=hide("e1-m1") + show("e1-m3", "e1-m4") + step_do(1, (0, 1))),
    P(f"תא שתיים: וַואי, מדלגים. תאים שלוש וארבע: שתי נקודות, והמונה מגיע לשלוש.",
      do=step_do(2, None) + cs.mv("a1", "i", 2, 4) + cs.kset("n1", 0, 1, 3)),
    P("תא חמש: זֶד, לא נקודה.", do=step_do(5, None)),
    P(f"תא שש הוא {NUL}. התנאי נכשל, והלולאה נעצרת.", do=hide("e1-m3", "e1-m4") + show("e1-m2", "a1-r6") + cs.mv("a1", "i", 5, 6),
      say=f"תא שש הוא {SAY_NUL}. התנאי נכשל, והלולאה נעצרת."),
    P("הפונקציה מחזירה שלוש.", do=hide("e1-m2") + show("e1-m5", "e1-c1"), hold=0.3),
    P("שימו לב: עברנו על כל תו פעם אחת בדיוק. זמן הריצה ליניארי באורך המחרוזת.", do=show("e1-c2"), hold=0.4),
], stage='<div class="cc-stack">'
         f'<div id="e1-code" class="h">{w_c.code("e1", DOTS_SRC, size=28)}</div>'
         + cs.row(cs.cells("a1", E1, size=48, ptrs=("i",)), cs.counters("n1", ["n"], [[0, 1, 2, 3]], size=44, hidden=True), gap=50)
         + '</div>',
   panel=st.card("e1-c1", "ex", f"{m('countDots(' + chr(34) + 'x.y..z' + chr(34) + ')')} מחזירה 3")
         + st.card("e1-c2", "rule", "🔑 מונה מאופס, מעבר אחד, ועלייה בכל התאמה"))

ex2 = Scene("ex2", "כמה עולה strlen", [
    P(f"ומה עם {m('strlen')}? היא עושה בדיוק את אותה לולאה: סופרת תווים עד ה-{NUL}.",
      say=f"ומה עם סְטְר לֶן? היא עושה בדיוק את אותה לולאה: סופרת תווים עד ה{SAY_NUL}."),
    P("לכן היא לא חינם: במחרוזת באורך אֶן, היא עושה אֶן צעדים.", do=show("e2-c1")),
    P("עכשיו הלולאה הזו: היא מחליפה כל רווח בקו תחתון. אבל תסתכלו על התנאי.", do=show("e2-code", "e2s-m0")),
    P(f"התנאי נבדק לפני כל סיבוב. ובכל בדיקה, {m('strlen')} עוברת שוב על כל המחרוזת.",
      say="התנאי נבדק לפני כל סיבוב. ובכל בדיקה, סְטְר לֶן עוברת שוב על כל המחרוזת."),
    P("כמעט אֶן בדיקות, כפול אֶן צעדים בכל בדיקה: בערך אֶן בריבוע.", do=show("e2-c2")),
    P("במחרוזת של אלף תווים, זה בערך מיליון צעדים, במקום אלף.", do=show("e2-c3"), hold=0.3),
    P("התיקון: מחשבים את האורך פעם אחת, לפני הלולאה, ושומרים אותו במשתנה.", do=hide("e2s-m0") + show("e2-fast", "e2f-m0")),
    P(f"או פשוט בודקים {m(chr(39) + chr(92) + '0' + chr(39))}, כמו קודם. ככה הלולאה חוזרת להיות ליניארית.",
      do=show("e2-c4"), hold=0.4, say=f"או פשוט בודקים את ה{SAY_NUL}, כמו קודם. ככה הלולאה חוזרת להיות ליניארית."),
], stage='<div class="cc-stack">'
         f'<div id="e2-code" class="h">{w_c.code("e2s", SLOW_SRC, size=30, title="איטי")}</div>'
         f'<div id="e2-fast" class="h">{w_c.code("e2f", FAST_SRC, size=30, title="מהיר")}</div></div>',
   panel=st.card("e2-c1", "rule", f"🔑 {m('strlen(s)')} עולה n צעדים")
         + st.card("e2-c2", "trap", f"⚠️ {m('strlen')} בתנאי הלולאה: n בדיקות × n צעדים")
         + st.card("e2-c3", "ex", "n = 1000: בערך 1,000,000 צעדים במקום 1,000")
         + st.card("e2-c4", "rule", "🔑 אורך פעם אחת לפני הלולאה, או תנאי על <code>'\\0'</code>"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: מה מחזירה {m('f')} על אֵיי בִּי סִי דִּי, ומה סיבוכיות הזמן שלה?", do=show("x-code"),
      say="שאלה בסגנון מבחן: מה מחזירה אֶף על המחרוזת אֵיי בִּי סִי דִּי, ומה סיבוכיות הזמן שלה?"),
    P(f"{m('s + i')} היא המחרוזת שמתחילה בתא {m('i')}: הסוף של המחרוזת, מהמקום הזה והלאה.", do=show("xc-m3"),
      say="אֶס ועוד אַיי היא המחרוזת שמתחילה בתא אַיי: הסוף של המחרוזת, מהמקום הזה והלאה."),
    P(f"כש-{m('i')} אפס, האורך ארבע. אחר כך שלוש, שתיים, ואחת.",
      do=show("xr0", "xr1", "xr2", "xr3"), say="כשאַיי אפס, האורך ארבע. אחר כך שלוש, שתיים, ואחת."),
    P("לכן הפונקציה מחזירה ארבע ועוד שלוש ועוד שתיים ועוד אחת: עשר.", do=show("x-c1"), hold=0.2),
    P(f"ועכשיו הזמן. התנאי של הלולאה בודק רק {m(chr(39) + chr(92) + '0' + chr(39))}, וזה זול.",
      do=hide("xc-m3") + show("xc-m2"), say=f"ועכשיו הזמן. התנאי של הלולאה בודק רק {SAY_NUL}, וזה זול."),
    P(f"אבל בתוך הלולאה יש {m('strlen')}, והיא עוברת על כל הסוף של המחרוזת.",
      do=hide("xc-m2") + show("xc-m3"), say="אבל בתוך הלולאה יש סְטְר לֶן, והיא עוברת על כל הסוף של המחרוזת."),
    P("אֶן צעדים, ואז אֶן פחות אחת, וכן הלאה עד אחת: בערך חצי אֶן בריבוע.", do=show("x-c2")),
    P("ולכן הסיבוכיות היא אֶן בריבוע.", do=show("q-ok-b"), hold=0.3),
    P(f"המלכודת: לראות תנאי על {m(chr(39) + chr(92) + '0' + chr(39))} ולהגיד ליניארי. תמיד בודקים גם מה קורה בתוך הלולאה.",
      do=show("q-x-a", "q-n-a"), hold=0.5,
      say=f"המלכודת: לראות תנאי על {SAY_NUL} ולהגיד ליניארי. תמיד בודקים גם מה קורה בתוך הלולאה."),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="x-code" class="h">{w_c.code("xc", F_SRC, size=28)}</div>'
         '<div class="cc-out" dir="ltr" style="font-size:28px;line-height:1.5">'
         + "".join(f'<div id="xr{i}" class="h">strlen(s + {i}) = {4 - i}   <span style="color:#7c84b8">"{"abcd"[i:]}"</span></div>'
                   for i in range(4)) + '</div></div>',
   panel=w_c.stem(None, f"מה מחזירה {m('f(' + chr(34) + 'abcd' + chr(34) + ')')}, ומה סיבוכיות הזמן של {m('f')}?")
         + st.card("x-c1", "ex", m("4 + 3 + 2 + 1 = 10"))
         + st.card("x-c2", "rule", m("n + (n-1) + ... + 1 = n(n+1)/2"))
         + st.options("q", OPTS, notes={"a": "המלכודת"}))

recap = Scene("recap", "סיכום", [
    P(f"לסיכום: עוברים על מחרוזת עד ה-{NUL}, בלי לדעת את האורך מראש.", do=show("r-1"),
      say=f"לסיכום: עוברים על מחרוזת עד ה{SAY_NUL}, בלי לדעת את האורך מראש."),
    P("כדי לספור: מונה מאופס, ועלייה באחת בכל תו מתאים.", do=show("r-2")),
    P(f"{m('strlen')} עולה אֶן צעדים, ולכן לא קוראים לה שוב ושוב בתוך לולאה.", do=show("r-3"),
      say="סְטְר לֶן עולה אֶן צעדים, ולכן לא קוראים לה שוב ושוב בתוך לולאה."),
    P("ובשאלת סיבוכיות, מסתכלים גם על התנאי וגם על גוף הלולאה. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", DOTS_SRC, size=34) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 לולאה עד {NUL}")
         + st.card("r-2", "rule", "🔑 ספירה: מונה מאופס ועלייה בכל התאמה")
         + st.card("r-3", "trap", f"⚠️ {m('strlen')} בתנאי הלולאה: n²")
         + st.card("r-4", "ex", "סיבוכיות: התנאי וגם גוף הלולאה"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S02", "c_strings", "לעבור על מחרוזת", SCENES, bank={})
