# Video plan: מבוא למדעי המחשב (intro-cs-quiz)

One video per guided level, presenter Shosh, 4–6 minutes: title → idea → 1–2 worked examples animated step by step →
one exam question (or part) with its trap → ~20 s recap. Boss levels become walkthroughs of 2–3 exam questions that the
boss quiz does not use. Video id = course letter + level number (`videos/app_config.py`):
**R** = recursion, **S** = c_strings, **M** = matrices, **A** = array_algos.

Rules for the anchors: the id must not be in `app_config.quiz_ids()` (23 ids: every `bankId` of every level file) and
must not be a content twin of a quiz item. Every bank question here is open (no `correctId`): `bank={id: None}`.
"original בסגנון מבחן" = an own question in exam style (`bank={}`). Worked examples are the planned ones; a course agent
may change them, but never to a function/array/string used by any quiz question of its course.
Each bank anchor is used once across the whole app (no two videos solve the same exam question).

Code is shown with `w_c.code()` (Consolas) and spelled out in Hebrew in `say=`. Values are asserted by a Python mirror
and, where clang exists, by running the exact code on screen (`w_c.check`).

## recursion (R01–R10, boss R10)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| R01 | C01 | קריאה, בסיס וצעד | לזהות מקרה בסיס וצעד רקורסיבי, ולחשב מה מחזירה פונקציה רקורסיבית קטנה | – | `f(n)=n*n+f(n-1)`, f(3)=14 on a call stack; `g(n)=1+g(n/2)`, g(8)=3, and g(0) never reaches its base | 19A-B-Q1 (fn(x,y) with ±1 steps = x+y) — **written** |
| R02 | C02 | עוקבים אחרי ערכים מוחזרים | לעקוב אחרי רקורסיה בטבלה, ולהבין מה פונקציה רקורסיבית מחשבת בכלל | – | trace table for `t(n)=t(n-1)+3` (base 1), then "what does it compute" for `m(a,b)=m(a-b,b)+1` (quotient) | original בסגנון מבחן ("מה מחזירה הפונקציה? בחרו ונמקו", like 19A-x-Q1) |
| R03 | C03 | לפני או אחרי הקריאה: סדר ההדפסה | לקבוע באיזה סדר פונקציה רקורסיבית מדפיסה, לפי מקום ה-printf | – | printf before the call (countdown 3 2 1) vs after (1 2 3), and a function with both (stack picture) | original בסגנון מבחן (output of a print-before-and-after function) |
| R04 | C04 | ספרות של מספר | לפרק מספר לספרות עם `n % 10` ו-`n / 10`, ולבחור מקרה בסיס נכון | – | largest digit of 5293; count of even digits of 48120 (base n==0 vs n<10) | 19A-B-Q2 (digit parity by position) |
| R05 | C05 | מערכים ברקורסיה | לעבור על מערך ברקורסיה עם אינדקס או עם `arr + 1`, ולבחור נכון את הבסיס | – | count negatives with `a[n-1]` and n-1; min of array with `arr+1` | 24A-B-Q3 (is_zero on two sorted arrays) |
| R06 | C06 | מחרוזות ברקורסיה | לעבור על מחרוזת עם `*s` ו-`s + 1` ולעצור בסוף המחרוזת | – | length of a string; count of digits in "a1b22" | original בסגנון מבחן (recursive string check, e.g. all characters lowercase) |
| R07 | C07 | שתי קריאות: עץ קריאות | לעקוב אחרי פונקציה שקוראת לעצמה פעמיים, לספור קריאות ולהבין למה הזמן מעריכי | – | call tree of `t(n)=t(n-1)+t(n-2)` with bases t(0)=1,t(1)=1 for n=4 (not fib/w); counting calls of a binary split | original בסגנון מבחן (count the calls / output of a two-call function) |
| R08 | C08 | מלכודות: בסיס שלא מושג ועוד | לזהות רקורסיה אינסופית, בסיס שהצעד מדלג מעליו, ומשתנים שנשמרים בין קריאות | – | `n-2` from an odd n skipping base 0 (own function, not C08-Q1/Q2); a `static` counter vs a local one | original בסגנון מבחן (find the bug / which call never ends) |
| R09 | C09 | לכתוב פונקציה רקורסיבית | לכתוב פונקציה רקורסיבית מאפס לפי שלוש שאלות: בסיס, צעד, וחיבור | – | write "sum of digits at odd positions"; write "is the array alternating in sign" | original בסגנון מבחן (write a recursive function) |
| R10 | C10 | מבחן גמר: שאלות אמיתיות | לפתור שאלות רקורסיה אמיתיות מהמבחנים, בלי רמזים | **boss** | 2–3 exam walkthroughs | 25A-B-Q1 (check_parity on an array), 23A-A-Q4 (waterfill, four calls + marking) |

