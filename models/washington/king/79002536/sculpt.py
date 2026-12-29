#!/usr/bin/env python3
"""MANUAL bespoke: Ballard-Howe House (79002536), Seattle 1900-01 Colonial Revival.
S7 read + photos viewed (S front, portico detail). White wood frame, cedar clapboard,
Ionic pilaster corner boards, brick foundation, green composition shingles, truncated
hip roof, dentiled cornice/frieze, gable dormers, central swan-neck pediment dormer
onto upper balcony, grand 2st Ionic entrance portico, 1st semicircular porch w/
balcony above, leaded sidelights/transom, Palladian upper doorway. 1940s E/W wings
compatible. Footprint 315m2 stepped w/ S portico projection; S7 60x55ft main.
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
REF, GERS = "79002536", "78cb0186-bfe8-4d5c-b029-b83368531912"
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
    model = {"slug": GERS, "name": "Ballard-Howe House", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, TOP = 7.3, 9.9
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        wing = min(abs(a[0]), abs(bb[0])) > 7.35
        h = 6.0 if wing else EAVE
        B.wall(a, bb, 0.8, "trim", 0, 0.04)            # brick foundation (dark)
        B.wall(a, bb, h, "wall", 0.8, 0)               # white clapboard
        B.strip(a, bb, h-0.42, h, "trim", 0.13)        # dentiled cornice
    B.hip(-7.9, 7.4, -5.8, 8.3, EAVE, TOP, 3.4, over=0.45)   # truncated hip (flat cap below)
    B.box("roof", -4.2, 3.7, -2.1, 4.6, TOP-0.25, TOP)
    B.hip(7.3, 12.1, -4.4, 5.1, 6.0, 7.6, 2.2, over=0.35)    # E wing (1940s)
    B.hip(-11.7, -7.6, -2.0, 2.7, 6.0, 7.4, 1.8, over=0.35)  # W wing
    B.hip(1.1, 7.5, 5.1, 10.9, EAVE, 9.6, 2.4, over=0.4)     # NE rear mass
    # grand 2-story Ionic portico (S)
    B.box("trim", -4.35, 3.55, -9.15, -5.65, 6.95, 7.75)     # entablature
    B.box("roof", -4.5, 3.7, -9.3, -5.55, 7.75, 7.95)        # portico roof/balcony deck
    for x in (-3.9, -1.55, 0.85, 3.15):
        B.column(x, -8.85, 0.8, 6.95, r=0.21)
    # semicircular 1st porch + balcony
    B.g.cylinder("trim", [-0.4, 3.55, 8.55], 2.35, 0.28, segments=18)
    B.g.cylinder("trim", [-0.4, 0.55, 8.55], 2.5, 0.55, segments=18)
    for x in (-2.2, -0.4, 1.4):
        B.column(x, -8.55- (0.55 if x == -0.4 else 0.0), 0.8, 3.55, r=0.13)
    south = ([-7.9,-5.8],[7.3,-5.9])
    front = ([-4.0,-8.92],[3.2,-8.92])  # JUDGE r1: entry on portico front plane
    B.door(front[0], front[1], 0.5, w=1.5, h0=0.8, h1=3.3, double=True)
    B.arch(front[0], front[1], 0.5, 1.7, 3.95, 6.5)        # Palladian upper doorway
    B.steps(front[0], front[1], 0.5, w=2.6, top=0.8, n=3)
    for t in (0.14, 0.30, 0.70, 0.87):
        B.rect(south[0], south[1], t, 1.25, 1.5, 3.5, mullions=1)
        B.rect(south[0], south[1], t, 1.25, 4.3, 6.5, mullions=1)
    # dormers: central swan-neck (approx pediment) + flanking gable dormers, S slope
    for cx, w, hh in [(-0.4, 3.4, 2.6), (-5.6, 1.7, 1.9), (4.9, 1.7, 1.9)]:
        B.box("wall", cx-w/2, cx+w/2, -6.15, -4.2, EAVE-0.3, EAVE+hh-0.7)
        B.gable(cx-w/2, cx+w/2, -6.15, -4.2, EAVE+hh-0.7, EAVE+hh+0.35, axis="y", over=0.18, gable_mat="trim")
        seg = ([cx-w/2,-6.15],[cx+w/2,-6.15])
        B.rect(seg[0], seg[1], 0.5, w*0.62, EAVE+0.15, EAVE+hh-0.85, mullions=2)
    B.disc([-2.1,-6.2],[1.3,-6.2], 0.5, 0.65, EAVE+2.35, "accent", 0.09, ring=True)
    # wings + sides + north windows
    for seg, ts in [(([7.3,-4.4],[12.0,-4.4]),(0.3,0.72)), (([-11.7,-2.0],[-7.8,-2.0]),(0.35,0.75)),
                    (([12.0,-4.4],[12.1,5.1]),(0.3,0.7)), (([-11.7,2.7],[-11.7,-2.0]),(0.5,)),
                    (([7.5,10.9],[1.1,10.9]),(0.3,0.7)), (([1.1,8.3],[-7.5,8.3]),(0.25,0.55,0.85))]:
        for t in ts:
            B.rect(seg[0], seg[1], t, 1.15, 1.5, 3.4, mullions=1)
            B.rect(seg[0], seg[1], t, 1.15, 4.1, 5.7, mullions=1)
    return B
if __name__ == "__main__":
    finish(build(), [0.92,0.90,0.85,1], [0.30,0.38,0.33,1], [0.24,0.32,0.38,1], EAVE, EAVE+2.95,
           "Manual bespoke S7+photos. White clapboard Colonial Revival, truncated hip green shingles, 2st Ionic portico, semicircular porch/balcony, swan-neck central dormer, E/W wings. Eave 7.3 (Overture h), dormer top 10.25. No generator/textures.",
           tex="clapboard")
