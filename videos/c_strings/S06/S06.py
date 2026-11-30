# -*- coding: utf-8 -*-
"""S06 · מערך עזר של 26 מונים — video script (build: tools/video/vid.py S06).

Source: courses/c_strings/C06.js (goal: count letters in one pass with 26 counters; anagram, most common letter,
unique letter). Exam part: an original question "בסגנון מבחן" (bank={}): canPal(s) -> 1 if the letters of s can be
rearranged into a palindrome (at most one letter with an odd count): "aabbc" -> 1, "aabbcd" -> 0; trap: demanding
that every count be even ("aabbc" would wrongly give 0). The plan's exam ("first letter that appears once") was
replaced: it is the C06-Q5 quiz function firstUnique. The only free strings bank question (25A-B-Q3) is S09's.
Avoided on purpose (C06 quiz): "abracadabra" (Q1), isAnagram's line order / its ++ bug on "listen"/"silent"
(Q2, Q3: the plan's "listen"/"silent" was replaced by "night"/"thing"), "bbaa" and the tie rule (Q4), firstUnique
(Q5), the complexity of isAnagram (Q6). Boss items (22A-A-Q3, 22A-B-Q3, 23A-A-Q2) are not touched.
Worked examples (own): counts of "banana" (a 3, b 1, n 2) step by step; anagram check of "night" and "thing" with
one counter array (++ for the first word, -- for the second, all back to 0).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"
NUL = m("'\\0'")
SAY_NUL = "בֶּקְסְלֶש אפס"
D = chr(34)
Q = chr(39)

CNT_SRC = """int cnt[26] = {0};
for (int i = 0; s[i] != '\\0'; i++)
    cnt[s[i] - 'a']++;"""

# ---------------------------------------------------------------- ex1: banana
W1 = "banana"
L1 = ["a", "b", "c", "…", "n", "…"]          # the boxes shown: indices 0, 1, 2, ..., 13, ...
IX1 = {"a": 0, "b": 1, "n": 4}               # letter -> box on stage
c = [0] * 26
hist = []
for ch in W1:
    c[ord(ch) - 97] += 1
    hist.append((ch, c[ord(ch) - 97]))
assert c[0] == 3 and c[1] == 1 and c[13] == 2 and sum(c) == 6 and c[2] == 0
assert hist == [("b", 1), ("a", 1), ("n", 1), ("a", 2), ("n", 2), ("a", 3)]
w_c.check("", 'char s[] = "banana"; ' + CNT_SRC + ' printf("%d %d %d %d", cnt[0], cnt[1], cnt[13], cnt[2]);', "3 1 2 0")
V1 = [[0, 1, 2, 3], [0, 1], [0], ["…"], [0, 1, 2], ["…"]]

# ---------------------------------------------------------------- ex2: anagram night / thing
ANA_SRC = """int cnt[26] = {0}, i;
for (i = 0; a[i] != '\\0'; i++) cnt[a[i] - 'a']++;
for (i = 0; b[i] != '\\0'; i++) cnt[b[i] - 'a']--;
for (i = 0; i < 26; i++)
    if (cnt[i] != 0) return 0;
