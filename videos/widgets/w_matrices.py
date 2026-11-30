# -*- coding: utf-8 -*-
"""Matrices-course widgets (M01..M08), CSS w_matrices.css, every class prefixed mx-. Code panels come from w_c.

  grid(pfx, M, ...)    the matrix as a table of cells with row / column index labels. Ids:
                       {pfx}-c<i>-<j> cell, {pfx}-o<i>-<j> its value, {pfx}-n<i>-<j> a new value (alt=, hidden),
                       {pfx}-h<i>-<j> teal highlight, {pfx}-x<i>-<j> red highlight, {pfx}-g<i>-<j> green highlight,
                       {pfx}-R<i> outline of row i, {pfx}-C<j> outline of column j, {pfx}-D0 / {pfx}-D1 the main /
                       secondary diagonal (square only), {pfx}-w<r>-<c> a k x k window with top-left (r, c),
                       {pfx}-rs<i> a note right of row i, {pfx}-cs<j> a note under column j (rsum= / csum= texts),
                       {pfx}-<key> another note right of row i (side=[(key, i, text, css colour)]).
  strip(pfx, vals, C)  the same cells as one row in memory (row after row), the position under each box.
                       Ids: {pfx}-k<n> highlight of box n, {pfx}-b<r> the bracket "שורה r" over row r's boxes.
All values are what the script computed and asserted; the widget draws, it never computes.
"""
from w_c import esc, _h


def grid(pfx, M, cell=74, size=34, labels=True, alt=None, windows=(), win=3, rsum=None, csum=None, hidden=False,
         diag=False, note_w=150, side=()):
    R, C = len(M), len(M[0])
    alt = alt or {}
    lab = round(cell * 0.62) if labels else 0
    W = lab + C * cell + (note_w if rsum else 0)
    H = lab + R * cell + (round(cell * 0.8) if csum else 0)
    o = [f'<div class="mx-grid{_h(hidden)}" id="{pfx}" dir="ltr" style="width:{W}px;height:{H}px;font-size:{size}px">']
    if labels:
        for j in range(C):
            o.append(f'<span class="mx-lab" style="left:{lab + j * cell}px;top:0;width:{cell}px;height:{lab}px">{j}</span>')
        for i in range(R):
            o.append(f'<span class="mx-lab" style="left:0;top:{lab + i * cell}px;width:{lab}px;height:{cell}px">{i}</span>')
    for i in range(R):
        for j in range(C):
            new = (f'<span id="{pfx}-n{i}-{j}" class="mx-v mx-new h">{esc(str(alt[(i, j)]))}</span>'
                   if (i, j) in alt else "")
            o.append(f'<div class="mx-cell" id="{pfx}-c{i}-{j}" style="left:{lab + j * cell}px;top:{lab + i * cell}px;'
                     f'width:{cell}px;height:{cell}px"><i id="{pfx}-h{i}-{j}" class="mx-hi h"></i>'
                     f'<i id="{pfx}-g{i}-{j}" class="mx-ok h"></i><i id="{pfx}-x{i}-{j}" class="mx-bad h"></i>'
                     f'<span id="{pfx}-o{i}-{j}" class="mx-v">{esc(str(M[i][j]))}</span>{new}</div>')
    for i in range(R):
        o.append(f'<i id="{pfx}-R{i}" class="mx-band h" style="left:{lab - 4}px;top:{lab + i * cell - 4}px;'
                 f'width:{C * cell + 8}px;height:{cell + 8}px"></i>')
    for j in range(C):
        o.append(f'<i id="{pfx}-C{j}" class="mx-band mx-col h" style="left:{lab + j * cell - 4}px;top:{lab - 4}px;'
                 f'width:{cell + 8}px;height:{R * cell + 8}px"></i>')
    if diag:
        assert R == C, "diagonals need a square matrix"
        for d in (0, 1):
            pts = []
            for k in range(R):
                jj = k if d == 0 else R - 1 - k
                pts.append(f'<i class="mx-dcell" style="left:{lab + jj * cell + 4}px;top:{lab + k * cell + 4}px;'
                           f'width:{cell - 8}px;height:{cell - 8}px"></i>')
            o.append(f'<div id="{pfx}-D{d}" class="mx-diag mx-d{d} h">{"".join(pts)}</div>')
    for (r, c) in windows:
        assert r + win <= R and c + win <= C, "window outside the matrix"
        o.append(f'<i id="{pfx}-w{r}-{c}" class="mx-win h" style="left:{lab + c * cell - 6}px;top:{lab + r * cell - 6}px;'
                 f'width:{win * cell + 12}px;height:{win * cell + 12}px"></i>')
    if rsum:
        for i, t in enumerate(rsum):
            if t is not None:
                o.append(f'<span id="{pfx}-rs{i}" class="mx-note h" style="left:{lab + C * cell + 18}px;'
                         f'top:{lab + i * cell}px;height:{cell}px">{t}</span>')
    for key, i, t, color in side:          # another note right of row i: id {pfx}-<key>, shown instead of / next to rs<i>
        o.append(f'<span id="{pfx}-{key}" class="mx-note h" style="left:{lab + C * cell + 18}px;top:{lab + i * cell}px;'
                 f'height:{cell}px;color:{color}">{t}</span>')
    if csum:
        for j, t in enumerate(csum):
            if t is not None:
                o.append(f'<span id="{pfx}-cs{j}" class="mx-note mx-cn h" style="left:{lab + j * cell}px;'
                         f'top:{lab + R * cell + 6}px;width:{cell}px">{t}</span>')
    o.append("</div>")
    return "".join(o)


def strip(pfx, vals, C, cell=58, size=28, brackets=True, hidden=False):
    """vals: the cells in memory order; C: cells per row (for the row tint and the brackets)"""
    n = len(vals)
    top = 46 if brackets else 0
    o = [f'<div class="mx-strip{_h(hidden)}" id="{pfx}" dir="ltr" style="width:{n * cell}px;height:{top + cell + 40}px;'
         f'font-size:{size}px">']
    if brackets:
        for r in range(n // C):
            o.append(f'<span id="{pfx}-b{r}" class="mx-br" style="left:{r * C * cell + 3}px;width:{C * cell - 6}px">'
                     f'שורה {r}</span>')
    for k, v in enumerate(vals):
        tint = " mx-odd" if (k // C) % 2 else ""
        o.append(f'<div class="mx-box{tint}" style="left:{k * cell}px;top:{top}px;width:{cell}px;height:{cell}px">'
                 f'<i id="{pfx}-k{k}" class="mx-hi h"></i><span class="mx-v">{esc(str(v))}</span></div>'
                 f'<span class="mx-pos" style="left:{k * cell}px;top:{top + cell + 4}px;width:{cell}px">{k}</span>')
    o.append("</div>")
    return "".join(o)
