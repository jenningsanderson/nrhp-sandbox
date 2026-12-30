#!/usr/bin/env python3
"""MANUAL bespoke: The New Brunswick House (00001514), 325 East Front, Anaconda, 1884.
Read nomination Section 7 + Photos PDF pp.1,3,5 viewed (captions pp.2,4,6:
p.1 north+west elevations looking SE, p.3 south+east looking NW, p.5 brick
laundry house 323 E. Front - separate building, NOT modeled), cache-first.
Evidence: two-story wood-frame multiple dwelling / boardinghouse, late
Greek Revival, flat roof, weatherboard siding, stone foundation,
rectangular plan, asymmetrical fenestration, flat parapet wall with wide
band of trim lines roof, cornerboards, interior brick chimney pierces
flat roof. North facade: two 4/4 double-hung upper and lower, main
entrance east end lower. East elevation: three 4/4 upper, two 4/4 + door
with awning transom lower. South: two-story frame flat-roofed addition
c.1910, clapboard + modern materials, sheet-metal south wall, two-panel
doors main + second story reached by wood-frame stairs. West elevation:
six boarded double-hung openings upper, two lower, three entrances with
original wood doors. Photos confirm long N-S block, white weatherboard,
parapet trim band, external stair at south end (p.3), boarded/open mix.
Footprint: 19.1 x 6.9 m rectangle rotated ~14 deg, long axis N-S -
consistent with north short facade (door + 2 windows) and long east/west
elevations. Main block north ~11.5 m, c.1910 south addition ~7.5 m,
both inside footprint. Height: Overture height missing; manifest
area-default total 6.6 m kept as parapet top (2 stories + parapet).
Local: s = along long axis south->north, t = east; transform to plan
x=east, y=north about footprint centroid. glTF [x,h,-y].
No generic generator, no photo textures.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'f6415dd6-1f89-416c-9edb-29fc7194a144','version':1,
  'outline':[[-112.948267,46.1305099],[-112.9483282,46.1303427],[-112.9482416,46.1303275],[-112.9481804,46.1304947],[-112.948267,46.1305099]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture, P
from manual_common import Builder, footprint

ROOT = _REPO
REF, GERS = "00001514", "f6415dd6-1f89-416c-9edb-29fc7194a144"
PARAPET = 6.6
# long-axis unit (south->north) and east unit, from footprint edges
ES = (0.246, 0.969); ET = (0.969, -0.246)
def T(s, t):
    return [s * ES[0] + t * ET[0], s * ES[1] + t * ET[1]]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def box_walls(s0, s1, t0, t1, h0, h1, mat="wall"):
        ref = T((s0 + s1) / 2, (t0 + t1) / 2)
        for a, b in [(T(s0, t0), T(s0, t1)), (T(s0, t1), T(s1, t1)),
                     (T(s1, t1), T(s1, t0)), (T(s1, t0), T(s0, t0))]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref

    def parapet_block(s0, s1, t0, t1, top, ref):
        # flat roof slab below parapet + wide trim band + parapet cap
        corners = [T(s0 + 0.15, t0 + 0.15), T(s0 + 0.15, t1 - 0.15),
                   T(s1 - 0.15, t1 - 0.15), T(s1 - 0.15, t0 + 0.15)]
        g.quad("roof", P(corners[0], top - 0.38), P(corners[1], top - 0.38),
               P(corners[2], top - 0.38), P(corners[3], top - 0.38),
               u=4, v=6, normal=[0, 1, 0])
        for a, b in [(T(s0, t0), T(s0, t1)), (T(s0, t1), T(s1, t1)),
                     (T(s1, t1), T(s1, t0)), (T(s1, t0), T(s0, t0))]:
            B.strip(a, b, top - 0.72, top - 0.18, "trim", 0.14, ref)  # wide trim band
            B.strip(a, b, top - 0.18, top, "wall", 0.09, ref)         # parapet wall
            B.strip(a, b, top - 0.04, top, "trim", 0.17, ref)         # cap

    # --- main block (north) + c.1910 south addition, stone foundation
    box_walls(-9.55, 9.55, -3.46, 3.46, 0, 0.5, "roof")         # stone foundation
    refM = box_walls(-2.0, 9.55, -3.46, 3.46, 0.5, PARAPET - 0.72)
    parapet_block(-2.0, 9.55, -3.46, 3.46, PARAPET, refM)
    refA = box_walls(-9.55, -2.0, -3.3, 3.3, 0.5, PARAPET - 0.85)
    parapet_block(-9.55, -2.0, -3.3, 3.3, PARAPET - 0.13, refA)
    # cornerboards at main-block corners
    for a, b in [(T(9.55, -3.46), T(9.55, 3.46)), (T(-2.0, 3.46), T(9.55, 3.46)),
                 (T(9.55, -3.46), T(-2.0, -3.46))]:
        for t in (0.015, 0.985):
            B.rect(a, b, t, 0.26, 0.5, PARAPET - 0.72, "trim", 0.06, refM)
    # interior brick chimney piercing flat roof (photo p.3, near south of main)
    c = T(1.5, 0.4); yaw = math.atan2(-ES[1], ES[0])
    g.box("roof", [c[0], PARAPET + 0.35, -c[1]], [0.65, 1.45, 0.65], yaw=yaw)
    g.box("trim", [c[0], PARAPET + 1.05, -c[1]], [0.8, 0.14, 0.8], yaw=yaw)

    def sash(a, b, t, ref, w=0.9, h0=1.15, h1=2.7, boarded=False):
        if boarded:  # boarded-closed opening: pale panel, dark outline
            B.rect(a, b, t, w + 0.16, h0 - 0.05, h1 + 0.05, "accent", 0.055, ref)
            B.rect(a, b, t, w, h0, h1, "trim", 0.075, ref)
            B.rect(a, b, t, w, (h0 + h1) / 2 - 0.04, (h0 + h1) / 2 + 0.04,
                   "accent", 0.09, ref)
            return
        B.window(a, b, t, w, h0, h1, ref=ref, mullions=1)       # 4/4 lights
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035,
               "trim", 0.09, ref)

    # north facade (short): door east end, two windows upper + lower
    nf = (T(9.55, -3.46), T(9.55, 3.46))
    B.door(nf[0], nf[1], 0.82, w=1.0, h0=0.5, h1=2.65, ref=refM)
    B.steps(nf[0], nf[1], 0.82, w=1.4, top=0.5, nsteps=3, ref=refM)
    for t in (0.22, 0.52):
        sash(nf[0], nf[1], t, refM)
        sash(nf[0], nf[1], t, refM, h0=3.75, h1=5.3)
    # east long elevation, main block: 3 upper, 2 lower + door w/ transom
    ef = (T(-2.0, 3.46), T(9.55, 3.46))
    for t in (0.25, 0.55, 0.85):
        sash(ef[0], ef[1], t, refM, h0=3.75, h1=5.3)
    for t in (0.3, 0.62):
        sash(ef[0], ef[1], t, refM)
    B.door(ef[0], ef[1], 0.88, w=0.95, h0=0.5, h1=2.6, ref=refM, transom_h=0.4)
    # east elevation, south addition: 3 upper, 3 lower (text)
    ea = (T(-9.55, 3.3), T(-2.0, 3.3))
    for t in (0.2, 0.5, 0.8):
        sash(ea[0], ea[1], t, refA, h0=3.65, h1=5.15)
        sash(ea[0], ea[1], t, refA)
    # west long elevation: six boarded upper, two lower, three entrances
    wf = (T(9.55, -3.46), T(-9.55, -3.46))
    for i in range(6):
        sash(wf[0], wf[1], 0.09 + i * 0.164, refM, h0=3.75, h1=5.3,
             boarded=(i % 2 == 0))
    sash(wf[0], wf[1], 0.16, refM)
    sash(wf[0], wf[1], 0.78, refM, boarded=True)
    for t in (0.36, 0.56, 0.92):
        B.door(wf[0], wf[1], t, w=0.95, h0=0.5, h1=2.6, ref=refM)
    # south end of addition: sheet-metal wall, doors both levels, external stair
    sf = (T(-9.55, 3.3), T(-9.55, -3.3))
    B.strip(sf[0], sf[1], 0.5, PARAPET - 0.85, "roof", 0.05, refA)  # sheet metal
    B.door(sf[0], sf[1], 0.3, w=0.95, h0=0.5, h1=2.6, ref=refA)
    B.door(sf[0], sf[1], 0.72, w=0.95, h0=3.35, h1=5.45, ref=refA)  # upper door
    sash(sf[0], sf[1], 0.3, refA, h0=3.65, h1=5.15)
    # wood-frame stair to upper south door: stepped boxes + stringer rail
    for i in range(9):
        t = 1.35 - i * 0.34
        c = T(-9.92, t)
        g.box("trim", [c[0], 0.28 + i * 0.36, -c[1]], [0.72, 0.12, 0.38], yaw=yaw)
    c = T(-10.3, 0.1)
    g.box("trim", [c[0], 2.6, -c[1]], [0.07, 0.07, 3.4], yaw=yaw + 0.72)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "New Brunswick House, The",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.91, 0.89, 0.84, 1],
             "roofColor": [0.38, 0.37, 0.36, 1],
             "accentColor": [0.17, 0.20, 0.23, 1],
             "eaveHeightM": PARAPET - 0.72, "totalHeightM": PARAPET + 1.12,
             "heightNote": "Manual bespoke from S7+Photos pp.1,3 (laundry house p.5 separate, excluded). Long N-S block in 19.1x6.9m footprint: main north + c.1910 south addition, flat parapet 6.6m (manifest area-default, Overture height missing), wide trim band, cornerboards, brick chimney, external south stair. No generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
