#!/usr/bin/env python3
"""Lihiwai (Boundary Increase) (87000793), 41C Kepola Pl., Honolulu. Evidence: Nomination text read (Section 7): boundary increase adds east (guest) wing of Lihiwai, 41-C Kepola Pl; double-ell, 10 rooms, 4,200 sq ft under roof, main floor + basement, bluestone/concrete walls 1ft8in, beige cement wash, double-pitched hipped roof (orig. Spanish tile, now aluminum tiles), wide covered colonnade along south side and part of east ending in half-hexagonal balcony, casement windows (8 single, 4 double), exterior bluestone staircase, ceilings 8.5ft main / 11ft basement. Photos 1-2 viewed: single-storey hip-roof wing, wide louver/casement bands, entry stair with solid rails, colonnade at left.
Match: Score 39.7, nearest 0.3m, 159.6m2 ML footprint; area fits one level of 4,200sqft two-level wing (~181m2/level). Larger 87be769a (424.9m2, 30.4m) rejected as main-house-scale, not the east wing added by this boundary increase. ML outline likely omits colonnade/balcony, flagged.
Local frame u at 16 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Held pending independent judge."""
import math, sys
from pathlib import Path

REF = "87000793"; NAME = "Lihiwai (Boundary Increase)"
GERS = "a8d5d75c-c2ba-4d8e-90d4-de5cb9a2ff65"
FOOTPRINTS=[
 {'gersId': 'a8d5d75c-c2ba-4d8e-90d4-de5cb9a2ff65', 'version': 4, 'outline': [[-157.830974, 21.342161], [-157.831008, 21.342273], [-157.831123, 21.342243], [-157.831089, 21.342131], [-157.830974, 21.342161]]},
]
ANG = 16; EAVE = 6.45; TOTAL = 9.25
WALL = [0.94, 0.91, 0.84, 1]; ROOF = [0.62, 0.38, 0.26, 1]  # Spanish terracotta tile (now aluminium)
ACCENT = [0.32, 0.34, 0.38, 1]; TEXTURE = "stucco"  # bluestone accent
ANCHOR = (-157.8310336, 21.3421938)
WKB = "01030000000100000005000000713ac95697ba63c077f700dd97573540dcd6169e97ba63c0c64d0d349f57354082fe428f98ba63c0f148bc3c9d5735401762f54798ba63c0a1f2afe595573540713ac95697ba63c077f700dd97573540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def double_hip(s, u0, u1, v0, v1, eave, bh, top, over=0.9, bi=0.55, ri=2.4):
    """Hawaiian double-pitched hip: flared shallow lower tier (frustum from
    deep eaves to the pitch break) + steep upper hip."""
    o = (u0-over, u1+over, v0-over, v1+over)
    i = (u0+bi, u1-bi, v0+bi, v1-bi)
    for a, b, c, d in [((o[0],o[2]),(o[1],o[2]),(i[1],i[2]),(i[0],i[2])),
                       ((o[1],o[3]),(o[0],o[3]),(i[0],i[3]),(i[1],i[3])),
                       ((o[1],o[2]),(o[1],o[3]),(i[1],i[3]),(i[1],i[2])),
                       ((o[0],o[3]),(o[0],o[2]),(i[0],i[2]),(i[0],i[3]))]:
        s.B.roof_quad("roof", (s.T(*a), eave), (s.T(*b), eave),
                      (s.T(*c), bh), (s.T(*d), bh))
    s.roof_hip(i[0], i[1], i[2], i[3], bh, top, inset=ri, over=0.14)


