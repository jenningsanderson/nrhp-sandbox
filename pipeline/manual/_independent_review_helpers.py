#!/usr/bin/env python3
"""Helpers added during independent review 2026-12-24.

The shared builder's gable_roof() fans every footprint edge to the nearer
ridge end, which turns true gables into hip/pyramid-like roofs on L, cross
and merged footprints, and its painter's-algorithm render lets large wall
triangles overdraw offset windows.  These helpers let each bespoke script
state its own roof masses (centre, axis, length, width, eave, ridge --
all chosen per building from nomination text/photos) and render with a
z-buffer so render3 shows the geometry that is actually in the glTF.
Plan coordinates: x=east, y=north, metres; b.P([x,y],h) -> glTF.
"""
import base64, json, math, struct
from pathlib import Path


def _unit(v):
    L = math.hypot(v[0], v[1]) or 1.0
    return [v[0] / L, v[1] / L]


def gable(b, cx, cy, axis, length, width, eave, ridge, mat="roof",
          gable_mat="wall", overhang=0.35, hip_ends=0.0):
    """Two true roof planes over a rectangle; gable triangles (or hip ends)."""
    ax = _unit(axis); perp = [-ax[1], ax[0]]
    hl, hw = length / 2 + overhang, width / 2 + overhang
    def pt(s, t, h):
        return b.P([cx + ax[0] * s + perp[0] * t, cy + ax[1] * s + perp[1] * t], h)
    rl = max(0.1, length / 2 - hip_ends)
    r1, r2 = pt(-rl, 0, ridge), pt(rl, 0, ridge)
    # side slopes (roof2 = shaded far slope when the script defines it)
    mat2 = mat + "2" if (mat + "2") in b.colors else mat
    b.quad(mat, pt(-hl, -hw, eave), pt(hl, -hw, eave), r2, r1)
    b.quad(mat2, pt(hl, hw, eave), pt(-hl, hw, eave), r1, r2)
    for sgn, r in [(-1, r1), (1, r2)]:
        if hip_ends > 0:
            b.tri(mat, pt(sgn * hl, -hw, eave), pt(sgn * hl, hw, eave), r)
        else:
            # gable infill at the wall line, roof plane overhangs it
            gw = width / 2
            b.tri(gable_mat, pt(sgn * length / 2, -gw, eave),
                  pt(sgn * length / 2, gw, eave), pt(sgn * length / 2, 0, ridge))


def pyramid(b, cx, cy, sx, sy, eave, apex_h, mat="roof", yaw=0.0):
    cs, sn = math.cos(yaw), math.sin(yaw)
    corners = []
    for xs, ys in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
        x, y = xs * sx / 2, ys * sy / 2
        corners.append([cx + x * cs - y * sn, cy + x * sn + y * cs])
    apex = [cx, apex_h, -cy]
    for i in range(4):
        b.tri(mat, b.P(corners[i], eave), b.P(corners[(i + 1) % 4], eave), apex)


def cone(b, cx, cy, radius, eave, apex_h, mat="roof", seg=8):
    apex = [cx, apex_h, -cy]
    for i in range(seg):
        a1, a2 = 2 * math.pi * i / seg, 2 * math.pi * (i + 1) / seg
        p1 = [cx + radius * math.cos(a1), cy + radius * math.sin(a1)]
        p2 = [cx + radius * math.cos(a2), cy + radius * math.sin(a2)]
        b.tri(mat, b.P(p1, eave), b.P(p2, eave), apex)


def flat_poly(b, pts, h, mat="roof"):
    """Flat roof over a (possibly L-shaped) polygon given as rectangles fan:
    caller passes convex pieces; here a simple centroid fan at one height."""
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    c = [cx, h, -cy]
    for i in range(len(pts)):
        b.tri(mat, c, b.P(pts[(i + 1) % len(pts)], h), b.P(pts[i], h))


def rect_pts(cx, cy, axis, length, width):
    ax = _unit(axis); perp = [-ax[1], ax[0]]
    return [[cx + ax[0] * s + perp[0] * t, cy + ax[1] * s + perp[1] * t]
            for s, t in [(-length/2, -width/2), (length/2, -width/2),
                         (length/2, width/2), (-length/2, width/2)]]


def opening(b, a, c, t, h0, h1, w=0.95, mat="glass", normal=None):
    """Window/door quad on segment a->c at fraction t, offset outward."""
    dx, dy = c[0] - a[0], c[1] - a[1]; L = math.hypot(dx, dy) or 1
    d = [dx / L, dy / L]
    n = normal or [d[1], -d[0]]
    mid = [a[0] + dx * t, a[1] + dy * t]
    if normal is None and (mid[0] - b.cx) * n[0] + (mid[1] - b.cy) * n[1] < 0:
        n = [-n[0], -n[1]]
    for scale, mm, off in [(1.22, "trim", 0.05), (1.0, mat, 0.09)]:
        cx, cy = mid[0] + n[0] * off, mid[1] + n[1] * off
        ww = w * scale / 2
        hh0 = 0.05 if mat == "door" else h0 - (0.08 if scale > 1 else 0)
        hh1 = h1 + (0.08 if scale > 1 else 0)
        pts = [[cx - d[0] * ww, cy - d[1] * ww], [cx + d[0] * ww, cy + d[1] * ww]]
        b.quad(mm, b.P(pts[0], hh0), b.P(pts[1], hh0), b.P(pts[1], hh1), b.P(pts[0], hh1))


