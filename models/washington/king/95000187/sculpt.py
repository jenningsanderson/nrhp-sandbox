#!/usr/bin/env python3
"""Sorenson House (95000187), Bothell — individual manual sculpt.
Evidence read/seen: S7: Craftsman single dwelling concrete foundation asphalt shingle brick; Photo p1 eave brackets detail. Footprint Chateau apartments wrong, house centred anchor.
Footprint: Overture 2026-12-16.0 GERS 896d867a-f6eb-403e-bbd3-5c1595b0deb8, plan 113.3x54.8 m, fill 0.61, azimuth 48.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.5 m, total 8 m. 1.5 stories eave 4.5 ridge 8.
Gaps: Footprint wrong fit low."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'896d867a-f6eb-403e-bbd3-5c1595b0deb8','version':2,
  'outline':[[-122.2064832,47.7561604],[-122.2065095,47.7561869],[-122.2063794,47.7562478],[-122.206337,47.7562676],[-122.2063766,47.7563368],[-122.2063649,47.7563871],[-122.2063726,47.756399],[-122.206394,47.756405],[-122.2064217,47.7563983],[-122.2064305,47.7563845],[-122.206457,47.7563775],[-122.206464,47.7563894],[-122.2065715,47.7563607],[-122.2065652,47.7563484],[-122.2065914,47.7563424],[-122.2066121,47.7563471],[-122.2066385,47.7563401],[-122.2066493,47.7563225],[-122.2066398,47.7563049],[-122.206589,47.7562904],[-122.2066293,47.7562722],[-122.2066507,47.7562938],[-122.2067121,47.7562661],[-122.2066905,47.7562444],[-122.2067129,47.7562342],[-122.2067606,47.7562823],[-122.2067992,47.7562649],[-122.2068067,47.7562725],[-122.2069165,47.756223],[-122.206907,47.7562134],[-122.206945,47.7561962],[-122.2068989,47.7561497],[-122.2069266,47.7561372],[-122.2069478,47.7561586],[-122.2070092,47.7561309],[-122.2069876,47.7561092],[-122.2070093,47.7560994],[-122.207056,47.7561465],[-122.207094,47.7561294],[-122.207102,47.7561374],[-122.2072125,47.7560875],[-122.2072036,47.7560785],[-122.2072414,47.7560615],[-122.2071946,47.7560143],[-122.2072154,47.756005],[-122.2072236,47.7560132],[-122.2072981,47.7559796],[-122.2072892,47.7559706],[-122.2073153,47.7559591],[-122.2073197,47.7559628],[-122.2073107,47.7559991],[-122.2073271,47.7560165],[-122.207355,47.7560186],[-122.2073777,47.7560087],[-122.2073819,47.755993],[-122.2074045,47.7559826],[-122.2074166,47.755993],[-122.2075136,47.7559485],[-122.2075018,47.755938],[-122.2075251,47.7559279],[-122.2075467,47.7559297],[-122.2075708,47.7559187],[-122.2075749,47.7558997],[-122.20756,47.7558846],[-122.2075056,47.755878],[-122.2075014,47.7558728],[-122.2075456,47.7558525],[-122.20755,47.7558334],[-122.2074794,47.7557653],[-122.2073708,47.7558153],[-122.2073799,47.7558243],[-122.2073431,47.7558412],[-122.2073264,47.7558247],[-122.2072758,47.755848],[-122.2072398,47.7558125],[-122.207278,47.7557936],[-122.2072696,47.7557858],[-122.2073034,47.7557691],[-122.2072853,47.7557525],[-122.2073165,47.7557371],[-122.2073219,47.7557189],[-122.2073032,47.7557017],[-122.2072795,47.7556989],[-122.2073957,47.7556461],[-122.2073538,47.755604],[-122.2072291,47.7556606],[-122.2072239,47.7556554],[-122.2072129,47.7556604],[-122.207177,47.7556244],[-122.2071094,47.7556551],[-122.2071204,47.7556661],[-122.2069945,47.7557233],[-122.2070013,47.75573],[-122.2069825,47.7557386],[-122.2069727,47.7557287],[-122.2062241,47.7560686],[-122.2063688,47.7562135],[-122.2064832,47.7561604]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '95000187', '896d867a-f6eb-403e-bbd3-5c1595b0deb8', 'Sorenson House'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.58, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.5, 8

def build():
    f = Frame(GERS, 48.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.5, 7.5, -5.5, 5.5, 4.5)  # main mass 15.0x11.0 m
    f.gable_roof(-7.5, 7.5, -5.5, 5.5, 4.5, 8, axis="x", over=0.35)
    f.gable_roof(-5, 5, -8.1, -5.5, 3.6, 5, axis="y", over=0.25)  # porch roof
    f.column(-4.7, -7.8, 0, 3.2, r=0.14)  # porch column
    f.column(-1.57, -7.8, 0, 3.2, r=0.14)  # porch column
    f.column(1.57, -7.8, 0, 3.2, r=0.14)  # porch column
    f.column(4.7, -7.8, 0, 3.2, r=0.14)  # porch column
    f.walls_rect(-4.45, -3.05, -4.32, -2.72, 6, h0=4.1)  # dormer
    f.gable_roof(-4.45, -3.05, -4.32, -2.72, 6, 6.8, axis="y", over=0.15)
    f.rect([-4.45, -4.32], [-3.05, -4.32], 0.5, 0.8, 4.6, 5.8)
    f.walls_rect(3.05, 4.45, -4.32, -2.72, 6, h0=4.1)  # dormer
    f.gable_roof(3.05, 4.45, -4.32, -2.72, 6, 6.8, axis="y", over=0.15)
    f.rect([3.05, -4.32], [4.45, -4.32], 0.5, 0.8, 4.6, 5.8)
    f.chimney(4.5, 1.1, 3, 9, w=0.85)
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.1, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.3, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.7, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.9, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.1, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.3, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.5, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.7, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.9, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.12, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.38, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.62, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.88, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.12, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.38, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.62, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.88, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.12, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.38, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.62, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.88, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.12, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.38, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.62, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.88, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.12, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.38, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.62, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.88, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.12, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.38, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.62, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.88, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.door([-7.5, -5.5], [7.5, -5.5], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.5, -5.5], [7.5, -5.5], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.5, 7.5, -5.5, 5.5, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('wood')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1.5 stories eave 4.5 ridge 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint wrong fit low.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
