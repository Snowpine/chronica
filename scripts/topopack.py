"""Write a TopoJSON topology smaller, without changing a point of it, and read it back.

borders.json holds its topology packed (it is about a quarter smaller to download); index.html unpacks it.
- arcs: each is one flat list x, y, dx, dy, dx, dy ... whose first point is given from the last point of the arc before it;
- a geometry's arcs: each ring is a flat list of runs of neighbouring arcs, start, count, start, count ..., each start
  given from the end of the run before it (the first from 0).
"""


def _rings(arcs, f):
    return f(arcs) if arcs and isinstance(arcs[0], int) else [_rings(a, f) for a in arcs]


def _runs(ring):
    out, end, i = [], 0, 0
    while i < len(ring):
        j = i + 1
        while j < len(ring) and ring[j] == ring[j - 1] + 1:
            j += 1
        out += [ring[i] - end, j - i]
        end, i = ring[j - 1] + 1, j
    return out


def _unruns(runs):
    out, end = [], 0
    for d, n in zip(runs[::2], runs[1::2]):
        out += range(end + d, end + d + n)
        end += d + n
    return out


def _objects(objects, f):
    return {k: {**o, "geometries": [{**g, "arcs": _rings(g["arcs"], f)} if g.get("arcs") else g for g in o["geometries"]]} for k, o in objects.items()}


def pack(topo):
    arcs, ex, ey = [], 0, 0
    for a in topo["arcs"]:
        (x, y), rest = a[0], a[1:]
        arcs.append([x - ex, y - ey] + [v for p in rest for v in p])
        ex, ey = x + sum(p[0] for p in rest), y + sum(p[1] for p in rest)
    return {**topo, "packed": 1, "arcs": arcs, "objects": _objects(topo["objects"], _runs)}


def unpack(topo):
    if not topo.get("packed"):
        return topo
    arcs, ex, ey = [], 0, 0
    for f in topo["arcs"]:
        a = [[f[0] + ex, f[1] + ey]] + [[f[i], f[i + 1]] for i in range(2, len(f), 2)]
        arcs.append(a)
        ex, ey = sum(p[0] for p in a), sum(p[1] for p in a)
    return {**{k: v for k, v in topo.items() if k != "packed"}, "arcs": arcs, "objects": _objects(topo["objects"], _unruns)}
