#!/usr/bin/env python3
"""MANUAL bespoke: John B. Allen School (11000280), Seattle. S7 read + photos viewed
(Text PDF pp.48-66; Photos PDF not digitized). Two-building complex: matched footprint
0cbcf819 is the 1904 WOOD building (S end, S center projection = entry block); 1918 brick
building is a separate footprint E, not modelled (complex = matched building only).
1904: 3st (brick basement + 2 lap-siding floors, blue body/cream trim/yellow sash/dark
green doors per S7), hip roof, hipped wall dormers E/W over triple 4x11ft classroom
windows flanked by singles, S gabled entry porch w/ square posts, large hip cupola.
Footprint 29.8x26.1m/700m2 vs S7 66x89ft/546m2: ~28% oversize, flagged."""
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
REF, GERS = "11000280", "0cbcf819-05c9-4e41-9906-fe9ae1296f1e"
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
    model = {"slug": GERS, "name": "Allen, John B., School", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, RIDGE = 10.6, 12.6
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    # basement brick (accent-dark overlay via roof mat bands) + blue lap siding above
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, 2.6, "roof", 0, 0.03)          # painted brick basement (dark)
        B.wall(a, bb, EAVE, "wall", 2.6, 0)          # blue lap siding
        B.strip(a, bb, 2.6, 2.85, "trim", 0.08)      # molded water table
        B.strip(a, bb, EAVE-0.55, EAVE, "trim", 0.10)  # wide frieze board
    # hip roof over main rect (S projection roofed separately below)
    B.hip(-14.9, 14.9, -3.0, 19.65, EAVE, RIDGE, 6.5, over=0.55)
    # south center block + gabled entry porch
    B.box("wall", -3.6, 3.7, -6.4, -3.0, 2.6, EAVE)
    B.hip(-3.6, 3.7, -6.4, -2.6, EAVE, EAVE+1.3, 1.8, over=0.4)  # JUDGE r1: center-block cap, was flat blue slab
    B.gable(-4.4, 4.5, -7.6, -3.2, 4.6, 6.2, axis="y", over=0.25, gable_mat="trim")
    for x in (-4.1, -3.4, 3.5, 4.2):
        B.column(x, -7.3, 0.9, 4.6, r=0.16, square=True)
    B.box("trim", -4.4, 4.5, -7.6, -6.2, 0.0, 0.9)  # porch deck/steps mass
    south = ([-3.6, -6.4], [3.7, -6.4])
    B.door(south[0], south[1], 0.38, w=1.3, h0=0.9, h1=3.4, double=True)
    B.door(south[0], south[1], 0.62, w=1.3, h0=0.9, h1=3.4, double=True)
    for t in (0.30, 0.50, 0.70):  # stair windows, spandrel between floors
        B.rect(south[0], south[1], t, 1.0, 5.0, 7.6, mullions=1)
        B.rect(south[0], south[1], t, 1.0, 7.9, 10.2, mullions=1)
    # south flanks: smaller 4:4 windows each floor
    for seg in [([-14.8, -2.9], [-6.8, -2.9]), ([6.6, -2.9], [14.9, -3.0])]:
        for t in (0.25, 0.55, 0.85):
            B.rect(seg[0], seg[1], t, 1.1, 3.4, 6.4, mullions=1)
            B.rect(seg[0], seg[1], t, 1.1, 7.2, 10.0, mullions=1)
            B.rect(seg[0], seg[1], t, 0.9, 0.8, 2.3, mullions=1)  # basement
    # east/west: triple tall windows flanked by singles, both floors + basement
    for seg in [([14.9, -3.0], [14.9, 19.6]), ([-14.9, 19.7], [-14.8, -2.9])]:
        L = 22.6
        for yc in (6.0, 16.0):  # triple centers (plan y, seg param differs by direction)
            for dy in (-1.7, 0, 1.7):
                y = yc + dy
                t = (y + 3.0)/L if seg[0][1] < seg[1][1] else (19.7 - y)/L
                B.rect(seg[0], seg[1], t, 1.15, 3.3, 6.65, mullions=1)
                B.rect(seg[0], seg[1], t, 1.15, 7.1, 10.3, mullions=1)
        for y in (0.5, 11.0, 20.5):
            if y > 19.4: continue
            t = (y + 3.0)/L if seg[0][1] < seg[1][1] else (19.7 - y)/L
            B.rect(seg[0], seg[1], t, 1.0, 3.4, 6.4, mullions=1)
            B.rect(seg[0], seg[1], t, 1.0, 7.2, 10.1, mullions=1)
        for y in (2.0, 6.0, 11.0, 16.0):
            t = (y + 3.0)/L if seg[0][1] < seg[1][1] else (19.7 - y)/L
            B.rect(seg[0], seg[1], t, 1.0, 0.6, 2.3, mullions=1)
    # hipped wall dormers E/W over triples
    for sx in (1, -1):
        for yc in (6.0, 16.0):
            x0, x1 = (13.9, 15.25) if sx > 0 else (-15.25, -13.9)
            B.box("wall", x0, x1, yc-2.9, yc+2.9, EAVE-1.3, EAVE+0.85)  # JUDGE r1: wall dormer breaks eave, was chimney-like
            B.hip(x0, x1, yc-2.9, yc+2.9, EAVE+0.85, EAVE+1.75, 0.7, over=0.22)
            seg = ([15.25, yc-2.9], [15.25, yc+2.9]) if sx > 0 else ([-15.25, yc+2.9], [-15.25, yc-2.9])
            for t in (0.28, 0.5, 0.72):
                B.rect(seg[0], seg[1], t, 0.95, EAVE-1.05, EAVE+0.7, mullions=1)
    # north: paired + singles, fewer windows
    north = ([14.9, 19.6], [-14.9, 19.7])
    for t in (0.18, 0.42, 0.50, 0.74, 0.88):
        B.rect(north[0], north[1], t, 1.05, 3.4, 6.4, mullions=1)
        B.rect(north[0], north[1], t, 1.05, 7.2, 10.1, mullions=1)
    # large hip-roofed cupola (ventilation), center
    B.box("trim", -2.6, 2.6, 5.8, 10.8, RIDGE-0.7, RIDGE+0.9)
    for seg in [([-2.6, 5.8], [2.6, 5.8]), ([2.6, 10.8], [-2.6, 10.8]),
                ([2.6, 5.8], [2.6, 10.8]), ([-2.6, 10.8], [-2.6, 5.8])]:
        for t in (0.3, 0.5, 0.7):
            B.rect(seg[0], seg[1], t, 0.8, RIDGE-0.3, RIDGE+0.7, mullions=0)
    B.hip(-2.6, 2.6, 5.8, 10.8, RIDGE+0.9, RIDGE+3.1, 1.9, over=0.5)
    return B
if __name__ == "__main__":
    finish(build(), [0.42, 0.52, 0.62, 1], [0.30, 0.28, 0.27, 1], [0.20, 0.28, 0.34, 1],
           EAVE, RIDGE+3.1,
           "Manual bespoke S7+photos (Text PDF). 1904 wood building only; 1918 brick separate footprint. Eave 10.6m (brick basement+2x14ft floors), ridge 12.6, cupola 15.2; Overture h11.8/floors3. Footprint 700m2 vs S7 546m2 flagged. No generator/textures.",
           tex="clapboard")
