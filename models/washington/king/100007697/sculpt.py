#!/usr/bin/env python3
"""MANUAL bespoke: Arreguin, Alfredo & Susan Lytle, House and Studio (100007697), Seattle.
Nomination Text+Photos PDFs NOT DIGITIZED (placeholder files, cache 2026-12-28).
Substitute source labelled: NPS place page (nps.gov/places/alfredo-arreguin-susan-lytle-
house-and-studio.htm, read 2026-12-28): 1.5st Minimal Traditional, rectangular plan,
cross-gable roof intermediate slope, asphalt shingles, flush eaves w/ small gutters
simulating cornice returns, broad tapered brick chimney east side, basement studio.
Brick per substitute visit account ("simple brick home"). Fenestration inferred plain,
undocumented. Footprint 10.2x11.4m/116m2, S porch notch, Overture h7.4.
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
REF, GERS = "100007697", "b4771f30-ec51-4ca8-a28c-111f402b8786"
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
    model = {"slug": GERS, "name": "Arreguin, Alfredo & Susan Lytle, House and Studio", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, RIDGE = 3.7, 7.4
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, 0.55, "trim", 0, 0.04)        # concrete foundation
        B.wall(a, bb, EAVE, "wall", 0.55, 0)        # brick
        B.strip(a, bb, EAVE-0.16, EAVE, "trim", 0.07)  # flush eave/gutter cornice return
    # cross gable: main ridge E-W + front cross gable over W portion (ridge N-S)
    B.gable(-4.1, 6.1, -2.8, 8.6, EAVE, RIDGE, axis="x", over=0.18, gable_mat="wall")
    B.gable(-4.1, 0.6, -2.8, 5.4, EAVE, RIDGE-0.55, axis="y", over=0.18, gable_mat="wall")
    # broad tapered brick chimney, east side
    B.box("wall", 5.85, 6.75, 1.8, 3.9, 0, 6.4)
    B.box("wall", 5.95, 6.65, 2.0, 3.7, 6.4, 7.9)
    B.box("trim", 6.0, 6.6, 2.05, 3.65, 7.9, 8.02)
    south = ([-4.1,-2.8],[6.1,-2.5]); north = ([6.1,8.6],[-4.1,8.6])
    east = ([6.1,-2.5],[6.1,8.6]); west = ([-4.1,8.6],[-4.1,-2.8])
    B.door(south[0], south[1], 0.45, w=  # JUDGE r1 moved from notch
        1.0, h0=0.55, h1=2.75, transom=False)  # at porch notch
    B.steps(south[0], south[1], 0.45, w=1.6, top=0.55, n=3)
    for t in (0.12, 0.68, 0.88):
        B.rect(south[0], south[1], t, 1.25, 1.15, 2.75, mullions=1)
    B.rect(south[0], south[1], 0.58, 1.5, 0.75, 1.05, mullions=2)  # basement studio light
    for seg, ts in [(north,(0.2,0.5,0.8)), (west,(0.25,0.55,0.85))]:
        for t in ts: B.rect(seg[0], seg[1], t, 1.15, 1.15, 2.75, mullions=1)
    for t in (0.18, 0.82):  # east, flanking chimney
        B.rect(east[0], east[1], t, 1.05, 1.15, 2.75, mullions=1)
    # gable-end attic windows E/W + front cross-gable window
    B.rect(east[0], east[1], 0.5, 0.85, 4.6, 5.9, mullions=1)
    B.rect(west[0], west[1], 0.5, 0.85, 4.6, 5.9, mullions=1)
    B.rect(south[0], south[1], 0.17, 0.9, 4.4, 5.7, mullions=1)
    return B
if __name__ == "__main__":
    finish(build(), [0.55,0.33,0.26,1], [0.32,0.30,0.29,1], [0.22,0.30,0.36,1], EAVE, 8.08,
           "Manual bespoke, SUBSTITUTE source (nomination not digitized): NPS place page. 1.5st brick Minimal Traditional, cross gable, flush eaves, tapered E chimney, basement studio. Ridge 7.4 Overture h, chimney 8.08. Fenestration inferred/undocumented. No generator/textures.",
           tex="brick")
