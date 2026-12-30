#!/usr/bin/env python3
"""Kirkland Woman's Club (89002321), Kirkland — individual manual sculpt.
Evidence read/seen: S7: 1-story rectangular wood-frame stucco veneer clubhouse 45x50ft low-pitch gable asphalt shingle; Photo p1 viewed porch entry.
Footprint: Overture 2026-12-16.0 GERS 6c5aea34-dae7-43f7-86b2-19ebbabf1f41, plan 20.5x16.8 m, fill 0.56, azimuth 58.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 3.8 m, total 6 m. 1 story; Overture h5.3 eave 3.8 ridge 6.
Gaps: Unseen elevations inferred."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'6c5aea34-dae7-43f7-86b2-19ebbabf1f41','version':1,
  'outline':[[-122.2085894,47.6782632],[-122.2085899,47.6782809],[-122.2086583,47.6782801],[-122.2086581,47.6782733],[-122.2087841,47.6782717],[-122.208781,47.678159],[-122.2086381,47.6781608],[-122.2086389,47.6781887],[-122.2085534,47.6781898],[-122.2085555,47.6782637],[-122.2085894,47.6782632]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '89002321', '6c5aea34-dae7-43f7-86b2-19ebbabf1f41', "Kirkland Woman's Club"
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 3.8, 6

def build():
    f = Frame(GERS, 58.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.27, 4.73, -6.12, 7.58, 3.8)  # main mass 15.0x13.7 m
    f.gable_roof(-10.27, 4.73, -6.12, 7.58, 3.8, 6, axis="x", over=0.35)
    f.gable_roof(-7.77, 2.23, -8.52, -6.12, 3.4, 4.8, axis="y", over=0.25)  # porch roof
    f.column(-7.47, -8.22, 0, 3, r=0.14)  # porch column
    f.column(-4.34, -8.22, 0, 3, r=0.14)  # porch column
    f.column(-1.2, -8.22, 0, 3, r=0.14)  # porch column
    f.column(1.93, -8.22, 0, 3, r=0.14)  # porch column
    f.chimney(-7.27, 2.1, 2.3, 6.8, w=0.85)
    f.rect([-10.27, -6.12], [4.73, -6.12], 0.1, 1.5, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.27, -6.12], [4.73, -6.12], 0.3, 1.5, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.27, -6.12], [4.73, -6.12], 0.7, 1.5, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([-10.27, -6.12], [4.73, -6.12], 0.9, 1.5, 0.95, 3.25, mullions=1)  # front floor 1
    f.rect([4.73, -6.12], [4.73, 7.58], 0.12, 1.5, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.73, -6.12], [4.73, 7.58], 0.38, 1.5, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.73, -6.12], [4.73, 7.58], 0.62, 1.5, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.73, -6.12], [4.73, 7.58], 0.88, 1.5, 0.95, 3.25, mullions=1)  # side floor 1
    f.rect([4.73, 7.58], [-10.27, 7.58], 0.12, 1.5, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([4.73, 7.58], [-10.27, 7.58], 0.38, 1.5, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([4.73, 7.58], [-10.27, 7.58], 0.62, 1.5, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([4.73, 7.58], [-10.27, 7.58], 0.88, 1.5, 0.95, 3.25, mullions=1)  # back floor 1
    f.rect([-10.27, 7.58], [-10.27, -6.12], 0.12, 1.5, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-10.27, 7.58], [-10.27, -6.12], 0.38, 1.5, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-10.27, 7.58], [-10.27, -6.12], 0.62, 1.5, 0.95, 3.25, mullions=1)  # other floor 1
    f.rect([-10.27, 7.58], [-10.27, -6.12], 0.88, 1.5, 0.95, 3.25, mullions=1)  # other floor 1
    f.door([-10.27, -6.12], [4.73, -6.12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.27, -6.12], [4.73, -6.12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.27, 4.73, -6.12, 7.58, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story; Overture h5.3 eave 3.8 ridge 6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Unseen elevations inferred.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
