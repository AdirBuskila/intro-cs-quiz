# -*- coding: utf-8 -*-
"""array_algos-course widgets (A01..A08), CSS w_array_algos.css, every class prefixed aa-. Code panels come from w_c.

  arr(pfx, vals, ptrs=..., size=..., cw=...)
        an array as a row of cells with the indices under it. vals[k] is a value or a list of successive values
        (a cell that changes: counting array, swaps); None = an empty cell. Ids: {pfx}-c<k> cell,
        {pfx}-v<k>-<j> value j of cell k (j > 0 hidden: hide j, show j+1), {pfx}-h<k> "current" ring,
        {pfx}-g<k> green fill (found / done), {pfx}-r<k> dark fill (thrown away), {pfx}-<name><k> pointer `name`
        at cell k (hidden). ptrs = [("lo", "bot"), ("hi", "top")]: one row per pointer name, above or below.
  var(pfx, name, vals)   a labelled variable box "name = v" with successive values {pfx}-<j> (j > 0 hidden)
  tab(pfx, head, rows)   a small table; rows hidden ({pfx}-r<i>), cells {pfx}-r<i>c<j>; cols_hidden -> those
                         cells start hidden too (reveal them one by one)
"""
import re
from w_c import esc, _h


def _vals(v):
    return list(v) if isinstance(v, (list, tuple)) else [v]


def arr(pfx, vals, ptrs=(), size=38, cw=None, idx=True, hidden=False, idx_from=0):
    cw = cw or round(size * 1.85)
    ch = round(size * 1.6)
    st = f"width:{cw}px"
    top = [p for p in ptrs if p[1] == "top"]
    bot = [p for p in ptrs if p[1] != "top"]

    def prow(name, side):
        arrow = "&#8595;" if side == "top" else "&#8593;"
        return ('<div class="aa-row">' + "".join(
            f'<span class="aa-slot" style="{st}"><b id="{pfx}-{name}{k}" class="aa-ptr h">'
            + (f"{esc(name)}{arrow}" if side == "top" else f"{arrow}{esc(name)}") + "</b></span>"
            for k in range(len(vals))) + "</div>")

    cells = []
    for k, v in enumerate(vals):
        spans = "".join(f'<span id="{pfx}-v{k}-{j}" class="{"h" if j else ""}">{"" if x is None else esc(str(x))}</span>'
                        for j, x in enumerate(_vals(v)))
        cells.append(f'<div id="{pfx}-c{k}" class="aa-cell" style="{st};height:{ch}px">'
                     f'<i id="{pfx}-g{k}" class="aa-ok h"></i><i id="{pfx}-r{k}" class="aa-off h"></i>'
                     f'{spans}<i id="{pfx}-h{k}" class="aa-cur h"></i></div>')
    rows = [prow(n, s) for n, s in top] + ['<div class="aa-row">' + "".join(cells) + "</div>"]
    if idx:
        rows.append('<div class="aa-row aa-idx">' + "".join(f'<span style="{st}">{k + idx_from}</span>'
                                                            for k in range(len(vals))) + "</div>")
    rows += [prow(n, s) for n, s in bot]
    return f'<div class="aa-arr{_h(hidden)}" id="{pfx}" dir="ltr" style="font-size:{size}px">{"".join(rows)}</div>'


def var(pfx, name, vals, size=34, hidden=False):
    spans = "".join(f'<span id="{pfx}-{j}" class="{"h" if j else ""}">{esc(str(x))}</span>' for j, x in enumerate(_vals(vals)))
    return (f'<div class="aa-var{_h(hidden)}" id="{pfx}" dir="ltr" style="font-size:{size}px">'
            f'<span class="aa-vn">{esc(name)} =</span><span class="aa-vv">{spans}</span></div>')


def tab(pfx, head, rows, size=30, hidden=True, cols_hidden=(), raw=False):
    """head: column titles (html, may be Hebrew); rows: lists of cell texts (escaped unless raw)"""
    th = "".join(f"<th>{h}</th>" for h in head)
    body = []
    for i, r in enumerate(rows):
        tds = "".join(f'<td id="{pfx}-r{i}c{j}" class="{"h" if j in cols_hidden else ""}"'
                      f'{" dir=" + chr(34) + "rtl" + chr(34) if re.search("[֐-׿]", str(c)) else ""}>{c if raw else esc(str(c))}</td>'
                      for j, c in enumerate(r))
        body.append(f'<tr id="{pfx}-r{i}" class="{"h" if hidden else ""}">{tds}</tr>')
    return (f'<table class="aa-tab" id="{pfx}" style="font-size:{size}px"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')


def grid(pfx, rows, cols, size=40, rlabel="i", clabel="j", hidden=False):
    """an iteration grid: row r = one value of the outer index, column c = one value of the inner index.
    Cell ids {pfx}-<r>-<c> (a lit fill, hidden), row labels {pfx}-rl<r>."""
    s = round(size * 1.25)
    head = (f'<div class="aa-grow"><span class="aa-gl" style="width:{s * 1.6:.0f}px">{esc(rlabel)}&#8595; {esc(clabel)}&#8594;</span>'
            + "".join(f'<span class="aa-gl" style="width:{s}px">{c}</span>' for c in range(cols)) + "</div>")
    body = []
    for r in range(rows):
        cells = "".join(f'<span class="aa-gc" style="width:{s}px;height:{s}px"><i id="{pfx}-{r}-{c}" class="aa-gf h"></i></span>'
                        for c in range(cols))
        body.append(f'<div class="aa-grow"><span id="{pfx}-rl{r}" class="aa-gl" style="width:{s * 1.6:.0f}px">{r}</span>{cells}</div>')
    return f'<div class="aa-grid{_h(hidden)}" id="{pfx}" dir="ltr" style="font-size:{size}px">{head}{"".join(body)}</div>'
