"""Fastest exact shortest-path solver for 64-Maze Blitz (make.fun).

Reads one batch of mazes from /input/<id>.in (or $MAKEFUN_INPUT_DIR),
writes one answer line per maze to /output/<id>.out. Stdlib only.

Algorithm: bidirectional BFS where each grid is one Python bigint bitmask
(one bit per cell, the newline after each row is the wall bit that stops
rows wrapping). A whole BFS level is four shifts and masks in C, always
expanding the smaller frontier; the first level whose new cells touch the
other side's visited set gives the exact distance from the two levels.
Corridor mazes (tiny frontier, thousands of levels) are handed to a
cell-by-cell bidirectional BFS instead, which is faster there.
"""

import os
import sys

# '#' and '\n' -> '0' (wall), every other grid byte -> '1' (open)
TAB = bytes(48 if i in (35, 10) else 49 for i in range(256))
WALL = 35  # ord('#')


def _cell_solve(raw, r, c):
    """Bidirectional BFS cell by cell; one signed distance list
    (positive = from S, negative = from E, magnitude = steps + 1)."""
    w = c + 2
    g = b'#' * w + b'#' + b'##'.join(raw.split(b'\n')) + b'#' + b'#' * w
    s = g.find(b'S')
    e = g.find(b'E')
    d = [0] * ((r + 2) * w)
    d[s] = 1
    d[e] = -1
    fs = [s]
    fe = [e]
    ls = 0
    le = 0
    while fs and fe:
        if len(fs) <= len(fe):
            lvl = ls
            ls += 1
            nlvl = lvl + 2
            nxt = []
            ap = nxt.append
            for u in fs:
                v = u - 1
                o = d[v]
                if o < 0:
                    return lvl - o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
                v = u + 1
                o = d[v]
                if o < 0:
                    return lvl - o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
                v = u - w
                o = d[v]
                if o < 0:
                    return lvl - o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
                v = u + w
                o = d[v]
                if o < 0:
                    return lvl - o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
            fs = nxt
        else:
            lvl = le
            le += 1
            nlvl = -lvl - 2
            nxt = []
            ap = nxt.append
            for u in fe:
                v = u - 1
                o = d[v]
                if o > 0:
                    return lvl + o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
                v = u + 1
                o = d[v]
                if o > 0:
                    return lvl + o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
                v = u - w
                o = d[v]
                if o > 0:
                    return lvl + o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
                v = u + w
                o = d[v]
                if o > 0:
                    return lvl + o
                if not o and g[v] != WALL:
                    d[v] = nlvl
                    ap(v)
            fe = nxt
    return -1


def _solve(data):
    nl = data.find(b'\n')
    t = int(data[:nl])
    pos = nl + 1
    out = []
    ap = out.append
    for _ in range(t):
        nl = data.find(b'\n', pos)
        hdr = data[pos:nl].split()
        r = int(hdr[0])
        c = int(hdr[1])
        start = nl + 1
        raw = data[start:start + r * (c + 1) - 1]
        pos = start + r * (c + 1)
        w = c + 1
        bits = raw.translate(TAB)
        open_mask = int(bits, 2)
        n = len(bits)
        fs = 1 << (n - 1 - raw.find(b'S'))
        fe = 1 << (n - 1 - raw.find(b'E'))
        vs = fs
        ve = fe
        avail_s = open_mask ^ fs
        avail_e = open_mask ^ fe
        cs = 1
        ce = 1
        seen = 2
        ds = 0
        de = 0
        ans = -1
        while fs and fe:
            if ds + de and (ds + de) % 64 == 0 and cs + ce <= 6:
                # Corridor maze: thousands of tiny levels ahead, the
                # cell solver wins. Restart there if most cells remain.
                if open_mask.bit_count() - seen > 400 * (cs + ce):
                    ans = _cell_solve(raw, r, c)
                    break
            if cs <= ce:
                fs = ((fs << 1) | (fs >> 1) | (fs << w) | (fs >> w)) & avail_s
                avail_s ^= fs
                ds += 1
                vs |= fs
                cs = fs.bit_count()
                seen += cs
                if fs & ve:
                    ans = ds + de
                    break
            else:
                fe = ((fe << 1) | (fe >> 1) | (fe << w) | (fe >> w)) & avail_e
                avail_e ^= fe
                de += 1
                ve |= fe
                ce = fe.bit_count()
                seen += ce
                if fe & vs:
                    ans = ds + de
                    break
        ap(str(ans))
    return out


def main():
    argv = sys.argv
    if len(argv) > 2:
        in_path = argv[1]
        out_path = argv[2]
    else:
        idir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
        odir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
        name = os.listdir(idir)[0]
        in_path = idir + '/' + name
        out_path = odir + '/' + name.rsplit('.', 1)[0] + '.out'
    data = open(in_path, 'rb').read()
    out = _solve(data)
    open(out_path, 'wb').write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
