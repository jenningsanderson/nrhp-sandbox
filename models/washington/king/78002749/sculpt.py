#!/usr/bin/env python3
"""MANUAL bespoke: Arctic Building (78002749), Seattle 1917. S7 read + Photos 1-6 viewed.
8 stories above ground retail, cream terra cotta w/ submarine-blue+orange-brown accents,
walrus heads at 3rd-story piers, ornate top story + terra cotta cornice, Cherry St club
entrance w/ columns, non-original penthouse. Footprint rotated downtown grid, chamfered
S corner, 1347m2; Overture h82.4 implausible for 9 stories, rejected.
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
REF, GERS = "78002749", "bfc0ed92-1b86-4d9a-86c3-4d056af82a04"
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
    model = {"slug": GERS, "name": "Arctic Building", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, TOTAL = 31.4, 34.6
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 4.85, 5.25, "trim", 0.14)      # retail entablature
        B.strip(a, bb, 12.05, 12.45, "trim", 0.12)    # walrus-story band top
        B.strip(a, bb, 27.0, 27.45, "accent", 0.13)   # submarine-blue terra cotta band
        B.strip(a, bb, 30.55, 31.4, "trim", 0.42)     # ornate main cornice
    B.mansard_poly(pts, EAVE, EAVE+0.5, 1.4)          # flat roof cap
    B.g.box("wall", [3.0, 33.0, -7.0], [15.0, 3.2, 10.0], yaw=-0.56)  # penthouse (non-original, S7)
    # facades: SW=Third Ave 7 bays, SE=Cherry St 9 bays (entrance), NE/NW undocumented rhythm
    facades = [(([-21.5,12.5],[-2.2,-18.5]),7,None),
               (([-0.8,-19.0],[28.8,-0.9]),9,0.62),
               (([28.8,-0.9],[8.9,31.2]),7,None),
               (([8.9,31.2],[-20.4,13.2]),9,None)]
    for (a, bb), nb, door_t in facades:
        for k in range(nb):
            t = (k+0.5)/nb
            if door_t is None or abs(t-door_t) > 0.09:
                B.rect(a, bb, t, 2.5, 0.35, 4.55, mullions=2)       # retail storefront
            B.rect(a, bb, t, 1.45, 5.85, 8.25, mullions=1)          # floor 2
            B.rect(a, bb, t, 1.45, 9.35, 11.75, mullions=1)         # floor 3
            B.disc(a, bb, t, 1.15, 12.85, "accent", 0.10, ring=True) # walrus-head medallion (JUDGE r1: enlarged)
            for f in range(5):                                       # floors 4-8 shaft
                h0 = 13.35 + f*2.95
                B.rect(a, bb, t, 1.4, h0, h0+1.95, mullions=1)
            B.rect(a, bb, t, 1.5, 27.85, 30.15, mullions=1)          # ornate top story
            B.disc(a, bb, t, 0.7, 30.35, "accent", 0.10, ring=True)
    # Cherry St Arctic Club entrance: paired columns, steps, transom (photo 3)
    a, bb = [-0.8,-19.0], [28.8,-0.9]
    B.door(a, bb, 0.62, w=2.6, h0=0.55, h1=4.3, double=True)
    B.steps(a, bb, 0.62, w=4.2, top=0.55, n=3)
    n, L = B.outward(a, bb); d = [(bb[0]-a[0])/L, (bb[1]-a[1])/L]
    for s in (-1, 1):
        cx = a[0]+(bb[0]-a[0])*0.62 + d[0]*s*1.9 + n[0]*0.85
        cy = a[1]+(bb[1]-a[1])*0.62 + d[1]*s*1.9 + n[1]*0.85
        B.column(cx, cy, 0.55, 4.85, r=0.30)
    # Third Ave entrance (polar bear above, no longer visible per S7)
    a2, bb2 = [-21.5,12.5], [-2.2,-18.5]
    B.door(a2, bb2, 0.50, w=2.2, h0=0.4, h1=4.2, double=True)
    B.disc(a2, bb2, 0.50, 1.0, 4.55, "accent", 0.12, ring=True)
    return B
if __name__ == "__main__":
    finish(build(), [0.88,0.84,0.74,1], [0.35,0.33,0.30,1], [0.25,0.38,0.48,1], EAVE, TOTAL,
           "Manual bespoke S7+photos. Ground retail+8 stories cream terra cotta, blue/orange accents (blue band modelled), walrus medallions f3, ornate top story+cornice, Cherry entrance columns, penthouse. Eave 31.4m by story count; Overture h82.4 rejected as implausible for 9st. No generator/textures.",
           tex="ashlar")
