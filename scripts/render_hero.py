#!/usr/bin/env python3
"""Draw assets/requests-{dark,light}[-still].svg: a name made of a load test.

Every dot is one HTTP request from the run that spikeproof.dev shows (scripts/data/run.bin: all start times as 16 bits of
160 s, then all latencies as 16 bits of 12 doublings from 1 ms, then one byte each for the operation). The dots begin as
the name, fall into the chart of the run, and come back. Nothing about the run is typed in except its goal.

Needs fonttools and brotli:  pip install fonttools brotli && python scripts/render_hero.py
"""
import math
import random
import struct
from pathlib import Path

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / 'assets'
W, H = 1200, 470
GOAL = 250                       # ms, the run's own threshold: p(95)<250
LEFT, RIGHT = 14, 1186           # the chart's and the name's edges
TOP, FLOOR = 40, 424             # 2 s and 8 ms
CHUNKS = 36                      # the wave from left to right
THEMES = {
    'dark': dict(ink='#dbe3ee', slow='#ffab4a', soft='#9aa6b6', line='#3a4350'),
    'light': dict(ink='#1f2733', slow='#d95f02', soft='#5b6675', line='#c3cad3'),
}
# Seconds: the name stands, the run plays out, the name returns.
FALL, HOLD_END, STAGGER, MOVE = 1.6, 9.2, 1.5, 1.3
TOTAL = HOLD_END + STAGGER + MOVE + .1


def requests():
    raw = (HERE / 'data/run.bin').read_bytes()
    n = len(raw) // 5
    t = struct.unpack(f'<{n}H', raw[:2 * n])
    ms = struct.unpack(f'<{n}H', raw[2 * n:4 * n])
    return [(a / 65535 * 160, 2 ** (b / 65535 * 12)) for a, b in zip(t, ms)]


def font(wdth, wght):
    f = TTFont(HERE / 'data/archivo.woff2')
    have = {a.axisTag for a in f['fvar'].axes}
    return instantiateVariableFont(f, {k: v for k, v in dict(wdth=wdth, wght=wght).items() if k in have})


def outline(f, text, x, y, size, anchor='start', track=0):
    """Text as one path, so it looks the same on every computer and loads nothing."""
    glyphs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
    k = size / f['head'].unitsPerEm
    names = [cmap[ord(c)] for c in text]
    width = sum(hmtx[g][0] * k + track for g in names) - track
    x -= {'start': 0, 'middle': width / 2, 'end': width}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
    for g in names:
        glyphs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += hmtx[g][0] * k + track
    return pen.getCommands()


def polygons(f, text, box):
    """The letters' outlines as polygons, stretched to fill the box exactly."""
    glyphs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
    out, x = [], 0
    for c in text:
        pen = DecomposingRecordingPen(glyphs)
        glyphs[cmap[ord(c)]].draw(pen)
        cur = []
        for op, a in pen.value:
            if op == 'moveTo':
                cur = [a[0]]
            elif op == 'lineTo':
                cur.append(a[0])
            elif op == 'qCurveTo':
                p0, pts = cur[-1], list(a)
                for i, c1 in enumerate(pts[:-1]):
                    end = pts[-1] if i == len(pts) - 2 else ((c1[0] + pts[i + 1][0]) / 2, (c1[1] + pts[i + 1][1]) / 2)
                    for s in range(1, 9):
                        u = s / 8
                        cur.append(tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * q + u * u * r for p, q, r in zip(p0, c1, end)))
                    p0 = end
            elif op == 'curveTo':
                p0, (c1, c2, end) = cur[-1], a
                for s in range(1, 13):
                    u = s / 12
                    cur.append(tuple((1 - u) ** 3 * p + 3 * u * (1 - u) ** 2 * q + 3 * u * u * (1 - u) * r + u ** 3 * z for p, q, r, z in zip(p0, c1, c2, end)))
            elif op in ('closePath', 'endPath') and cur:
                out.append([(px + x, py) for px, py in cur])
        x += hmtx[cmap[ord(c)]][0] - 14
    xs = [p[0] for poly in out for p in poly]
    ys = [p[1] for poly in out for p in poly]
    x0, y0, x1, y1 = box
    fx = lambda v: x0 + (v - min(xs)) / (max(xs) - min(xs)) * (x1 - x0)
    fy = lambda v: y1 - (v - min(ys)) / (max(ys) - min(ys)) * (y1 - y0)
    return [[(fx(a), fy(b)) for a, b in poly] for poly in out]


def fill(polys, step, box):
    """Grid points inside the letters (nonzero winding), column by column."""
    x0, y0, x1, y1 = box
    pts, x = [], x0 + step / 2
    while x < x1:
        hits = []
        for poly in polys:
            for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
                if (ax <= x) != (bx <= x):
                    hits.append((ay + (x - ax) / (bx - ax) * (by - ay), 1 if bx > ax else -1))
        hits.sort()
        wind, spans = 0, []
        for y, d in hits:
            if wind == 0:
                start = y
            wind += d
            if wind == 0:
                spans.append((start, y))
        y = y0 + step / 2
        while y < y1:
            if any(a <= y <= b for a, b in spans):
                pts.append((x, y))
            y += step
        x += step
    return pts


def name_points(n):
    f = font(118, 860)
    boxes = [('HUNTER', (LEFT, 34, RIGHT, 222)), ('MACIAS', (LEFT, 246, RIGHT, 436))]
    shapes = [(polygons(f, t, b), b) for t, b in boxes]
    lo, hi = 2.0, 6.0
    for _ in range(40):          # the widest grid that still has a place for every request
        mid = (lo + hi) / 2
        if sum(len(fill(p, mid, b)) for p, b in shapes) >= n:
            lo = mid
        else:
            hi = mid
    pts = [p for polys, b in shapes for p in fill(polys, lo, b)]
    random.Random(7).shuffle(pts)
    return pts[:n], lo


