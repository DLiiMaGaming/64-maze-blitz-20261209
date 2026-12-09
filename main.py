"""Fastest exact shortest-path solver for 64-Maze Blitz (make.fun).

Reads one batch of mazes from /input/<id>.in, writes one answer line per
maze to /output/<id>.out. Stdlib only, no network.

Algorithm: bidirectional BFS over a flat grid padded with walls, so every
neighbour index is valid without bounds checks. The two frontiers expand
level by level, always the side whose current level is smaller, which keeps
the first meeting point on a shortest path. Two int lists hold the
distances (0 = unvisited, value = steps + 1).
"""

import os
import sys

WALL = 35  # ord('#')


def _expand(front, d_own, d_other, lvl, g, w):
    nxt = []
    ap = nxt.append
    nlvl = lvl + 1
    for u in front:
        v = u - 1
        o = d_other[v]
        if o:
            return None, lvl + o - 1
        if not d_own[v] and g[v] != WALL:
            d_own[v] = nlvl
            ap(v)
        v = u + 1
        o = d_other[v]
        if o:
            return None, lvl + o - 1
        if not d_own[v] and g[v] != WALL:
            d_own[v] = nlvl
            ap(v)
        v = u - w
        o = d_other[v]
        if o:
            return None, lvl + o - 1
        if not d_own[v] and g[v] != WALL:
            d_own[v] = nlvl
            ap(v)
        v = u + w
        o = d_other[v]
        if o:
            return None, lvl + o - 1
        if not d_own[v] and g[v] != WALL:
            d_own[v] = nlvl
            ap(v)
    return nxt, 0


def _solve_maze(rows, r, c):
    w = c + 2
    g = b'#' * w + b'#' + b'##'.join(rows) + b'#' + b'#' * w
    s = g.find(b'S')
    e = g.find(b'E')
    n = (r + 2) * w
    ds = [0] * n
    de = [0] * n
    ds[s] = 1
    de[e] = 1
    fs = [s]
    fe = [e]
    ls = 1
    le = 1
    while fs and fe:
        if ls <= le:
            fs, ans = _expand(fs, ds, de, ls, g, w)
            if ans:
                return ans
            ls += 1
        else:
            fe, ans = _expand(fe, de, ds, le, g, w)
            if ans:
                return ans
            le += 1
    return -1


def main():
    argv = sys.argv
    if len(argv) > 2:
        in_path = argv[1]
        out_path = argv[2]
    else:
        names = os.listdir('/input')
        name = names[0]
        in_path = '/input/' + name
        out_path = '/output/' + name.rsplit('.', 1)[0] + '.out'
    data = open(in_path, 'rb').read()
    lines = data.split(b'\n')
    t = int(lines[0])
    idx = 1
    out = []
    ap = out.append
    for _ in range(t):
        r, c = lines[idx].split()
        r = int(r)
        c = int(c)
        idx += 1
        rows = lines[idx:idx + r]
        idx += r
        ap(str(_solve_maze(rows, r, c)))
    open(out_path, 'wb').write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
