#!/usr/bin/env python3
"""MANUAL bespoke: Barksdale House (13000995), Seattle 1949-50 + 1955 addition, Lionel
Pries. S7 read + photos viewed in Text PDF (Photos PDF not digitized). 1st + daylight
basement NE, irregular perimeter 60x65ft, NW front entrance at re-entrant angle
between concrete-block walls, NE zig-zag wall to lake views, irregular gabled roofs
differing slopes + flat at entry, dark-brown vertical cedar siding + concrete block,
33 windows mostly fixed vertical glass, living-room floor-to-ceiling E glass,
horizontal kitchen/dining windows, E + N wood decks. Footprint 279m2 vs 201m2 main
floor (decks included), bbox matches S7 dims.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_lib import Builder, plain_texture, P
import build_nrhp_models as bm
ROOT = _REPO
REF, GERS = "13000995", "ceaead75-987f-4164-be4c-5870d7214b25"
def wa_footprint(gers):
    data = json.loads((ROOT/".cache-nrhp-match/wa-2026-12-16.0/overture-washington-buildings.json").read_text())
    b = [x for x in data if x["id"] == gers][0]; raw = bytes.fromhex(b["geometry_wkb_hex"])
    e = "<" if raw[0] == 1 else ">"; assert struct.unpack_from(e+"I", raw, 1)[0] == 3
    off = 5; nr = struct.unpack_from(e+"I", raw, off)[0]; off += 4; rings = []
    for _ in range(nr):
        n = struct.unpack_from(e+"I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from(e+"dd", raw, off+i*16) for i in range(n)]); off += n*16
    ring = rings[0][:-1]
    lon0 = sum(p[0] for p in ring)/len(ring); lat0 = sum(p[1] for p in ring)/len(ring)
    print("ANCHOR", round(lon0, 7), round(lat0, 7))
    return [[(lo-lon0)*111320*math.cos(math.radians(lat0)), (la-lat0)*110540] for lo, la in ring], b
def finish(B, wall, roof, accent, eave, total, note, tex):
    bm.facade_texture = plain_texture(tex); bm.OUT = ROOT/"models/washington/king/models-by-gers"
    bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": GERS, "name": "Barksdale House", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, RIDGE = 3.15, 5.0  # JUDGE r1: lower ridge, smaller overhangs
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        ne = (a[0]+bb[0])/2 > 4 or (a[1]+bb[1])/2 > 5
        B.wall(a, bb, 0.95, "trim", 0, 0.04) if ne else None   # daylight basement concrete NE
        B.wall(a, bb, EAVE, "wall", 0.95 if ne else 0, 0)      # dark cedar
        B.strip(a, bb, EAVE-0.14, EAVE, "roof", 0.16)          # deep eave fascia
    # irregular gabled roofs, differing slopes + flat entry roof
    B.gable(-4.3, 11.2, -8.7, 2.4, EAVE, RIDGE, axis="x", over=0.28, gable_mat="wall")   # living/addition
    B.gable(-10.6, -4.0, -5.2, 9.8, EAVE, 4.85, axis="y", over=0.28, gable_mat="wall")  # bedrooms W
    B.gable(-7.5, 5.1, 2.2, 9.8, EAVE, 4.95, axis="x", over=0.28, gable_mat="wall")     # kitchen N
    B.box("roof", -10.7, -6.9, 0.4, 3.2, 3.3, 3.55)                                    # flat entry canopy
    # concrete-block entry walls (NW re-entrant)
    B.wall([-10.2,1.0],[-7.4,1.0], EAVE, "trim", 0, 0.06)
    B.wall([-7.4,1.0],[-7.5,9.7], EAVE, "trim", 0, 0.0)
    entry = ([-10.2,1.0],[-7.4,1.0])
    B.door(entry[0], entry[1], 0.5, w=1.7, h0=0.25, h1=2.55, double=True)  # dark green double door + transom
    B.steps(entry[0], entry[1], 0.5, w=2.6, top=0.25, n=2)
    def glass(a, bb, t, w, h0, h1):
        B.rect(a, bb, t, w, h0, h1, mat="accent", trim=False, mullions=0)
    east = ([11.2,-8.6],[11.1,-3.5])
    for t in (0.22, 0.52, 0.82): glass(east[0], east[1], t, 1.55, 0.35, 3.0)   # floor-ceiling E glass
    zig = [([11.1,-3.5],[9.7,-3.5]), ([9.7,-3.5],[10.3,1.8]), ([10.3,1.8],[5.1,2.4]), ([5.1,2.4],[5.0,5.0])]
    for a, bb in zig: glass(a, bb, 0.5, 2.6, 0.5, 2.95)                        # NE zig-zag view wall
    north = ([1.0,9.8],[-7.5,9.7])
    for t in (0.22, 0.52, 0.82): glass(north[0], north[1], t, 1.9, 1.55, 2.75) # horizontal kitchen windows
    B.door(north[0], north[1], 0.08, w=0.95, h0=0.3, h1=2.5, transom=False)    # kitchen to N deck
    south = ([-4.2,-8.7],[11.2,-8.6])
    for t in (0.18, 0.42, 0.66, 0.9): glass(south[0], south[1], t, 1.7, 0.9, 2.85)  # addition S shoji windows
    west = ([-10.1,-5.2],[-4.3,-5.1]); west2 = ([-10.6,-2.4],[-10.1,-5.2])
    for t in (0.3, 0.72):
        B.door(west[0], west[1], t, w=0.95, h0=0.25, h1=2.5, transom=False)   # bedroom exterior doors
        glass(west[0], west[1], t+0.14, 1.1, 1.0, 2.8)
    glass(west2[0], west2[1], 0.5, 1.3, 1.0, 2.8)
    # decks E + N
    B.box("roof", 11.15, 13.1, -8.4, -3.2, 0.75, 0.95)
    B.box("roof", -2.5, 4.2, 9.75, 11.6, 0.75, 0.95)
    for x, y in [(12.9,-8.2),(12.9,-3.4),(-2.3,11.4),(4.0,11.4)]:
        B.column(x, y, 0, 0.8, r=0.09, mat="roof", square=True)
    return B
if __name__ == "__main__":
    finish(build(), [0.36,0.24,0.16,1], [0.30,0.27,0.24,1], [0.30,0.45,0.50,1], EAVE, RIDGE,
           "Manual bespoke S7+photos (Text PDF). Dark cedar + concrete-block entry, irregular gables/flat entry, NE zigzag glass, floor-ceiling E glass, decks. Eave 3.15 ridge 5.25; Overture h4.09 low vs gables. No generator/textures.",
           tex="clapboard")
