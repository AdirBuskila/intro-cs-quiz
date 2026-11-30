# -*- coding: utf-8 -*-
"""Shared C-code widgets for every course of this app (recursion, c_strings, matrices, array_algos). CSS: w_c.css,
every class prefixed cc-. Course widgets (w_<course>.py) import this module; do not copy it.

Stage pieces (ids are what the scripts show/hide):
  code(pfx, src, tags=...)  C listing in Consolas, LTR, light syntax colouring. {pfx}-l<k> line k (0-based),
                            {pfx}-m<k> teal bar behind line k (the line running now), {pfx}-x<k> red bar (a wrong /
                            trap line), {pfx}-t<k> a hidden Hebrew tag at the end of line k (tags={k: "בסיס"}).
                            Never put Hebrew inside the code itself (Consolas has no Hebrew): use tags.
  m(s)                      inline code <code> (Consolas, LTR isolate) for subtitles, cards and panels: P(f"... {m('f(3)')} ...",
                            say="... אֶף של שלוש ..."). A subtitle with code always needs say=.
  out(pfx, text)            a console box with the program's output ({pfx}), Consolas
  stem(qid, html)           the exam question header for the side panel (qid None -> "בסגנון מבחן")

Correctness:
  run(src) / main_of(code, body) / check(code, body, expected)
                            compile and run C with clang (the course checkers use the same compiler). Returns stdout,
                            "CRASH" or "COMPILE_ERROR". On a machine with no C compiler (the GitHub render runner may
                            have none) run() returns None and check() is skipped, so scripts must ALSO assert their
                            values with a Python mirror of the function (that part always runs).
  no_latin(scenes)          the voice misreads Latin letters: every spoken phrase must be Hebrew, digits, punctuation.
"""
import hashlib
import html as _html
import os
import pathlib
import re
import shutil
import subprocess
import tempfile

LATIN = re.compile(r"[A-Za-z]")
_CLANGS = [os.environ.get("CLANG", ""),
           r"C:\Users\Adir\AppData\Local\Programs\Swift\Toolchains\6.1.0+Asserts\usr\bin\clang.exe",
           r"C:\Program Files\LLVM\bin\clang.exe", shutil.which("clang") or "", shutil.which("gcc") or ""]
CC = next((c for c in _CLANGS if c and pathlib.Path(c).exists()), None)
PRE = "#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n"
_TMP = pathlib.Path(tempfile.gettempdir()) / "intro_cs_video_cc"
_CACHE = {}


def esc(s):
    return _html.escape(s, quote=True)


def _h(hidden):
    return " h" if hidden else ""


# ---------------------------------------------------------------- running C
def run(src, timeout=8):
    """full program -> stdout | 'CRASH' | 'COMPILE_ERROR' | None (no compiler on this machine)"""
    if CC is None:
        return None
    key = hashlib.sha1(src.encode()).hexdigest()[:16]
    if key in _CACHE:
        return _CACHE[key]
    _TMP.mkdir(exist_ok=True)
    c, exe = _TMP / f"{key}.c", _TMP / f"{key}.exe"
    c.write_text(src, encoding="utf-8")
    p = subprocess.run([CC, "-O0", "-w", str(c), "-o", str(exe)], capture_output=True, text=True)
    if p.returncode != 0:
        r = "COMPILE_ERROR"
    else:
        try:
            q = subprocess.run([str(exe)], capture_output=True, timeout=timeout)
            r = q.stdout.decode("utf-8", "replace").replace("\r\n", "\n") if q.returncode == 0 else "CRASH"
        except subprocess.TimeoutExpired:
            r = "CRASH"
    _CACHE[key] = r
    return r


def main_of(code, body):
    """the shown code + a main() that runs `body` (statements), with the usual headers"""
    return PRE + code + "\nint main(void) { " + body + " return 0; }\n"


def check(code, body, expected):
    """compile the shown code, run `body` in main and assert the printed output (skipped without a compiler)"""
    got = run(main_of(code, body))
    if got is not None:
        assert got == expected, f"C run printed {got!r}, expected {expected!r}"
    return got


# ---------------------------------------------------------------- code panel
KW = (r"\b(int|char|void|double|float|long|unsigned|short|const|static|struct|return|if|else|for|while|do|break|"
      r"continue|sizeof|NULL|define|include|switch|case|default)\b")


def _hl_plain(s):
    def tok(m):
        t = m.group(0)
        if t[0].isdigit():
            return f'<span class="cc-num">{t}</span>'
        if re.fullmatch(KW, t):
            return f'<span class="cc-kw">{t}</span>'
        return esc(t)
    return re.sub(r"\d+|\w+|[^\w]+", tok, s)


def _hl(line):
    out, pos = [], 0
    for mm in re.finditer(r'("(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'|//.*$|/\*.*?\*/)', line):
        out.append(_hl_plain(line[pos:mm.start()]))
        t = mm.group(0)
        cls = "cc-cm" if t.startswith("/") else "cc-str"
        out.append(f'<span class="{cls}">{esc(t)}</span>')
        pos = mm.end()
    out.append(_hl_plain(line[pos:]))
    return "".join(out)


def code(pfx, src, hidden=False, size=30, title=None, width=None, tags=None, lines_hidden=()):
    """src: the C text (exactly what the script verified). tags: {line: hebrew} shown at the line end (hidden)."""
    tags = tags or {}
    rows = []
    for k, line in enumerate(src.strip("\n").split("\n")):
        assert not re.search(r"[֐-׿]", line), f"Hebrew inside code line {k}: use tags= instead"
        tag = f'<span id="{pfx}-t{k}" class="cc-tag h">{esc(tags[k])}</span>' if k in tags else ""
        rows.append(f'<div id="{pfx}-l{k}" class="cc-ln{_h(k in lines_hidden)}"><i id="{pfx}-m{k}" class="cc-mark h"></i>'
                    f'<i id="{pfx}-x{k}" class="cc-bad h"></i><span class="cc-tx">{_hl(line) or "&nbsp;"}</span>{tag}</div>')
    head = f'<div class="cc-title">{esc(title)}</div>' if title else ""
    w = f"width:{width}px;" if width else ""
    return (f'<div class="cc-code{_h(hidden)}" id="{pfx}" dir="ltr" style="font-size:{size}px;{w}">'
            f'{head}{"".join(rows)}</div>')


def m(s):
    """inline code for subtitles / cards / panels: a bare <code> (short, so the subtitle length gate counts little)"""
    return f"<code>{esc(s)}</code>"


def out(pfx, text, hidden=True, size=30):
    return f'<div id="{pfx}" class="cc-out{_h(hidden)}" dir="ltr" style="font-size:{size}px">{esc(text)}</div>'


def stem(qid, html_):
    tag = f'<span class="qid">{esc(qid)}</span>' if qid else '<span class="qid">בסגנון מבחן</span>'
    return f'<div class="qstem">{tag}{html_}</div>'


# ---------------------------------------------------------------- spoken-text gate
def no_latin(scenes):
    bad = [(S.key, p.say) for S in scenes for p in S.phrases if LATIN.search(p.say)]
    assert not bad, "Latin letters in spoken text (give say= in Hebrew):\n  " + "\n  ".join(f"[{k}] {s}" for k, s in bad)
