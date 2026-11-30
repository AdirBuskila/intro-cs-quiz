# -*- coding: utf-8 -*-
"""Strings-course widgets (S01..S09), CSS w_c_strings.css, every class prefixed cs-. Code panels come from w_c.

  cells(pfx, vals, ...)   a char array as a row of boxes, LTR, index under each box.
                          vals: one entry per cell, either a value or a list of the values the cell takes over time
                          (the first one shows; each value is a stacked layer). A value is shown as a char ('a'),
                          "\\0" in the terminator style, "?" as garbage, or any short text.
                          Ids: {pfx}-c<k> the cell (hidden if hidden=True), {pfx}-v<k>-<j> layer j of cell k,
                          {pfx}-h<k> teal highlight, {pfx}-r<k> red highlight, {pfx}-d<k> dimmed (done / dropped),
                          {pfx}-all a frame around the whole array, {pfx}-n<k> the ASCII code under the cell (codes=True), {pfx}-<p><k> pointer p under cell k
                          (ptrs=("i", "j"): one row per pointer, hidden).
  cset(pfx, k, a, b)      do-list: cell k goes from layer a to layer b
  mv(pfx, p, a, b)        do-list: pointer p moves from cell a to cell b (a None: appears)
  counters(pfx, labels, values, ...)
                          a row of counter boxes. labels: html above each box; values: per box the list of values it
                          takes (first shows). Ids: {pfx}-b<k> box (hidden if hidden=True), {pfx}-k<k>-<j> layer j,
                          {pfx}-h<k> highlight, {pfx}-s<k> the sublabel under the box (sub=[...], e.g. the index).
  kset(pfx, k, a, b)      do-list: counter k goes from layer a to layer b
  row(*html)              a flex row (gap) for putting widgets side by side
"""
from w_c import esc, _h


def _cv(v):
    if v == "\\0":
        return '<span class="cs-nul">\\0</span>'
    if v == "?":
        return '<span class="cs-garb">?</span>'
    if v == " ":
        return '<span class="cs-sp">&#9251;</span>'
    return esc(v)


def cells(pfx, vals, size=56, hidden=False, idx=True, codes=None, ptrs=(), first=0, width=None):
    w = width or round(size * 1.45)
    cols = []
    for k, v in enumerate(vals):
        layers = v if isinstance(v, list) else [v]
        lay = "".join(f'<b id="{pfx}-v{k}-{j}" class="cs-lay{" h" if j else ""}">{_cv(x)}</b>'
                      for j, x in enumerate(layers))
        code = (f'<span id="{pfx}-n{k}" class="cs-code h">{esc(str(codes[k]))}</span>' if codes else "")
        ix = f'<span class="cs-ix">{k + first}</span>' if idx else ""
        pr = "".join(f'<span id="{pfx}-{p}{k}" class="cs-ptr h">&#9650;{esc(p)}</span>' for p in ptrs)
        cols.append(f'<div class="cs-col" style="width:{w}px">'
                    f'<div id="{pfx}-c{k}" class="cs-cell{_h(hidden)}" style="width:{w}px;height:{round(size * 1.5)}px">'
                    f'<i id="{pfx}-h{k}" class="cs-hi h"></i><i id="{pfx}-r{k}" class="cs-red h"></i>{lay}'
                    f'<i id="{pfx}-d{k}" class="cs-dim h"></i></div>{code}{ix}'
                    f'<div class="cs-prow" style="height:{len(ptrs) * 1.25:.2f}em">{pr}</div></div>')
    allbox = f'<i id="{pfx}-all" class="cs-all h" style="height:{round(size * 1.5) + 16}px"></i>'
    return f'<div class="cs-arr" id="{pfx}" dir="ltr" style="font-size:{size}px">{"".join(cols)}{allbox}</div>'


def cset(pfx, k, a, b):
    return [("hide", f"{pfx}-v{k}-{a}"), ("show", f"{pfx}-v{k}-{b}")]


def mv(pfx, p, a, b):
    out = [] if a is None else [("hide", f"{pfx}-{p}{a}")]
    return out + ([] if b is None else [("show", f"{pfx}-{p}{b}")])


def counters(pfx, labels, values, size=40, hidden=False, sub=None, width=None):
    w = width or round(size * 1.9)
    cols = []
    for k, (lab, vs) in enumerate(zip(labels, values)):
        vs = vs if isinstance(vs, list) else [vs]
        lay = "".join(f'<b id="{pfx}-k{k}-{j}" class="cs-lay{" h" if j else ""}">{esc(str(x))}</b>'
                      for j, x in enumerate(vs))
        s = f'<span id="{pfx}-s{k}" class="cs-ix">{sub[k]}</span>' if sub else ""
        cols.append(f'<div class="cs-ccol" id="{pfx}-b{k}" style="width:{w}px">'
                    f'<span class="cs-lab">{lab}</span>'
                    f'<div class="cs-cnt" style="height:{round(size * 1.6)}px"><i id="{pfx}-h{k}" class="cs-hi h"></i>{lay}</div>{s}</div>')
    cls = "cs-cnts h" if hidden else "cs-cnts"
    return f'<div class="{cls}" id="{pfx}" dir="ltr" style="font-size:{size}px">{"".join(cols)}</div>'


def kset(pfx, k, a, b):
    return [("hide", f"{pfx}-k{k}-{a}"), ("show", f"{pfx}-k{k}-{b}")]


def row(*parts, gap=40, id_=None, hidden=False):
    i = f' id="{id_}"' if id_ else ""
    return f'<div class="cs-row{_h(hidden)}"{i} style="gap:{gap}px">{"".join(parts)}</div>'