Not usable for recursion: 19A-A-Q1, 19A-A-Q2, 20A-A-Q1a, 20A-A-Q2, 22A-A-Q2, 22A-B-Q2, 24A-A-Q3, 25A-A-Q3 (quiz/boss ids);
20A-A-Q1b, 20A-A-Q1c (same function and array as the C05 quiz item 20A-A-Q1a: content twins).

## c_strings (S01–S09, boss S09)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| S01 | C01 | תו הוא מספר, מחרוזת נגמרת ב-'\0' | מה מחזיקה מחרוזת בזיכרון, וההבדל בין גודל המערך לאורך המחרוזת | – | `char s[8] = "cat"` as 8 boxes with '\0'; `'d' - 'a'` = 3, printing with %c and %d | original בסגנון מבחן (sizeof vs strlen of a declared array) |
| S02 | C02 | לעבור על מחרוזת | לולאה שעוברת על מחרוזת וסופרת תווים, ומה עולה strlen | – | count spaces in "to be or"; `strlen` inside the loop condition → O(n²) | original בסגנון מבחן (complexity of a loop with strlen) |
| S03 | C03 | אותיות וספרות כמספרים | בדיקת טווח של תווים, ספרה לערך, אות לאינדקס, מספר ממחרוזת | – | "4096" → 4096 with `v = v*10 + (c-'0')`; uppercase check and `c - 'A'` | original בסגנון מבחן (string to number with a sign) |
| S04 | C04 | פונקציות string.h והעתקה | להשוות, להעתיק ולהקצות מחרוזות נכון; strcpy, strcat, strcmp | – | strcmp sign of "abc" vs "abd"; malloc(strlen+1) + strcpy | original בסגנון מבחן (find the bug: `s1 == s2`, missing +1) |
| S05 | C05 | שני אינדקסים: פלינדרום והיפוך | לעבור על מחרוזת משני הקצוות, פלינדרום והיפוך במקום | – | "level" with i,j; in-place reverse of "abcde" | original בסגנון מבחן (palindrome ignoring spaces) |
| S06 | C06 | מערך עזר של 26 מונים | לספור אותיות במעבר אחד; אנגרמה, אות שכיחה ואות יחידה | – | counts of "banana"; anagram "listen"/"silent" with one counter array | original בסגנון מבחן (first letter that appears once) |
| S07 | C07 | אינדקס שנגזר מהנתונים | לספור הפרשים, סכומים ומספרים דו-ספרתיים של זוגות צמודים ולמצוא את השכיח | – | most common two-digit pair in "31313"; difference counts of adjacent letters | original בסגנון מבחן |
| S08 | C08 | כתיבה במקום: קורא וכותב | לסנן ולקצר מחרוזת בתוך עצמה, ולסמן תווים שכבר נכתבו | – | remove digits from "a1b2c" with read/write indices; drop repeated letters keeping the first | original בסגנון מבחן |
| S09 | C09 | בוס: שאלות מבחן אמיתיות | לזהות איזה כלי מתאים לשאלת מחרוזות במבחן ולפתור אותה | **boss** | 2–3 exam walkthroughs | 25A-B-Q3 (build `word` from the letters of `text`: 26 counters) + 1–2 original בסגנון מבחן |

Not usable for strings: 22A-A-Q3, 22A-B-Q3, 23A-A-Q2, 24A-A-Q2, 24A-B-Q2 (boss ids). 25A-B-Q3 is the only free strings
question, so it goes to the boss video; S06 must not solve it.

