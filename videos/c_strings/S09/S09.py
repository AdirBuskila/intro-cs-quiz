# -*- coding: utf-8 -*-
"""S09 · בוס: שאלות מבחן אמיתיות — boss walkthrough video (build: tools/video/vid.py S09).

Source: courses/c_strings/C09.js (boss; goal: recognise which tool fits an exam strings question and solve it).
Exam parts: 25A-B-Q3 (word_in_text: can word be built from the letters of text; open question, bank key None),
the only strings question no quiz uses, solved with 26 counters: ++ by text, -- by word, a counter below 0 -> 0;
"intelligence" / "inciting" -> 0 (the third 'i'), "client" -> 1. Plus one original question "בסגנון מבחן":
dropSingles(s) deletes every letter that appears exactly once and keeps all copies of the others ("balloon" ->
"lloo"): a counting scan, then a reader / writer scan, and '\\0'.
Avoided on purpose: every boss-quiz item of this level (22A-A-Q3 removeDuplicates, 22A-B-Q3 consecutive letters,
23A-A-Q2 squeeze, 24A-A-Q2 letter distance, 24A-B-Q2 two-digit number) and all level quizzes C01-C08 (no function
or string of theirs appears; e.g. no keepRepeated / "abcabdd", no isAnagram).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_c
from w_c import m
import w_c_strings as cs

Z = "\\0"
D = chr(34)
Q = chr(39)
NUL = m("'\\0'")
SAY_NUL = "בֶּקְסְלֶש אפס"

# ---------------------------------------------------------------- part 1: 25A-B-Q3
QB = BANK["25A-B-Q3"]
assert "intelligence" in QB["question"] and "inciting" in QB["question"] and "word_in_text" in QB["question"]
assert "אין לשנות את המחרוזות" in QB["question"]
W_SRC = """int word_in_text(char *text, char *word) {
    int cnt[26] = {0}, i;
    for (i = 0; text[i] != '\\0'; i++)
        cnt[text[i] - 'a']++;
    for (i = 0; word[i] != '\\0'; i++) {
        cnt[word[i] - 'a']--;
        if (cnt[word[i] - 'a'] < 0)
            return 0;
    }
    return 1;
}"""


def wit(text, word):
    c = [0] * 26
    for ch in text:
        c[ord(ch) - 97] += 1
    for k, ch in enumerate(word):
        c[ord(ch) - 97] -= 1
        if c[ord(ch) - 97] < 0:
            return 0, k
    return 1, None


T = "intelligence"
for w in ["glee", "client", "electing"]:
    assert wit(T, w)[0] == 1, w
assert wit(T, "glue")[0] == 0 and "u" not in T      # the printed question lists "glue" as buildable: it has no u
assert wit(T, "inciting") == (0, 5) and "inciting"[5] == "i" and T.count("i") == 2 and "inciting"[:6].count("i") == 3
w_c.check(W_SRC, 'printf("%d%d%d %d", word_in_text("intelligence", "glee"), '
          'word_in_text("intelligence", "client"), word_in_text("intelligence", "electing"), '
          'word_in_text("intelligence", "inciting"));', "111 0")
TC = {ch: T.count(ch) for ch in "ceginlt"}
assert TC == {"c": 1, "e": 3, "g": 1, "i": 2, "n": 2, "l": 2, "t": 1}
LW = ["c", "e", "g", "i", "l", "n", "t"]
# word "inciting": i n c i t i -> the counters of i: 2 -> 1 -> 0 -> -1 (fail on the third i)
VW = [[1, 0], [3], [1], [2, 1, 0, -1], [2], [2, 1], [1, 0]]

# ---------------------------------------------------------------- part 2 (original): dropSingles
D_SRC = """void dropSingles(char *s) {
    int cnt[26] = {0}, i, w = 0;
    for (i = 0; s[i] != '\\0'; i++)
        cnt[s[i] - 'a']++;
    for (i = 0; s[i] != '\\0'; i++)
        if (cnt[s[i] - 'a'] > 1)
            s[w++] = s[i];
    s[w] = '\\0';
}"""
DW = "balloon"
dc = {ch: DW.count(ch) for ch in DW}
DR = "".join(ch for ch in DW if dc[ch] > 1)
assert dc == {"b": 1, "a": 1, "l": 2, "o": 2, "n": 1} and DR == "lloo"
w_c.check(D_SRC, 'char s[] = "balloon"; dropSingles(s); char t[] = "abc"; dropSingles(t); printf("%s|%s|", s, t);',
          "lloo||")
DC = [["b", "l"], ["a", "l"], ["l", "o"], ["l", "o"], ["o", Z], "o", "n", Z]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה שלב הבוס של המחרוזות: שאלות כמו במבחן, בלי רמזים."),
    P("בכל שאלה נשאל קודם: איזה כלי מתאים? ואז נכתוב פתרון יעיל, ונריץ אותו ביד על הדוגמה."),
    P("נפתור שאלה אמיתית ממבחן, ועוד שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">S09 · מחרוזות ב-C · בוס</div><h1>שאלות מבחן אמיתיות</h1>'
         '<p>לזהות איזה כלי מתאים לשאלת מחרוזות במבחן, ולפתור אותה.</p>', layout="title")

tools = Scene("tools", "איזה כלי?", [
    P("שאלת מחרוזות במבחן כמעט תמיד דורשת פתרון יעיל, בסדר גודל של אֶן. והכלים כבר אצלכם.", do=show("t-0")),
    P("אותיות קטנות, וכמויות של אותיות: מערך של עשרים ושישה מונים.", do=show("t-1")),
    P("משאירים או מוחקים תווים במחרוזת עצמה: קורא וכותב, ו-בֶּקְסְלֶש אפס בסוף.", do=show("t-2"),
      say=f"משאירים או מוחקים תווים במחרוזת עצמה: קורא וכותב, ו{SAY_NUL} בסוף."),
    P("ההחלטה תלויה בכל המחרוזת: מעבר ראשון לספירה, ומעבר שני להחלטה.", do=show("t-3")),
    P("זוגות צמודים: מונים שהאינדקס שלהם נגזר מהזוג. ובתיקו לקטן: גדול ממש.", do=show("t-4"), hold=0.4),
], stage='<div class="cc-stack" style="gap:14px;align-items:stretch;width:960px">'
         + st.card("t-0", "plain", "<b>מה כתוב בשאלה ← הכלי</b>")
         + st.card("t-1", "rule", "אותיות קטנות, כמויות ← <code>cnt[26]</code>")
         + st.card("t-2", "rule", "מוחקים במקום ← קורא וכותב, ו-<code>'\\0'</code>")
         + st.card("t-3", "rule", "תלוי בכל המחרוזת ← שתי סריקות")
         + st.card("t-4", "rule", "זוגות צמודים ← אינדקס נגזר; תיקו ← <code>&gt;</code> ממש")
         + '</div>')

q1a = Scene("q1a", "שאלה ממבחן", [
    P(f"שאלה ממבחן: האם אפשר להרכיב את {m('word')} מהאותיות של {m('text')}?",
      say="שאלה ממבחן: שתי מחרוזות, טֶקְסְט ווֶורְד. האם אפשר להרכיב את וֶורְד מהאותיות של טֶקְסְט?"),
    P(f"כל אות של {m('text')} אפשר להשתמש פעם אחת. אסור לשנות את המחרוזות, ומותר מערך עזר.",
      do=show("q-c1"), say="כל אות של טֶקְסְט אפשר להשתמש בה פעם אחת. אסור לשנות את המחרוזות, ומותר מערך עזר."),
    P("איזה כלי? אותיות קטנות, וכמויות של אותיות: מערך של עשרים ושישה מונים.", do=show("q-c2")),
    P(f"סופרים את האותיות של {m('text')}: כמה מכל אות יש לנו במלאי.", do=show("w-code", "wc-m2", "wc-m3"),
      say="סופרים את האותיות של טֶקְסְט: כמה מכל אות יש לנו במלאי."),
    P(f"ואז עוברים על {m('word')}, ולוקחים מהמלאי: מורידים את המונה של כל אות.",
      do=hide("wc-m2", "wc-m3") + show("wc-m4", "wc-m5"), say="ואז עוברים על וֶורְד, ולוקחים מהמלאי: מורידים את המונה של כל אות."),
    P("אם מונה ירד מתחת לאפס, ביקשנו אות שאין, ומחזירים אפס מיד.", do=hide("wc-m4", "wc-m5") + show("wc-m6", "wc-m7")),
    P(f"ואם {m('word')} נגמרה בלי בעיה, מחזירים אחת. שתי סריקות: זמן ליניארי.", do=hide("wc-m6", "wc-m7") + show("wc-m9", "q-c3"),
      say="ואם וֶורְד נגמרה בלי בעיה, מחזירים אחת. שתי סריקות: זמן ליניארי.", hold=0.4),
], stage='<div class="cc-stack">' f'<div id="w-code" class="h">{w_c.code("wc", W_SRC, size=25)}</div></div>',
   panel=w_c.stem(QB["id"], f"{m('word_in_text(text, word)')}: 1 אם אפשר להרכיב את {m('word')} "
                  f"מהאותיות של {m('text')}, אחרת 0. בסדר גודל של n.")
         + st.card("q-c1", "trap", "⚠️ אסור לשנות את המחרוזות")
         + st.card("q-c2", "rule", f"🔑 כלי: {m('cnt[26]')}")
         + st.card("q-c3", "ex", "שתי סריקות: O(n)"))

FAIL = ["i", "n", "c", "i", "t", "i"]
q1b = Scene("q1b", "מריצים ביד", [
    P(f"נריץ ביד על הדוגמה מהשאלה, {m(T)}. במלאי: שלוש e, שתי i, שתי l, שתי n, ועוד.",
      do=show("kw"), say="נריץ ביד על הדוגמה מהשאלה: אִינְטֶלִיגֶ'נְס. במלאי יש שלוש פעמים אִי, פעמיים אַיי, פעמיים אֶל, פעמיים אֶן, ועוד."),
    P(f"עכשיו המילה {m('inciting')}. i: נשארה אחת. n: נשארה אחת. c: אפס.",
      do=show("wa") + cs.kset("kw", 3, 0, 1) + cs.kset("kw", 5, 0, 1) + cs.kset("kw", 0, 0, 1) + show("wa-d0", "wa-d1", "wa-d2"),
      say="עכשיו המילה אִינְסַייטִינְג. אַיי: נשארה אחת. אֶן: נשארה אחת. סִי: נשאר אפס."),
    P("i שוב: אפס. t: אפס.", say="אַיי שוב: אפס. טִי: אפס.", do=cs.kset("kw", 3, 1, 2) + cs.kset("kw", 6, 0, 1) + show("wa-d3", "wa-d4")),
    P("ועוד i: המונה יורד למינוס אחת. אין עוד i במלאי, ולכן מוחזר אפס.",
      do=cs.kset("kw", 3, 2, 3) + show("kw-h3", "wa-r5", "w-res"),
      say="ועוד אַיי: המונה יורד למינוס אחת. אין עוד אַיי במלאי, ולכן מוחזר אפס."),
    P("וזו בדיוק התשובה בשאלה: בטקסט יש רק שתי i, ובמילה שלוש.", say="וזו בדיוק התשובה בשאלה: בטקסט יש רק שתי אַיי, ובמילה שלוש.", hold=0.3),
    P(f"מלכודת אחת: לבדוק רק אם כל אות קיימת. אז {m('inciting')} הייתה עוברת. צריך כמויות.",
      do=show("q-t1"), say="מלכודת אחת: לבדוק רק אם כל אות קיימת. אז אִינְסַייטִינְג הייתה עוברת, כי אַיי קיימת. צריך כמויות."),
    P("ומלכודת שנייה: לחפש כל אות בטקסט ולמחוק אותה. זה משנה את המחרוזת, וזו לולאה בתוך לולאה.",
      do=show("q-t2"), hold=0.5, say="ומלכודת שנייה: לחפש כל אות של וֶורְד בתוך טֶקְסְט ולמחוק אותה. זה גם משנה את המחרוזת, וגם לולאה בתוך לולאה."),
], stage='<div class="cc-stack" style="gap:30px">'
         + cs.counters("kw", LW, VW, size=40, hidden=True)
         + f'<div id="wa" class="h">{cs.cells("wa", list("inciting") + [Z], size=44)}</div>'
         + w_c.out("w-res", "word_in_text(" + D + T + D + ", " + D + "inciting" + D + ") == 0") + '</div>',
   panel=w_c.stem(QB["id"], f"{m('text = ' + D + T + D)}")
         + st.card("q-t1", "trap", "⚠️ רק \"האם האות קיימת\": שוכח כמויות")
         + st.card("q-t2", "trap", "⚠️ חיפוש ומחיקה: משנה את המחרוזת, ו-n·m"))

q2 = Scene("q2", "שאלה בסגנון מבחן", [
    P("שאלה שנייה, בסגנון מבחן: מחקו מהמחרוזת כל אות שמופיעה בה פעם אחת בלבד. את שאר האותיות משאירים, בכל העותקים."),
    P("איזה כלי? מוחקים במקום: קורא וכותב. אבל ההחלטה על כל תו תלויה בכל המחרוזת.", do=show("p-c1")),
    P("כשפוגשים את בִּי בהתחלה, עוד לא יודעים אם תופיע שוב. לכן צריך שתי סריקות.", do=show("p-c2")),
    P("סריקה ראשונה סופרת. בבָּאלוּן: בִּי, אֵיי ואֶן פעם אחת, אֶל ואוֹ פעמיים.", do=show("d-code", "dc-m2", "dc-m3", "da"),
      say="סריקה ראשונה סופרת. בבָּאלוּן: בִּי, אֵיי ואֶן פעם אחת, אֶל ואוֹ פעמיים."),
    P("סריקה שנייה: קורא וכותב. נשמר רק תו שהמונה שלו גדול מאחת.", do=hide("dc-m2", "dc-m3") + show("dc-m4", "dc-m5", "dc-m6")),
    P("בִּי ואֵיי נמחקות. שתי האֶל ושתי האוֹ נכתבות בתאים אפס עד שלוש. אֶן נמחקת.",
      do=cs.cset("da", 0, 0, 1) + cs.cset("da", 1, 0, 1) + cs.cset("da", 2, 0, 1) + cs.cset("da", 3, 0, 1)),
    P(f"ו-{NUL} בתא ארבע. התוצאה: אֶל אֶל אוֹ אוֹ.", do=hide("dc-m4", "dc-m5", "dc-m6") + show("dc-m7", "da-d5", "da-d6", "da-d7", "p-ok")
      + cs.cset("da", 4, 0, 1), say=f"ו{SAY_NUL} בתא ארבע. התוצאה: אֶל, אֶל, אוֹ, אוֹ.", hold=0.2),
    P("המלכודת: לנסות במעבר אחד, ולהחליט לפי מה שכבר נראה. אז את בִּי לא היה אפשר לשפוט בזמן.", do=show("p-c3")),
    P("והמקרה הקצה: אם כל האותיות יחידות, נשארת מחרוזת ריקה, וה-בֶּקְסְלֶש אפס בתא אפס דואג לזה.",
      do=show("p-c4"), hold=0.5, say=f"והמקרה הקצה: אם כל האותיות יחידות, נשארת מחרוזת ריקה, וה{SAY_NUL} בתא אפס דואג לזה."),
], stage='<div class="cc-stack" style="gap:24px">'
         f'<div id="d-code" class="h">{w_c.code("dc", D_SRC, size=24)}</div>'
         f'<div id="da" class="h">{cs.cells("da", DC, size=46)}</div></div>',
   panel=w_c.stem(None, f"כתבו {m('void dropSingles(char *s)')}: מחיקה של כל אות שמופיעה פעם אחת בדיוק. בסדר גודל של n.")
         + st.card("p-c1", "rule", "🔑 מוחקים במקום ← קורא וכותב")
         + st.card("p-c2", "rule", "🔑 תלוי בכל המחרוזת ← שתי סריקות")
         + f'<div id="p-ok" class="h">{w_c.out("p-oko", D + DW + D + " -> " + D + DR + D, hidden=False, size=26)}</div>'
         + st.card("p-c3", "trap", "⚠️ מעבר אחד לא יודע מה יבוא")
         + st.card("p-c4", "ex", f"{m(D + 'abc' + D)} ← מחרוזת ריקה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום השלב: קוראים את השאלה, ומחפשים את הכלי.", do=show("r-1")),
    P("כמויות של אותיות: מערך מונים. מחיקה במקום: קורא וכותב. החלטה שתלויה בכל המחרוזת: שתי סריקות.", do=show("r-2")),
    P("לפני שמגישים: האם המערך אותחל? האם יש בֶּקְסְלֶש אפס בסוף? מה קורה בתיקו, ובמחרוזת ריקה?", do=show("r-3"),
      say=f"לפני שמגישים: האם המערך אותחל? האם יש {SAY_NUL} בסוף? מה קורה בתיקו, ובמחרוזת ריקה?"),
    P("ותמיד מריצים ביד על הדוגמה מהשאלה. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="cc-stack">' + w_c.code("rc", W_SRC, size=25) + '</div>',
   panel=st.card("r-1", "rule", "🔑 קודם הכלי, אחר כך הקוד")
         + st.card("r-2", "ex", "מונים · קורא וכותב · שתי סריקות")
         + st.card("r-3", "trap", f"⚠️ {m('= {0}')} · {NUL} · תיקו · ריקה")
         + st.card("r-4", "rule", "🔑 מריצים ביד על הדוגמה"))

SCENES = [title, tools, q1a, q1b, q2, recap]
w_c.no_latin(SCENES)
VIDEO = Video("S09", "c_strings", "בוס: שאלות מבחן אמיתיות", SCENES, bank={"25A-B-Q3": None})