return 1;"""
A, B = "night", "thing"
L2 = ["g", "h", "i", "n", "t"]
c = [0] * 26
for ch in A:
    c[ord(ch) - 97] += 1
assert [c[ord(x) - 97] for x in L2] == [1, 1, 1, 1, 1] and sum(c) == 5
for ch in B:
    c[ord(ch) - 97] -= 1
assert c == [0] * 26 and sorted(A) == sorted(B)
w_c.check("int ana(char *a, char *b) {\n" + ANA_SRC + "\n}", 'printf("%d %d", ana("night", "thing"), ana("night", "think"));', "1 0")
V2 = [[0, 1] for _ in L2]

# ---------------------------------------------------------------- exam (original)
X_SRC = """int canPal(char *s) {
    int cnt[26] = {0}, odd = 0, i;
    for (i = 0; s[i] != '\\0'; i++)
        cnt[s[i] - 'a']++;
    for (i = 0; i < 26; i++)
        if (cnt[i] % 2 == 1)
            odd++;
    return odd <= 1;
}"""


def can_pal(s, strict=False):
    cnt = [0] * 26
    for ch in s:
        cnt[ord(ch) - 97] += 1
    odd = sum(x % 2 for x in cnt)
    return int(odd == 0) if strict else int(odd <= 1)


def brute(s):
    from itertools import permutations
    return int(any(p == p[::-1] for p in set(permutations(s))))


for w in ["aabbc", "aabbcd", "a", "ab", "abab", "abcba", "aaab", "civic", "ivicc", "aab"]:
    assert can_pal(w) == brute(w), w
assert can_pal("aabbc") == 1 and can_pal("aabbcd") == 0 and can_pal("aabbc", strict=True) == 0
w_c.check(X_SRC, 'printf("%d %d %d", canPal("aabbc"), canPal("aabbcd"), canPal("ivicc"));', "1 0 1")
LX = ["a", "b", "c", "d"]
VX = [[0, 2], [0, 2], [0, 1], [0, 1]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר כלי שחוזר כמעט בכל שאלת מחרוזות במבחן: מערך של עשרים ושישה מונים."),
    P("נספור אותיות במעבר אחד, ונבדוק אם שתי מילים הן אנגרמה."),
    P("ובסוף נפתור שאלה בסגנון מבחן: האם אפשר לסדר את האותיות לפלינדרום.", hold=0.4),
], stage='<div class="kicker">S06 · מחרוזות ב-C</div><h1>מערך עזר של 26 מונים</h1>'
         '<p>לספור אותיות במעבר אחד: אנגרמה, אות שכיחה ואות יחידה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("נניח שצריך לדעת כמה פעמים כל אות מופיעה. אפשר לבדוק כל אות מול כל המחרוזת, אבל זה איטי."),
    P("במקום זה מחזיקים מערך של עשרים ושישה מונים, תא אחד לכל אות, וכולם מאופסים.", do=show("i-code", "ic-m0"),
      say="במקום זה מחזיקים מערך של עשרים ושישה מונים, תא אחד לכל אות, וכולם מאופסים."),
    P(f"ובאיזה תא? כבר ראינו: {m('c - ' + Q + 'a' + Q)} הוא המקום של האות באלפבית.", do=hide("ic-m0") + show("ic-m2", "i-c1"),
      say="ובאיזה תא? כבר ראינו: סִי פחות אֵיי הוא המקום של האות באלפבית."),
    P("אז עוברים על המחרוזת פעם אחת, ומעלים באחת את המונה של כל אות שפוגשים.", do=show("ic-m1")),
    P("מעבר אחד על המחרוזת, ומערך בגודל קבוע. זמן ליניארי, וזיכרון עזר קבוע.", do=show("i-c2")),
    P(f"ולא לשכוח את האיפוס, {m('= {0}')}: מערך מקומי בלי איפוס מכיל זבל.", do=show("i-c3"), hold=0.4,
      say="ולא לשכוח את האיפוס, שווה אפס בסוגריים מסולסלים: מערך מקומי בלי איפוס מכיל זבל."),
], stage='<div class="cc-stack">' f'<div id="i-code" class="h">{w_c.code("ic", CNT_SRC, size=34)}</div></div>',
   panel=st.card("i-c1", "rule", f"🔑 התא של אות: {m('s[i] - ' + Q + 'a' + Q)}")
         + st.card("i-c2", "ex", "זמן O(n), זיכרון עזר O(1): 26 תאים תמיד")
         + st.card("i-c3", "trap", f"⚠️ בלי {m('= {0}')} המונים מתחילים מזבל"))

ST1 = []
prev = {}
for k, (ch, v) in enumerate(hist):
    box = IX1[ch]
    ST1.append(cs.mv("a1", "i", k - 1 if k else None, k) + cs.kset("k1", box, v - 1, v))

ex1 = Scene("ex1", "דוגמה: בננה", [
    P("נספור את האותיות של בָּנָנָה. המונים מתחילים באפס.", do=show("a1", "k1"), say="נספור את האותיות של המילה בָּנָנָה. המונים מתחילים באפס."),
    P(f"בִּי: התא {m(Q + 'b' + Q + ' - ' + Q + 'a' + Q)}, כלומר אחת, עולה לאחת.", do=ST1[0] + show("k1-h1"),
      say="בִּי: התא בִּי פחות אֵיי, כלומר תא אחת, עולה לאחת."),
    P("אֵיי: תא אפס עולה לאחת. אֶן: תא שלוש עשרה עולה לאחת.", do=hide("k1-h1") + ST1[1] + ST1[2] + show("k1-h0", "k1-h4")),
    P("ושוב אֵיי, אֶן, אֵיי.", do=hide("k1-h0", "k1-h4") + ST1[3] + ST1[4] + ST1[5]),
    P("בסוף: שלוש פעמים אֵיי, פעם אחת בִּי, ופעמיים אֶן. וכל שאר התאים נשארו אפס.",
      do=cs.mv("a1", "i", 5, 6) + show("e1-c1"), hold=0.3),
    P("עכשיו כל שאלה על כמויות נענית מיד: איזו אות שכיחה, איזו מופיעה פעם אחת, איזו חסרה.", do=show("e1-c2")),
    P("וכשהסדר חשוב, למשל האות הראשונה שמקיימת משהו, עוברים שוב על המחרוזת עצמה, ובודקים את המונים.",
      do=show("e1-c3"), hold=0.4),
], stage='<div class="cc-stack" style="gap:40px">'
         f'<div id="a1" class="h">{cs.cells("a1", list(W1) + [Z], size=52, ptrs=("i",))}</div>'
         + cs.counters("k1", [f"{x}" for x in L1], V1, size=40, hidden=True, sub=["0", "1", "2", "", "13", ""]) + '</div>',
   panel=st.card("e1-c1", "ex", f"{m(D + 'banana' + D)}: a 3, b 1, n 2")
         + st.card("e1-c2", "rule", "🔑 אחרי הספירה, כל שאלה על כמות היא בדיקה של תא")
         + st.card("e1-c3", "rule", "🔑 סדר חשוב? מעבר שני על המחרוזת"))

ex2 = Scene("ex2", "אנגרמה", [
    P("שתי מילים הן אנגרמה אם יש בהן אותן אותיות, באותן כמויות. למשל נַייט ות'ינְג.", do=show("e2-w"),
      say="שתי מילים הן אנגרמה אם יש בהן אותן אותיות, באותן כמויות. למשל נַייט ות'ינְג."),
    P("מספיק מערך מונים אחד. לפי המילה הראשונה מעלים.", do=show("e2-code", "e2-m1", "k2")
      + sum((cs.kset("k2", k, 0, 1) for k in range(5)), [])),
    P("ולפי המילה השנייה מורידים.", do=hide("e2-m1") + show("e2-m2") + sum((cs.kset("k2", k, 1, 0) for k in range(5)), [])),
    P("בסוף בודקים את כל עשרים ושישה התאים. אם כולם חזרו לאפס, כל אות הופיעה באותה כמות בשתי המילים.",
      do=hide("e2-m2") + show("e2-m3", "e2-m4", "e2-c1")),
    P("כאן כולם אפס, ולכן זו אנגרמה. אילו היה תא שונה מאפס, הייתה אות עודפת באחת המילים.", do=show("e2-c2"), hold=0.3),
    P("שלושה מעברים פשוטים, בלי לולאה בתוך לולאה: עדיין זמן ליניארי.", hold=0.4),
], stage='<div class="cc-stack" style="gap:30px">'
         f'<div id="e2-code" class="h">{w_c.code("e2", ANA_SRC, size=26)}</div>'
         f'<div id="e2-w" class="h">{cs.row(w_c.out("e2-wa", "a = " + D + A + D, hidden=False), w_c.out("e2-wb", "b = " + D + B + D, hidden=False), gap=30)}</div>'
         + cs.counters("k2", L2, V2, size=40, hidden=True) + '</div>',
   panel=st.card("e2-c1", "rule", "🔑 ++ לפי הראשונה, -- לפי השנייה, ובדיקה שהכול 0")
         + st.card("e2-c2", "ex", f"{m(D + A + D)} ו-{m(D + B + D)}: אנגרמה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: כתבו פונקציה יעילה שבודקת אם אפשר לסדר את אותיות המחרוזת כך שייצרו פלינדרום."),
    P("נחשוב מה זה אומר. בפלינדרום, כל אות בצד אחד צריכה בת זוג בצד השני.", do=show("x-c0")),
    P("לכן כל אות מופיעה מספר זוגי של פעמים, חוץ מאולי אות אחת: זו שעומדת באמצע.", do=show("x-c1")),
    P("אז הכלי ברור: סופרים במערך מונים, ואחר כך סופרים כמה מונים אי זוגיים יש.", do=show("x-code", "xc-m2", "xc-m3")),
    P("אם יש לכל היותר אחד כזה, מחזירים אחת.", do=hide("xc-m2", "xc-m3") + show("xc-m5", "xc-m6", "xc-m7")),
    P("נבדוק את אֵיי אֵיי בִּי בִּי סִי: אֵיי פעמיים, בִּי פעמיים, סִי פעם אחת. מונה אי זוגי אחד בלבד.",
      do=hide("xc-m5", "xc-m6", "xc-m7") + show("kx") + cs.kset("kx", 0, 0, 1) + cs.kset("kx", 1, 0, 1) + cs.kset("kx", 2, 0, 1)
      + show("kx-h2"), say="נבדוק את אֵיי אֵיי בִּי בִּי סִי: אֵיי פעמיים, בִּי פעמיים, סִי פעם אחת. מונה אי זוגי אחד בלבד."),
    P("ולכן התשובה אחת: למשל אֵיי בִּי סִי בִּי אֵיי.", do=show("x-ok1")),
    P("ואם נוסיף דִּי, יש שני מונים אי זוגיים, ואין דרך לסדר: התשובה אפס.", do=cs.kset("kx", 3, 0, 1) + show("kx-h3", "x-ok2")),
    P("המלכודת: לדרוש שכל המונים יהיו זוגיים. אז אֵיי אֵיי בִּי בִּי סִי היה נכשל, למרות שאפשר.",
      do=show("x-c2"), hold=0.5),
], stage='<div class="cc-stack" style="gap:26px">'
         f'<div id="x-code" class="h">{w_c.code("xc", X_SRC, size=26)}</div>'
         + cs.counters("kx", LX, VX, size=38, hidden=True) + '</div>',
   panel=w_c.stem(None, f"כתבו {m('int canPal(char *s)')}: 1 אם אפשר לסדר את האותיות לפלינדרום, אחרת 0. "
                  "המחרוזת מאותיות קטנות, ובסדר גודל של n.")
         + st.card("x-c0", "plain", "כל אות צריכה בת זוג בצד השני")
         + st.card("x-c1", "rule", "🔑 לכל היותר מונה אי-זוגי <b>אחד</b>")
         + f'<div id="x-ok1" class="h">{w_c.out("x-o1", "canPal(" + D + "aabbc" + D + ") == 1", hidden=False, size=24)}</div>'
         + f'<div id="x-ok2" class="h">{w_c.out("x-o2", "canPal(" + D + "aabbcd" + D + ") == 0", hidden=False, size=24)}</div>'
         + st.card("x-c2", "trap", "⚠️ \"כולם זוגיים\" פוסל אורך אי-זוגי"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשהשאלה היא על כמויות של אותיות, מחזיקים מערך של עשרים ושישה מונים, מאופס.", do=show("r-1")),
    P(f"התא של אות הוא {m('c - ' + Q + 'a' + Q)}, ומעבר אחד ממלא את כל המונים.", do=show("r-2"),
      say="התא של אות הוא סִי פחות אֵיי, ומעבר אחד ממלא את כל המונים."),
    P("אנגרמה: מעלים לפי מילה אחת, מורידים לפי השנייה, ובודקים שהכול אפס.", do=show("r-3")),
    P("והכול בזמן ליניארי, עם זיכרון עזר קבוע. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", CNT_SRC, size=34) + '</div>',
   panel=st.card("r-1", "rule", f"🔑 {m('int cnt[26] = {0};')}")
         + st.card("r-2", "rule", f"🔑 {m('cnt[s[i] - ' + Q + 'a' + Q + ']++')}")
         + st.card("r-3", "ex", "אנגרמה: ++ ו--, ובדיקה שהכול 0")
         + st.card("r-4", "ex", "זמן O(n), זיכרון O(1)"))

SCENES = [title, idea, ex1, ex2, exam, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S06", "c_strings", "מערך עזר של 26 מונים", SCENES, bank={})