## matrices (M01–M08, boss M08)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| M01 | C01 | שורה, עמודה, תא | להצהיר על מערך דו-ממדי, לקרוא תא לפי שורה ועמודה, ואיך הוא שמור בזיכרון | – | `int a[3][4]`, a[1][2], row-major address `i*C + j` | original בסגנון מבחן (which cell holds a given value / offset) |
| M02 | C02 | לעבור על כל התאים | שתי לולאות מקוננות: סכום, ספירה ומקסימום | – | sum and max of a 3×3; count of negatives | original בסגנון מבחן |
| M03 | C03 | סכום שורה וסכום עמודה | סכום שורה או עמודה, והשוואת השורות לסכום ייחוס | – | row sums of a 3×4; "all rows equal" with reference = row 0 | original בסגנון מבחן (all column sums equal) |
| M04 | C04 | האלכסון הראשי והמשני | לגשת לאלכסונים בלולאה אחת, ולזהות לפי התנאי אם תא על אלכסון | – | `a[i][i]`, `a[i][N-1-i]` on 4×4; the middle cell of odd N counted once | 19A-A-Q6 (almost magic square: rows, columns, both diagonals) |
| M05 | C05 | מטריצה כפרמטר לפונקציה | חתימה נכונה, למה חייבים את מספר העמודות, והפונקציה משנה את המקור | – | `void zeroRow(int m[][4], int r)` changes the caller's matrix; why `int m[][]` does not compile | original בסגנון מבחן (which signature compiles) |
| M06 | C06 | שכנים וגבולות | לבדוק תא ושכניו בלי לחרוג, ולעבור על חלונות 3x3 | – | count neighbours of a corner/edge/inner cell with bounds checks | 19A-B-Q6 (neighbours, efficient) |
| M07 | C07 | הזזה, סימטריה וחיפוש | להזיז ולהחליף שורות בלי לדרוס, סימטריה בלי לספור פעמיים, חיפוש מהפינה | – | swap two rows with a temp; staircase search for 9 in a sorted 4×4 | original בסגנון מבחן |
| M08 | C08 | מבחן גמר: מטריצות | שאלות מטריצות אמיתיות: סכומי שורה ועמודה, חלונות 3x3, סימטריה | **boss** | 2–3 exam walkthroughs | 25A-B-Q4 (count all-ones 3×3 sub-squares) + 1–2 original בסגנון מבחן |

Not usable for matrices: 20A-A-Q5a, 20A-A-Q5b, 22A-B-Q1a, 22A-B-Q1b, 25A-A-Q4 (boss ids).

## array_algos (A01–A08, boss A08)

| Video | Level | Title | Goal | Boss | Worked examples | Exam anchor |
|---|---|---|---|---|---|---|
| A01 | C01 | סופרים איטרציות | לספור כמה פעמים רץ גוף לולאה, ולקבוע O(1) או O(n) | – | `for (i = 0; i < n; i += 2)` for n = 10 and 1000; two loops in a row = 2n | original בסגנון מבחן (order of a function with an early return) |
| A02 | C02 | לולאות מקוננות ולולאות שמחצות | סדר גודל של לולאה בתוך לולאה, לולאה שמכפילה את המונה, ושילוב | – | `j < i` triangle count n(n-1)/2; `i *= 2` → log n; outer n × inner log n | original בסגנון מבחן |
| A03 | C03 | מערך ספירה | שכיחויות במערך עזר ב-O(n), וזוגיות של שכיחות | – | counts of {2,0,2,1,2} in range 0..3; "every value appears an even number of times" | 19A-B-Q3a (number of distinct values in 0..n-1) |
| A04 | C04 | מעבר יחיד וסכום רץ | משתנה שמתעדכן במעבר אחד במקום חישוב חוזר, O(n) | – | prefix sums; running max instead of an inner loop | 22A-B-Q4 (maxmax: print every new maximum, no array, O(n)) |
| A05 | C05 | שני מצביעים משני הקצוות | שני אינדקסים שמתקרבים זה לזה, ולמה זה O(n) | – | pair with sum 10 in a sorted array; reverse in place | 19A-A-Q5 (x in a, y in b with x+y=d) |
| A06 | C06 | שני מערכים ממוינים ומערך עם זוגות | מעבר אחד על שני מערכים ממוינים (O(m+n)), וסידור במקום בלי מערך עזר | – | merge-style count of common values; partition evens before odds with swaps | 20A-A-Q3a (rearrange B: common with A first) |
| A07 | C07 | בוחרים שיטה לפי הדרישות | לקרוא את הדרישות ולבחור טכניקה, בלי לולאות חבויות | – | the same task under three requirement sets (range known → counting array; sorted → two pointers; neither → sort first) | 24A-B-Q4 (most repeated value, array may change) |
| A08 | C08 | בוס: שאלות מבחן אמיתיות | שאלות מערכים וסיבוכיות מהמבחנים: מערך ספירה, שני מצביעים, סכום רץ, החלפות במקום | **boss** | 2–3 exam walkthroughs | 19A-B-Q4 (is b a cyclic rotation of a), 19A-B-Q3b (shortest prefix holding every value) |

Not usable for array_algos: 19A-A-Q3a, 19A-A-Q4, 20A-A-Q3b, 23A-A-Q1, 25A-A-Q1 (boss ids); 19A-A-Q3b (the bonus part of
the boss item 19A-A-Q3a, same context: treat as a twin).

## Free bank questions left over (for replacements)
19A-A-Q3b (see above), 20A-A-Q4a/22A-A-Q4/25A-A-Q2/25A-B-Q2/24A-A-Q4 (binary search), 19A-B-Q5/23A-A-Q3
(sorting/merge), 24A-B-Q1 (pointers), 24A-A-Q1 (lcm), 22A-A-Q1 (structs). Check the twin rule before using one.
