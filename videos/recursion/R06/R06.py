# -*- coding: utf-8 -*-
"""R06 · מחרוזות ברקורסיה — video script (build: tools/video/vid.py R06).

Source: courses/recursion/C06.js (goal: walk a string with *s and s + 1 and stop at the end of the string). Exam part:
an original question "בסגנון מבחן" (VIDEO_PLAN: no free bank anchor for R06): write all_lower(s), 1 if every character
is a lowercase letter a..z (1 for the empty string), else 0. bank={}.
Avoided on purpose: every quiz function of the course (C06: cnt("banana", 'a'), rev("abc"), the a..m count on
"hello world", hasChar, the rev line order, the cnt bug; 25A-A-Q3 sum_chars and 20A-A-Q2 gematria (boss)).
Worked examples (own): length("cat") = 3 on the string's boxes with the '\\0' at the end; digs("a1b22") = 3 (count of
digit characters, the condition is 1 or 0).
Every value is computed by a Python mirror and, where a C compiler exists, by clang (w_c.check).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m, esc
import w_recursion as wr


def chars(pfx, text, size=40):
    """a C string as boxes, with its '\\0' at the end and the indices. ids: {pfx}-k<i> teal frame (= *s now),
    {pfx}-d<i> greyed out (before s), {pfx}-x<i> red frame, {pfx}-z the '\\0' box highlight (all hidden)"""
    bw = round(size * 1.9)
    ov = "position:absolute;top:-5px;bottom:-5px;left:-5px;right:-5px;border-radius:12px;"
    cells = []
    for i, ch in enumerate(list(text) + ["\\0"]):
        shown = "&nbsp;" if ch == " " else esc(ch)
        col = "#fbbf24" if ch == "\\0" else "#86efac"
        cells.append(
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px">'
            f'<div style="position:relative;width:{bw}px;height:{round(size * 1.7)}px;display:flex;align-items:center;'
            f'justify-content:center;background:var(--card);border:2px solid var(--line);border-radius:10px;'
            f'font-family:Consolas,monospace;font-size:{size}px;color:{col}">'
            f'<span style="position:relative">{shown}</span>'
            f'<i id="{pfx}-d{i}" class="h" style="{ov}background:rgba(8,10,22,.78)"></i>'
            f'<i id="{pfx}-k{i}" class="h" style="{ov}border:5px solid var(--brand)"></i>'
            f'<i id="{pfx}-x{i}" class="h" style="{ov}border:5px solid var(--bad)"></i></div>'
            f'<span style="font-family:Consolas,monospace;font-size:{round(size * 0.55)}px;color:var(--muted)">{i}</span>'
            '</div>')
    return f'<div id="{pfx}" dir="ltr" style="display:flex;gap:10px">{"".join(cells)}</div>'


# ---------------------------------------------------------------- example 1: length
LEN_SRC = """int length(char* s) {
    if (*s == '\\0')
        return 0;
    return 1 + length(s + 1);
}"""


def len_py(rec, s):
    return 0 if s == "" else 1 + rec(s[1:])


RL, CL = wr.trace(len_py, "cat")
assert RL == 3 and [c[0][0] for c in CL] == ["cat", "at", "t", ""] and [c[1] for c in CL] == [3, 2, 1, 0]
w_c.check(LEN_SRC, 'printf("%d %d", length("cat"), length(""));', "3 0")
LEN_FR = [('length("cat")', '1 + length("at")', "3"), ('length("at")', '1 + length("t")', "2"),
          ('length("t")', '1 + length("")', "1"), ('length("")', None, "0")]
assert [int(v) for *_, v in LEN_FR] == [c[1] for c in CL]

# ---------------------------------------------------------------- example 2: count digit characters
DG_SRC = """int digs(char* s) {
    if (*s == '\\0')
        return 0;
    return (*s >= '0' && *s <= '9') + digs(s + 1);
}"""


def dg_py(rec, s):
    return 0 if s == "" else int("0" <= s[0] <= "9") + rec(s[1:])


RD, CD = wr.trace(dg_py, "a1b22")
assert RD == 3 and [c[1] for c in CD] == [3, 3, 2, 2, 1, 0]
w_c.check(DG_SRC, 'printf("%d", digs("a1b22"));', "3")
DG_FR = [('digs("a1b22")', '0 + digs("1b22")', "3"), ('digs("1b22")', '1 + digs("b22")', "3"),
         ('digs("b22")', '0 + digs("22")', "2"), ('digs("22")', '1 + digs("2")', "2"),
         ('digs("2")', '1 + digs("")', "1"), ('digs("")', None, "0")]
assert [int(v) for *_, v in DG_FR] == [c[1] for c in CD]
assert [int(s.split()[0]) for _, s, _ in DG_FR[:-1]] == [int(ch.isdigit()) for ch in "a1b22"]

# ---------------------------------------------------------------- exam-style: all_lower
AL_SRC = """int all_lower(char* s) {
    if (*s == '\\0')
        return 1;
    if (*s < 'a' || *s > 'z')
        return 0;
    return all_lower(s + 1);
}"""


def al_py(rec, s):
    if s == "":
        return 1
    if s[0] < "a" or s[0] > "z":
        return 0
    return rec(s[1:])


R1, C1 = wr.trace(al_py, "hello")
R2, C2 = wr.trace(al_py, "heLlo")
assert R1 == 1 and len(C1) == 6 and R2 == 0 and len(C2) == 3
assert wr.trace(al_py, "")[0] == 1 and wr.trace(al_py, "ab c")[0] == 0
for t in ["", "a", "Z", "abc", "a1", "zz", "hello", "heLlo", "ab c", "{a", "`a"]:
    assert wr.trace(al_py, t)[0] == int(all("a" <= ch <= "z" for ch in t))
w_c.check(AL_SRC, 'printf("%d %d %d %d", all_lower("hello"), all_lower("heLlo"), all_lower(""), all_lower("ab c"));',
          "1 0 1 0")
# the trap: base "return 0" makes every call return 0
assert all(wr.trace(lambda rec, s: 0 if s == "" else (0 if not "a" <= s[0] <= "z" else rec(s[1:])), t)[0] == 0
           for t in ["", "hello", "abc"])
AL1_FR = [('all_lower("hello")', 'all_lower("ello")', "1"), ('all_lower("ello")', 'all_lower("llo")', "1"),
          ('...', '...', "1"), ('all_lower("")', None, "1")]
AL2_FR = [('all_lower("heLlo")', 'all_lower("eLlo")', "0"), ('all_lower("eLlo")', 'all_lower("Llo")', "0"),
          ('all_lower("Llo")', "'L' < 'a'", "0")]
assert [c[1] for c in C2] == [0, 0, 0] and C2[-1][0][0] == "Llo"

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור על מחרוזת ברקורסיה."),
    P("נראה שבמחרוזת לא צריך להעביר גודל, כי היא יודעת איפה היא נגמרת."),
    P("ובסוף נכתוב פונקציה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">R06 · רקורסיה</div><h1>מחרוזות ברקורסיה</h1>'
         '<p>לעבור על מחרוזת עם התו הנוכחי ועם המצביע לתו הבא, ולעצור בסוף המחרוזת.</p>', layout="title")

ex1 = Scene("idea", "הרעיון", [
    P("מחרוזת ב-C היא מערך של תווים, ובסוף שלה יש תו מיוחד: התו אפס, שמסמן את הסוף.", do=show("c-str", "cs-k3"),
      say="מחרוזת בסִי היא מערך של תווים, ובסוף שלה יש תו מיוחד: התו אפס, שמסמן את הסוף."),
    P(f"לכן הבסיס הוא {m('*s')} שווה לתו האפס: הגענו לסוף.", do=hide("cs-k3") + show("l-code", "lc-m1", "lc-m2", "i-c1"),
      say="לכן הבסיס הוא כוכבית אֶס שווה לתו האפס: הגענו לסוף."),
    P(f"{m('*s')} הוא התו הנוכחי. ו-{m('s + 1')} היא המחרוזת בלי התו הראשון.", do=hide("lc-m1", "lc-m2") + show("lc-m3", "i-c2"),
      say="כוכבית אֶס הוא התו הנוכחי. ואֶס ועוד אחת היא המחרוזת בלי התו הראשון."),
    P(f"נריץ את {m('length')} על {m('cat')}. התו הראשון, {m('c')}, הוא לא הסוף: סופרים אחת וממשיכים.",
      do=hide("lc-m3") + show("cs-k0", "sl-f0"),
      say="נריץ את לֶנְגְת' על המילה קַאט. התו הראשון הוא סִי, הוא לא הסוף, אז סופרים אחת וממשיכים."),
    P(f"הקריאה הבאה מתחילה ב-{m('a')}, ואחריה ב-{m('t')}. כל קריאה רואה מחרוזת קצרה יותר.",
      say="הקריאה הבאה מתחילה באֵיי, ואחריה בטִי. כל קריאה רואה מחרוזת קצרה יותר.",
      do=hide("cs-k0") + show("cs-d0", "cs-d1", "cs-k2", "sl-f1", "sl-f2")),
    P("ואז מגיעים לתו האפס: מחרוזת ריקה. הבסיס מחזיר אפס.", do=hide("cs-k2") + show("cs-d2", "cs-k3", "sl-f3", "sl-v3")),
    P("בדרך חזרה: אחת, שתיים, שלוש. האורך הוא שלוש, ותו האפס לא נספר.",
      do=show("sl-v2", "sl-v1", "sl-v0", "i-c3"), hold=0.4),
    P(f"שימו לב: בודקים את {m('*s')}, התו. לא את {m('s')}, שהוא המצביע עצמו.", do=show("i-c4"), hold=0.4,
      say="שימו לב: בודקים את כוכבית אֶס, התו. לא את אֶס, שהוא המצביע עצמו."),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="l-code" class="h">{w_c.code("lc", LEN_SRC, size=27)}</div>'
         f'<div id="c-str" class="h">{chars("cs", "cat", size=40)}</div>'
         + wr.stack("sl", LEN_FR, size=24, indent=28) + '</div>',
   panel=st.card("i-c1", "rule", f"🔑 בסיס: {m(chr(42) + 's == ' + chr(39) + chr(92) + '0' + chr(39))}, סוף המחרוזת")
         + st.card("i-c2", "rule", f"🔑 צעד: {m('*s')} הוא התו, {m('s + 1')} השאר")
         + st.card("i-c3", "ex", m('length("cat") = 3'))
         + st.card("i-c4", "trap", f"⚠️ בודקים {m('*s')} (התו), לא {m('s')} (המצביע)"))

ex2 = Scene("ex2", "ספירת תווים", [
    P(f"דוגמה שנייה: {m('digs')} סופרת כמה ספרות יש במחרוזת.", do=show("d-code", "d-str"),
      say="דוגמה שנייה: דִיגְס סופרת כמה ספרות יש במחרוזת."),
    P("התנאי בודק אם התו הנוכחי נמצא בין התו אפס לתו תשע. אם כן הוא שווה אחת, ואחרת אפס.", do=show("dc-m3")),
    P(f"נעבור על {m('a1b22')}. התו {m('a')} הוא לא ספרה: אפס. התו {m('1')} הוא ספרה: אחת.",
      say="נעבור על המחרוזת: אֵיי, אחת, בִּי, שתיים, שתיים. התו אֵיי הוא לא ספרה: אפס. התו אחת הוא ספרה: אחת.",
      do=hide("dc-m3") + show("sd-f0", "sd-f1", "ds-k0", "ds-k1")),
    P(f"{m('b')} לא ספרה, ושתי השתיים כן. ואז מגיעים לסוף.", say="בִּי לא ספרה, ושתי השתיים כן. ואז מגיעים לסוף.",
      do=hide("ds-k0", "ds-k1") + show("ds-d0", "ds-d1", "sd-f2", "sd-f3", "sd-f4", "sd-f5", "ds-k5")),
    P("בדרך חזרה מחברים: אחת, שתיים, שלוש, שלוש, שלוש. שלוש ספרות.",
      do=show("sd-v5", "sd-v4", "sd-v3", "sd-v2", "sd-v1", "sd-v0", "d-c1"), hold=0.4),
    P("שימו לב: התו שתיים הוא לא המספר שתיים. הוא תו, ולכן משווים אותו לתווים, בתוך גרשיים.", do=show("d-c2"), hold=0.5),
], stage='<div class="cc-stack" style="gap:22px">'
         f'<div id="d-code" class="h">{w_c.code("dc", DG_SRC, size=25)}</div>'
         f'<div id="d-str" class="h">{chars("ds", "a1b22", size=36)}</div>'
         + wr.stack("sd", DG_FR, size=21, indent=22) + '</div>',
   panel=st.card("d-c1", "ex", m('digs("a1b22") = 3'))
         + st.card("d-c2", "rule", f"🔑 תו של ספרה: {m(chr(39) + '0' + chr(39))} עד {m(chr(39) + '9' + chr(39))}, בגרשיים"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: כתבו פונקציה רקורסיבית {m('all_lower')}, שמחזירה אחת אם כל התווים הם אותיות קטנות.",
      say="שאלה בסגנון מבחן: כתבו פונקציה רקורסיבית, אוֹל לוֹאֶר, שמחזירה אחת אם כל התווים הם אותיות קטנות."),
    P("אחרת היא מחזירה אפס. ולמחרוזת ריקה, מחזירים אחת."),
    P("נשאל שלוש שאלות. **בסיס:** מחרוזת ריקה. אין בה אף תו שמפר את הכלל, ולכן מחזירים אחת.",
      do=show("a-code", "ac-l0", "ac-l1", "ac-l2", "ac-l6", "ac-m1", "ac-m2")),
    P(f"**צעד:** בודקים את התו הנוכחי. אם הוא לא בין {m('a')} ל-{m('z')}, זו הפרה: מחזירים אפס מיד.",
      say="צעד: בודקים את התו הנוכחי. אם הוא לא בין אֵיי לזֶד, מצאנו הפרה: מחזירים אפס מיד.",
      do=hide("ac-m1", "ac-m2") + show("ac-l3", "ac-l4", "ac-m3", "ac-m4")),
    P(f"**חיבור:** אם התו תקין, התשובה היא התשובה על שאר המחרוזת: {m('s + 1')}.",
      do=hide("ac-m3", "ac-m4") + show("ac-l5", "ac-m5"), say="חיבור: אם התו תקין, התשובה היא התשובה על שאר המחרוזת: אֶס ועוד אחת."),
    P(f"נריץ על {m('hello')}: כל התווים תקינים, מגיעים לסוף, והבסיס מחזיר אחת עד למעלה.",
      say="נריץ על הֶלוֹ: כל התווים תקינים, מגיעים לסוף, והבסיס מחזיר אחת עד למעלה.",
      do=hide("ac-m5") + show("s1-f0", "s1-f1", "s1-f2", "s1-f3", "s1-v3", "s1-v2", "s1-v1", "s1-v0")),
    P(f"ועם {m('L')} גדולה: בקריאה השלישית התו קטן מ-{m('a')} בטבלת התווים. מחזירים אפס מיד.",
      say="ועם אֶל גדולה: בקריאה השלישית התו קטן מאֵיי בטבלת התווים. מחזירים אפס, בלי להמשיך.",
      do=show("s2-f0", "s2-f1", "s2-f2", "s2-v2", "s2-v1", "s2-v0")),
    P("המלכודת: להחזיר אפס בבסיס. אז כל קריאה שמגיעה לסוף מחזירה אפס, והתשובה תמיד אפס.",
      do=show("ac-x2", "x-c1"), hold=0.3),
    P("הבסיס עונה על השאלה עבור המחרוזת הריקה, ולשאלה של **כל התווים** התשובה שם היא כן.", do=show("x-c2"), hold=0.6),
], stage='<div class="cc-stack" style="gap:20px">'
         f'<div id="a-code" class="h">{w_c.code("ac", AL_SRC, size=26, lines_hidden=range(7))}</div>'
         + wr.stack("s1", AL1_FR, size=21, indent=22) + wr.stack("s2", AL2_FR, size=21, indent=22) + '</div>',
   panel=w_c.stem(None, f"כתבו {m('int all_lower(char* s)')} שמחזירה 1 אם כל התווים אותיות קטנות, אחרת 0.")
         + st.card("x-c1", "trap", f"⚠️ בסיס {m('return 0')}: התשובה תמיד 0")
         + st.card("x-c2", "rule", "🔑 ״כל התווים״ על מחרוזת ריקה: כן, מחזירים 1"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מחרוזת נגמרת בתו האפס, ולכן לא צריך להעביר את האורך שלה.", do=show("r-1")),
    P(f"הבסיס: {m('*s')} שווה לתו האפס. הצעד: מטפלים ב-{m('*s')}, וקוראים עם {m('s + 1')}.", do=show("r-2"),
      say="הבסיס: כוכבית אֶס שווה לתו האפס. הצעד: מטפלים בכוכבית אֶס, וקוראים עם אֶס ועוד אחת."),
    P("תנאי בסוגריים שווה אחת או אפס, ואפשר לחבר אותו כדי לספור.", do=show("r-3")),
    P("ובשאלה של כל התווים, הבסיס מחזיר אחת, וההפרה הראשונה מחזירה אפס. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=chars("rs", "a1b22", size=44),
   panel=st.card("r-1", "rule", "🔑 בסוף המחרוזת יש תו אפס")
         + st.card("r-2", "rule", f"🔑 {m('*s')} ואז {m('s + 1')}")
         + st.card("r-3", "ex", "תנאי = 1 או 0, ומחברים כדי לספור")
         + st.card("r-4", "trap", "⚠️ ״כל התווים״: בסיס 1, הפרה 0"))

SCENES = [title, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("R06", "recursion", "מחרוזות ברקורסיה", SCENES, bank={})
