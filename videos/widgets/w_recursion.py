# -*- coding: utf-8 -*-
"""Recursion-course widgets (R01..R10), CSS w_recursion.css, every class prefixed rc-. Code panels come from w_c.

  stack(pfx, frames)   the call stack as a staircase, one row per call, the first call on top.
                       frames: [(call, step, value)] e.g. ("f(3)", "3*3 + f(2)", "14"); step None = base case row.
                       Ids: {pfx}-f<k> row k (hidden), {pfx}-a<k> highlight of row k (the call running now),
                       {pfx}-v<k> the returned value of row k (hidden: show it on the way back up),
                       {pfx}-b<k> the "בסיס" badge of a base row.
  trace(f, *args)      run a Python mirror of the C function and record its calls: -> (result, [(args, result)] in
                       call order). Use it to build `frames` and to assert the values the video shows.
"""
from w_c import esc, _h


def stack(pfx, frames, size=30, indent=44, hidden=True):
    rows = []
    for k, (call, step, value) in enumerate(frames):
        body = (f'<span class="rc-eq">=</span><span class="rc-step">{esc(step)}</span>' if step is not None
                else f'<span id="{pfx}-b{k}" class="rc-base">בסיס</span>')
        rows.append(f'<div id="{pfx}-f{k}" class="rc-fr{_h(hidden)}" style="margin-left:{k * indent}px">'
                    f'<i id="{pfx}-a{k}" class="rc-act h"></i><span class="rc-call">{esc(call)}</span>{body}'
                    f'<span id="{pfx}-v{k}" class="rc-val h">&#8594; {esc(value)}</span></div>')
    return f'<div class="rc-stack" id="{pfx}" dir="ltr" style="font-size:{size}px">{"".join(rows)}</div>'


def trace(f, *args):
    """f is a Python function that takes (rec, *args) and calls rec(...) for its recursive calls"""
    calls = []

    def rec(*a):
        i = len(calls)
        calls.append([a, None])
        r = f(rec, *a)
        calls[i][1] = r
        return r
    res = rec(*args)
    return res, [tuple(c) for c in calls]