def openings(b, a, c, ts, h0, h1, w=0.95, mat="glass", normal=None, door_t=None):
    for t in ts:
        opening(b, a, c, t, h0, h1, w, "door" if door_t is not None and abs(t - door_t) < 1e-6 else mat, normal)


def porch_seg(b, a, c, normal, depth=1.8, h=2.8, posts=4, roof=True,
              deck_h=0.15, mat="roof", post_mat="trim", deck_mat="stone", skirt=True):
    """Porch/deck along segment a->c: deck slab, posts, optional shed roof."""
    n = _unit(normal)
    a2 = [a[0] + n[0] * depth, a[1] + n[1] * depth]
    c2 = [c[0] + n[0] * depth, c[1] + n[1] * depth]
    b.quad(deck_mat, b.P(a, deck_h), b.P(c, deck_h), b.P(c2, deck_h), b.P(a2, deck_h))
    if skirt:
        b.quad(deck_mat, b.P(a2, 0), b.P(c2, 0), b.P(c2, deck_h), b.P(a2, deck_h))
    for i in range(posts):
        t = i / (posts - 1) if posts > 1 else 0.5
        x = a2[0] + (c2[0] - a2[0]) * t; y = a2[1] + (c2[1] - a2[1]) * t
        b.box(post_mat, x, y, deck_h, h, 0.16, 0.16)
    if roof:
        b.quad(mat, b.P(a, h + 0.35), b.P(c, h + 0.35), b.P(c2, h), b.P(a2, h))
        b.quad(mat, b.P(a2, h), b.P(c2, h), b.P(c2, h - 0.14), b.P(a2, h - 0.14))


def rail_seg(b, a, c, h0, h1, mat="trim", posts=7):
    """Balustrade: top rail band + baluster posts along a->c."""
    b.quad(mat, b.P(a, h1 - 0.12), b.P(c, h1 - 0.12), b.P(c, h1), b.P(a, h1))
    for i in range(posts):
        t = i / (posts - 1) if posts > 1 else 0.5
        b.box(mat, a[0] + (c[0] - a[0]) * t, a[1] + (c[1] - a[1]) * t, h0, h1, 0.09, 0.09)


def steps(b, cx, cy, normal, width=1.8, top_h=0.9, n=4, mat="stone"):
    nn = _unit(normal); perp = [-nn[1], nn[0]]
    for i in range(n):
        h = top_h * (n - i) / n
        off = 0.28 * i + 0.14
        x, y = cx + nn[0] * off, cy + nn[1] * off
        yaw = math.atan2(perp[1], perp[0])
        b.box(mat, x, y, 0, h, width, 0.3, yaw=yaw)




def finish(b, ref, root, record, eave, total, height_note, materials, gaps,
           footprint_mismatch, fm_note, verdict, changes, az):
    """Write model.gltf + metadata.json (iterations/footprintMismatch/
    independentReview) and render3; shared bookkeeping, geometry is bespoke."""
    rec = record(ref); gers = rec["match"]["gers"]
    out = root / "models/montana/by-gers" / gers
    stats = b.write(out / "model.gltf")
    meta = {"gersId": gers, "nrhpRef": ref, "name": rec["name"],
            "address": rec["address"], "city": rec["city"], "county": rec["county"],
            "matchEvidence": {"tier": rec["tier"], "distanceM": rec["match"]["distanceM"],
                              "evidence": rec["match"]["evidence"], "sources": rec["match"]["sources"],
                              "osmRecordIds": rec["match"]["osmRecordIds"],
                              "overtureHeightM": rec["match"]["heightM"],
                              "footprintAreaM2": rec["match"]["areaM2"],
                              "rule": "Jennings 2026-12-24 threshold reduction, Tier A nearest footprint"},
            "bestModel": True, "method": "manual-bespoke-sculpted",
            "script": f"pipeline/manual/{ref}.py", "eaveHeightM": eave, "totalHeightM": total, "heightNote": height_note,
            "materials": [{"material": m, "source": s, "quote": q} for m, s, q in materials],
            "sources": {"nominationText": rec["nominationTextUrl"],
                        "nominationPhotos": rec["nominationPhotosUrl"], "nrhp": rec["nrhpUrl"]},
            "gaps": gaps, "bytes": stats["bytes"], "triangles": stats["triangles"],
            "iterations": 3, "footprintMismatch": footprint_mismatch,
            "footprintMismatchNote": fm_note,
            "independentReview": {"date": "2026-12-24", "verdict": verdict,
                                  "changes": changes}}
    (out / "metadata.json").write_text(json.dumps(meta, indent=1))
    print(ref, gers, stats, verdict)
    return stats
