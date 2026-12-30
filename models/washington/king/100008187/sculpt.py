#!/usr/bin/env python3
"""Chief Sealth International High School (100008187), Seattle — individual manual sculpt.
Evidence read/seen: Nomination Text+Photos PDFs NOT DIGITIZED (1965-byte placeholder). Sculpted from Overture footprint polygon + school identity only; labelled not-digitized, low confidence.
Footprint: Overture 2026-12-16.0 GERS d7ffd4a3-c41f-4f4c-83b4-51cdccef808f, plan 248.3x85.7 m, fill 0.68, azimuth 4.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 9.5 m. Overture h6.3; 2-story school eave 8.5 assumed, flagged.
Gaps: NOT DIGITIZED: no S7/photo evidence; massing is footprint extrusion with generic school fenestration — re-sculpt when digitized."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100008187', 'd7ffd4a3-c41f-4f4c-83b4-51cdccef808f', 'Chief Sealth International High School'
WALL, ROOF, ACCENT = (0.72, 0.55, 0.4, 1), (0.3, 0.28, 0.26, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 8.5, 9.5

def build():
    f = Frame(GERS, 4.6)  # u along principal facade azimuth, v depth
    # main mass: walls on the actual Overture footprint ring (plan metres, vertex-mean origin)
    ring = [[-17.2, -53.24], [-17.24, -63.18], [-19.81, -83.06], [-14.27, -84.96], [-8.58, -86.36], [-9.34, -96.09], [6.35, -96.16], [5.67, -86.39], [10.88, -84.9], [16.47, -82.97], [13.98, -63.38], [14.0, -59.45], [19.88, -59.47], [20.07, -16.57], [26.35, -16.6], [26.49, 16.39], [44.02, 16.32], [44.03, 19.74], [44.36, 96.76], [42.81, 96.77], [27.34, 96.83], [27.56, 147.61], [-0.68, 147.73], [-0.66, 152.33], [-5.54, 152.35], [-5.55, 147.75], [-29.24, 147.85], [-29.87, 2.08], [-43.11, 2.13], [-43.27, -34.65], [-29.51, -34.71], [-29.55, -43.71], [-43.39, -43.65], [-43.43, -53.12]]
    for i in range(len(ring)):
        a, b = ring[i], ring[(i + 1) % len(ring)]
        if abs(b[0]-a[0]) + abs(b[1]-a[1]) > 0.4:
            f.B.wall(a, b, 8.5, "wall", 0.0, 0.0)
    # flat roof cap: constrained triangulation of footprint polygon
    from shapely.geometry import Polygon as _Poly
    from shapely import constrained_delaunay_triangles as _cdt
    _poly = _Poly(ring)
    for _t in _cdt(_poly).geoms:
        _c = list(_t.exterior.coords)[:3]
        if _poly.covers(_t.centroid):
            f.B.g.triangle("roof", ml.P(_c[0], 8.5), ml.P(_c[1], 8.5), ml.P(_c[2], 8.5))
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Overture h6.3; 2-story school eave 8.5 assumed, flagged.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'NOT DIGITIZED: no S7/photo evidence; massing is footprint extrusion with generic school fenestration — re-sculpt when digitized.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
