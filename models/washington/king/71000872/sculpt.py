#!/usr/bin/env python3
"""Building No. 105, Boeing Airplane Company (71000872), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story balloon-frame, gable tarred-felt roof, 60x140ft plan + 40ft 1-story wing, milled siding barn red ("red barn"), bands of 12-light sash; Photos south/east elevations viewed.
Footprint: Overture 2026-12-16.0 GERS 3419ebc8-0048-4181-99f3-b8a4120df29f, plan 269.6x116.3 m, fill 0.39, azimuth 139.9 deg; matched polygon is campus-scale merged; S7-dimension form centred on vertex-mean anchor.
Height: eave 7.6 m, total 11.2 m. 2 stories; dims from S7 60x140ft; Overture h24.4 is campus, rejected.
Gaps: FOOTPRINT MISMATCH MAJOR: matched polygon 269x116m is museum campus, not 18x43m barn; evidence form centred on anchor, footprint fit low/held. Wing removed in relocation, omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '71000872', '3419ebc8-0048-4181-99f3-b8a4120df29f', 'Building No. 105, Boeing Airplane Company'
WALL, ROOF, ACCENT = (0.55, 0.2, 0.16, 1), (0.25, 0.24, 0.23, 1), (0.85, 0.82, 0.75, 1)
EAVE, TOTAL = 7.6, 11.2

def build():
    f = Frame(GERS, 139.9)  # u along principal facade azimuth, v depth
    # main mass: 42.7 x 18.3 m, eave 7.6 m (2 stories)
    f.walls_rect(-21.35, 21.35, -9.15, 9.15, 7.6)
    f.gable_roof(-21.35, 21.35, -9.15, 9.15, 7.6, 11.2, axis="x", over=0.35)
    # openings: front 10 bays, side 3 bays, 2 floors (bay rhythm from evidence/photo)
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.12, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.12, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.204, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.204, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.289, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.289, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.373, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.373, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.458, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.458, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.542, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.542, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.627, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.627, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.711, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.711, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.796, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.796, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.88, 1.8, 0.95, 2.85, mullions=2)  # front
    f.rect([-21.35, -9.15], [21.35, -9.15], 0.88, 1.8, 4.75, 6.65, mullions=2)  # front
    f.rect([21.35, -9.15], [21.35, 9.15], 0.12, 1.8, 0.95, 2.85, mullions=2)  # side
    f.rect([21.35, -9.15], [21.35, 9.15], 0.12, 1.8, 4.75, 6.65, mullions=2)  # side
    f.rect([21.35, -9.15], [21.35, 9.15], 0.5, 1.8, 0.95, 2.85, mullions=2)  # side
    f.rect([21.35, -9.15], [21.35, 9.15], 0.5, 1.8, 4.75, 6.65, mullions=2)  # side
    f.rect([21.35, -9.15], [21.35, 9.15], 0.88, 1.8, 0.95, 2.85, mullions=2)  # side
    f.rect([21.35, -9.15], [21.35, 9.15], 0.88, 1.8, 4.75, 6.65, mullions=2)  # side
    f.rect([21.35, 9.15], [-21.35, 9.15], 0.12, 1.8, 0.95, 2.85, mullions=2)  # back
    f.rect([21.35, 9.15], [-21.35, 9.15], 0.12, 1.8, 4.75, 6.65, mullions=2)  # back
    f.rect([21.35, 9.15], [-21.35, 9.15], 0.5, 1.8, 0.95, 2.85, mullions=2)  # back
    f.rect([21.35, 9.15], [-21.35, 9.15], 0.5, 1.8, 4.75, 6.65, mullions=2)  # back
    f.rect([21.35, 9.15], [-21.35, 9.15], 0.88, 1.8, 0.95, 2.85, mullions=2)  # back
    f.rect([21.35, 9.15], [-21.35, 9.15], 0.88, 1.8, 4.75, 6.65, mullions=2)  # back
    f.rect([-21.35, 9.15], [-21.35, -9.15], 0.12, 1.8, 0.95, 2.85, mullions=2)  # other
    f.rect([-21.35, 9.15], [-21.35, -9.15], 0.12, 1.8, 4.75, 6.65, mullions=2)  # other
    f.rect([-21.35, 9.15], [-21.35, -9.15], 0.5, 1.8, 0.95, 2.85, mullions=2)  # other
    f.rect([-21.35, 9.15], [-21.35, -9.15], 0.5, 1.8, 4.75, 6.65, mullions=2)  # other
    f.rect([-21.35, 9.15], [-21.35, -9.15], 0.88, 1.8, 0.95, 2.85, mullions=2)  # other
    f.rect([-21.35, 9.15], [-21.35, -9.15], 0.88, 1.8, 4.75, 6.65, mullions=2)  # other
    f.door([-21.35, -9.15], [21.35, -9.15], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-21.35, -9.15], [21.35, -9.15], 0.5, w=2.3, top=0.5, n=3)
    # feature: sign_band [6.4] (evidence)
    f.strip([-21.35, -9.15], [21.35, -9.15], 6.4, 7.2, "accent", 0.12)  # sign band (lettering not modelled)
    # feature: chimney [14, 0, 11.6] (evidence)
    f.chimney(14.0, 0.0, 6.6, 11.6, w=0.85)
    f.walls_rect(-21.35, 21.35, -9.15, 9.15, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('clapboard')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories; dims from S7 60x140ft; Overture h24.4 is campus, rejected.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'FOOTPRINT MISMATCH MAJOR: matched polygon 269x116m is museum campus, not 18x43m barn; evidence form centred on anchor, footprint fit low/held. Wing removed in relocation, omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