def main():
    reqs = sorted(requests())
    n = len(reqs)
    last = max(t for t, _ in reqs)
    px = lambda t: LEFT + t / last * (RIGHT - LEFT)
    py = lambda ms: FLOOR - math.log(ms / 8) / math.log(2000 / 8) * (FLOOR - TOP)
    pts, step = name_points(n)
    pts.sort()

    # A request keeps its place in time: early ones make the left of the name, late ones the right. In each narrow strip
    # the slowest request takes the highest dot, as it does on the chart.
    pairs, size = [], 110
    for i in range(0, n, size):
        a = sorted(reqs[i:i + size], key=lambda r: -r[1])
        b = sorted(pts[i:i + size], key=lambda p: p[1])
        pairs += [(r, p) for r, p in zip(a, b)]
    slow = [r for r in reqs if r[1] > GOAL]
    print(f'{n} requests, {len(slow)} over {GOAL} ms ({len(slow) / n:.1%}), from {min(slow)[0]:.0f} s to {max(slow)[0]:.0f} s; grid {step:.2f}')

    dot = step * 0.74
    q = 2                        # coordinates are whole numbers of half a pixel
    def path(points):
        out, cx, cy = [], 0, 0
        w = round(dot * q)
        for x, y in points:
            X, Y = round((x - dot / 2) * q), round(y * q)
            out.append(f'm{X - cx} {Y - cy}h{w}'.replace(' -', '-'))
            cx, cy = X + w, Y
        return 'M0 0' + ''.join(out)

    groups = {}
    for r, p in pairs:
        c = min(CHUNKS - 1, int(r[0] / last * CHUNKS))
        groups.setdefault((r[1] > GOAL, c), []).append((r, p))

    label, strong = font(100, 520), font(112, 720)
    k = lambda s: f'{s / TOTAL:.4f}'.rstrip('0')
    ease = 'calcMode="spline" keySplines="0 0 1 1;.6 0 .2 1;0 0 1 1;.6 0 .2 1;0 0 1 1"'
    for theme, c in THEMES.items():
        for still in (False, True):
            dots = {False: [], True: []}
            for (hot, i), items in sorted(groups.items()):
                items.sort(key=lambda it: (it[1][0], it[1][1]))
                a = path([p for _, p in items])
                if still:
                    dots[hot].append(f'<path d="{a}"/>')
                    continue
                b = path([(px(r[0]), py(r[1])) for r, _ in items])
                d = i / CHUNKS * STAGGER
                times = ';'.join(['0', k(FALL + d), k(FALL + d + MOVE), k(HOLD_END + d), k(HOLD_END + d + MOVE), '1'])
                dots[hot].append(f'<path d="{a}"><animate attributeName="d" dur="{TOTAL}s" {ease} keyTimes="{times}" values="{a};{a};{b};{b};{a};{a}"/></path>')
            body = ''.join(f'<g transform="scale(.5)" fill="none" stroke="{c["slow" if hot else "ink"]}" stroke-width="{dot * q:.1f}">{"".join(dots[hot])}</g>' for hot in (False, True))
            chart = ''
            if not still:
                rays = ''.join(f'M{px(t):.1f} {py(ms):.0f}V{py(34):.0f}' for t, ms in slow)
                ticks = ''.join(outline(label, f'{s // 60}:{s % 60:02d}', px(s), 458, 19, 'middle') for s in (30, 60, 90, 120, 150))
                show = lambda begin, end: f'<animate attributeName="opacity" dur="{TOTAL}s" keyTimes="0;{k(begin)};{k(begin + .6)};{k(end)};{k(end + .4)};1" values="0;0;1;1;0;0"/>'
                gy = py(GOAL)
                chart = (
                    f'<defs><linearGradient id="r" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{TOP}" y2="{py(34):.0f}"><stop stop-color="{c["slow"]}" stop-opacity=".5"/><stop offset="1" stop-color="{c["slow"]}" stop-opacity="0"/></linearGradient></defs>'
                    f'<g opacity="0">{show(3.2, 9.1)}<path d="M{LEFT} {gy:.1f}H{RIGHT}" stroke="{c["soft"]}" stroke-width="1.5" stroke-dasharray="3 7"/>'
                    f'<path fill="{c["soft"]}" d="{outline(label, "Goal: 250 ms", RIGHT, gy - 12, 19, "end")}{ticks}"/></g>'
                    f'<g opacity="0">{show(4.0, 9.1)}<path fill="{c["ink"]}" d="{outline(strong, "The run passed.", LEFT, 84, 35)}"/></g>'
                    f'<g opacity="0">{show(5.4, 9.1)}<path d="{rays}" stroke="url(#r)" stroke-width="1.6"/><path fill="{c["slow"]}" d="{outline(strong, "Thirty seconds didn’t.", px(97) + 22, 84, 35)}"/></g>'
                )
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d"><title id="t">Hunter Macias</title>'
                   f'<desc id="d">The name Hunter Macias, drawn with {n:,} dots. Each is one request of a real load test, and the {len(slow)} that took longer than {GOAL} ms are orange.</desc>{chart}{body}</svg>')
            (ASSETS / f'requests-{theme}{"-still" if still else ""}.svg').write_text(svg)


if __name__ == '__main__':
    main()