def build():
    s = UVSculptor(PTS, T, _th)

    # Double-ell two-level guest wing (text): basement (11 ft) 0..3.35
    # exposed on the east/stream and south-east sides, main floor
    # 3.35..6.25 (8.5 ft ceilings), double-pitched hip roof. Two offset ell
    # blocks; grade terrace masks the basement on the west/street side.
    s.walls(-6,3,-3.5,4.5,0,3.35)          # basement, west ell
    s.walls(3,6.5,-3.5,0.5,0,3.35)         # basement, east ell
    s.box(-8.2,-6.0,-3.5,4.5,3.18,3.35,"trim")  # narrow west grade terrace masking basement street-side
    s.box(-6,3,4.5,5.6,3.18,3.35,"trim")       # north grade strip
    s.walls(-6,3,-3.5,4.5,3.35,6.25)       # main floor, west ell
    s.walls(3,6.5,-3.5,0.5,3.35,6.25)      # main floor, east ell
    # Double-pitched hips following the two ells: flared lower, steep upper.
    double_hip(s,-6,3,-3.5,4.5,EAVE,7.2,TOTAL,ri=2.6)
    double_hip(s,3,6.5,-3.5,0.5,EAVE,7.0,8.6,ri=1.0)
    # Louvered double-casement bands on the south main floor (Photo 1: 4+4
    # louvered openings), unobscured behind the colonnade.
    front=((-6,-3.5),(6.5,-3.5)); back=((3,4.5),(-6,4.5))
    for cu in (-3.2,1.6):
        s.win(front,(cu+6)/12.5,3.6,4.55,6.0)
        for i in range(5):  # louver slats
            h=4.72+0.26*i
            s.box(cu-1.75,cu+1.75,-3.68,-3.58,h,h+0.07,"trim")
    for t in (0.25,0.55,0.85):
        s.win(back,t,1.5,4.6,5.95)  # north casements (8 single + 4 double in all)
    s.win(((6.5,-3.5),(6.5,0.5)),0.5,1.8,4.55,6.0)   # east double casement
    s.win(((-6,4.5),(-6,-3.5)),0.5,1.4,3.4,6.0,"door")  # breezeway door, west
    # Basement windows/vents on the exposed east + south-east faces.
    for t in (0.3,0.7): s.win(((6.5,-3.5),(6.5,0.5)),t,1.1,1.2,2.6)
    for t in (0.62,0.82): s.win(front,t,1.0,1.2,2.6)
    s.win(front,0.72,0.8,0.35,0.95)  # decorative concrete air vent, south basement
    # Walled colonnade along the south side (2 ft 3 in bluestone wall) with
    # posts and shed roof, wrapping part of the east side; gap at the stair.
    s.box(-6,3.6,-6.15,-5.8,3.35,4.04,"accent")
    s.box(5.4,6.5,-6.15,-5.8,3.35,4.04,"accent")
    s.box(8.0,8.35,-3.5,0.5,3.35,4.04,"accent")       # east colonnade low wall
    s.box(-6,6.5,-6.15,-3.5,3.2,3.35,"trim")          # colonnade slate floor
    s.box(6.5,8.35,-3.5,0.5,3.2,3.35,"trim")
    for u in (-5.4,-2.7,0,2.7,6.1):
        s.column(u,-5.95,3.35,6.3,r=0.15)
    for v in (-2.6,-0.6):
        s.column(8.15,v,3.35,6.3,r=0.15)
    s.roof_shed_v(-6,6.5,-6.35,-3.3,6.3,6.72,over=0.15)  # raised so louver bands read unobscured
    s.roof_shed_u(6.3,8.5,-3.5,0.5,6.72,6.3,over=0.15)
    # Exterior bluestone stair, colonnade down to basement level, with solid
    # stepped side walls (photos).
    s.steps(((6.5,-6.15),(-6,-6.15)),0.16,w=1.8,top=3.35,n=10)
    for i in range(5):
        hh=3.35-0.67*i; vv=-6.3-0.64*i
        s.box(3.42,3.72,vv-0.64,vv,0,hh,"wall")
        s.box(5.28,5.58,vv-0.64,vv,0,hh,"wall")
    s.band(-6,6.5,-3.5,4.5,6.0,6.25,mat="trim",off=0.09)  # eave band / carved joists
    for u in (-4,-1.3,1.3,4):  # exposed carved eave joist ends
        s.box(u-0.09,u+0.09,-4.15,-3.5,5.95,6.18,"accent")
    # Half-hexagonal unroofed balcony at the colonnade's east end (text):
    # hexagonal slate floor ringed by the bluestone low wall.
    # Half-hexagonal (trapezoidal) balcony: flat side on the colonnade,
    # three outer edges ringed by the bluestone low wall, unroofed.
    hexpts=[(6.0,-6.15),(9.1,-6.15),(8.3,-8.2),(6.8,-8.2)]
    s.prism(hexpts,3.2,3.35,mat="trim",cap="trim")
    for i in (1,2,3):
        s.seg(hexpts[i],hexpts[(i+1)%4],3.35,4.04,"accent")
    # Documented details: colonnade doors (2 upstairs), basement door east,
    # concrete lintels over south casements, copper drain boxes, statue niche.
    s.win(front,0.06,1.0,3.35,5.9,"door"); s.win(front,0.94,1.0,3.35,5.9,"door")
    s.win(((6.5,-3.5),(6.5,0.5)),0.88,1.0,0,2.5,"door")
    for cu in (-3.2,1.6): s.box(cu-1.95,cu+1.95,-3.72,-3.5,6.0,6.22,"trim")
    for u in (-6.2,6.7): s.box(u-0.22,u+0.22,-4.55,-4.15,5.35,6.05,"accent")
    s.box(-6.15,-5.95,-1.2,0.2,4.2,5.7,"accent")  # statue niche, west/garden wall

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.45 m / total 9.25 m (stage-6 fix, two levels); see README.")

if __name__ == "__main__":
    _res = write_model(SPEC, build().B.g, HERE, "candidate", extras={"held": True, "heldReason": "stage-6 fix, independent re-judge pending; see README"})
    # Clean final script (no legacy stage params): apply documented wall
    # colour to the wall material, which write_model otherwise leaves pale.
    import json as _json
    _p = HERE / "candidate.gltf"; _d = _json.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"] == "wall":
            _m.setdefault("pbrMetallicRoughness", {})["baseColorFactor"] = WALL
    _p.write_text(_json.dumps(_d, separators=(",", ":")))
    print(_res)
