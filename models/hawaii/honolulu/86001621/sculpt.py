#!/usr/bin/env python3
"""Eyman, Jessie--Judson, Wilma, House (86001621). Evidence: Single-story frame U-plan house, double-pitched hipped Hawaiian roof, board-and-batten siding, enclosed L-shaped lanai + living room in main body above grade over latticed basement, sliding plate-glass lanai windows, pair of 12-light sliding living-room windows, 10-light French doors to rear court, 6x6 double-hung bedroom sash, lava-rock fireplace chimney, maid/garage wing. Photos 1-3 viewed (looking E at garage/living room; interiors).
Local frame u at 52 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "86001621"; NAME = "Eyman, Jessie--Judson, Wilma, House"
GERS = "0f00b29c-c9e8-4b55-887b-81740bcbcc78"
FOOTPRINTS=[
 {'gersId': '0f00b29c-c9e8-4b55-887b-81740bcbcc78', 'version': 4, 'outline': [[-157.800981, 21.311448], [-157.800869, 21.311367], [-157.80074, 21.311522], [-157.800852, 21.311603], [-157.800981, 21.311448]]},
]
ANG = 52; EAVE = 4.1; TOTAL = 8.4
WALL = [0.34, 0.24, 0.16, 1]; ROOF = [0.38, 0.32, 0.26, 1]  # dark board-and-batten, roof a tone lighter so pitch break reads
ACCENT = [0.12, 0.16, 0.18, 1]; TEXTURE = "board-and-batten"
ANCHOR = (-157.8008605, 21.311485)
WKB = "01030000000100000005000000f5f6e7a2a1b963c094675e0ebb4f35402b6c06b8a0b963c0bb0d6abfb54f35402b137ea99fb963c009fce1e7bf4f3540f59d5f94a0b963c0e355d636c54f3540f5f6e7a2a1b963c094675e0ebb4f3540"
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
    # Massing: U-plan inside ML rectangle - main NW bar, two SE wings, open court
    s.box(-10.9,10.9,0.8,7.3,0,0.9,"accent")  # latticed basement plinth under main body
    s.walls(-10.9,10.9,0.8,7.3,0.9,EAVE)
    s.walls(-10.9,-4.8,-7.3,0.8,0.4,EAVE-0.3)   # SW wing (bedrooms)
    s.walls(4.8,10.9,-7.3,0.8,0.4,EAVE-0.3)     # NE wing (dining/kitchen)
    # Maid/garage wing extending south off the dining/kitchen wing (text);
    # beyond the ML rectangle, which is partial for the complex (README).
    s.walls(5.4,10.9,-12.6,-7.3,0.2,3.3)
    # True double-pitched Hawaiian hips: flared shallow lower tier with deep
    # eaves, steep upper tier, separate peaks per body (Photo 1).
    double_hip(s,-10.9,10.9,0.8,7.3,EAVE,4.95,TOTAL,over=0.95,ri=3.4)
    for (a,b) in ((-10.9,-4.8),(4.8,10.9)):
        double_hip(s,a,b,-7.3,0.8,EAVE-0.3,4.55,6.15,over=0.85,ri=1.7)
    double_hip(s,5.4,10.9,-12.6,-7.3,3.3,4.05,5.55,over=0.8,ri=1.4)  # garage peak
    s.chimney(2.6,4.6,4.6,TOTAL,w=1.9,mat="accent")  # lava-rock chimney mass, clear of ridge
    # Openings: NW facade lanai/living glass, court French doors, sash wings
    front=((-10.9,7.3),(10.9,7.3)); court=((-4.8,0.8),(4.8,0.8))
    for t in (0.13,0.28,0.43): s.win(front,t,1.9,1.35,3.4)  # sliding plate-glass lanai
    for t in (0.66,0.82): s.win(front,t,1.5,1.4,3.35)       # pair of 12-light living windows
    # Court wall faces -v: segment reversed so openings sit on the court face.
    court_r=((4.8,0.8),(-4.8,0.8))
    s.win(court_r,0.5,1.9,0.95,3.3,"door")                  # 10-light French doors + sidelights
    s.win(court_r,0.24,1.1,1.4,3.15); s.win(court_r,0.76,1.1,1.4,3.15)
    s.win(((-4.8,-7.3),(-4.8,0.8)),0.45,1.5,0.95,3.2,"door")  # 8-light glass doors, bedroom wing
    s.win(((4.8,0.8),(4.8,-7.3)),0.4,1.1,0.95,3.2,"door")     # Dutch door, living room to court
    # Open garage bay on the garage wing's south end (car visible, Photo 1).
    s.win(((10.9,-12.6),(5.4,-12.6)),0.5,3.4,0.15,2.65,"door")
    s.win(((5.4,-7.3),(5.4,-12.6)),0.5,1.0,1.3,2.7)          # maid's quarters sash
    for seg in (((-10.9,-7.3),(-10.9,0.8)),((10.9,0.8),(10.9,-7.3)),
                ((-10.9,-7.3),(-4.8,-7.3)),((4.8,-7.3),(10.9,-7.3))):
        s.win(seg,0.35,1.05,1.45,3.15); s.win(seg,0.68,1.05,1.45,3.15)  # 6x6 sash
    s.steps(((-10.9,0.8),(-10.9,7.3)),0.5,w=1.8,top=0.9,n=4)  # south-side entry steps (SW end)
    # Materials/refinement: lattice bands, eave brackets, court rail
    for z in (0.25,0.55): s.band(-10.9,10.9,0.8,7.3,z,z+0.14,mat="trim",off=0.08)
    s.band(-10.9,10.9,0.8,7.3,EAVE-0.28,EAVE,mat="trim",off=0.1)
    s.brackets(front,EAVE-0.05,n=14)
    # Board-and-batten battens on the dark front/court faces, light trim.
    for i in range(23):
        u=-10.4+0.95*i
        s.box(u-0.05,u+0.05,7.3,7.42,0.95,EAVE-0.3,"roof")  # battens a tone off the wall
    s.box(-4.8,4.8,-7.3,0.8,0,0.14,"roof")  # landscaped court surface (no rail: none evidenced)
    # Light eave fascia + pitch-break line on the primary facade so the
    # double-pitched Hawaiian roof reads against the dark walls (Photo 1).
    s.box(-11.85,11.85,8.12,8.3,EAVE-0.14,EAVE+0.04,"trim")
    s.box(-10.35,10.35,6.62,6.78,4.82,4.98,"trim")
    # Sill/head trim tying the lanai + living-room glass into one facade band.
    s.box(-9.6,9.6,7.3,7.44,3.36,3.5,"trim"); s.box(-9.6,9.6,7.3,7.44,1.22,1.34,"trim")
    # Open garage bay: dark recess + lintel, car bay not a glazed door.
    s.box(6.6,10.2,-12.72,-12.55,0.1,2.7,"accent")
    s.box(6.4,10.4,-12.78,-12.5,2.7,2.92,"trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.1 m / total 8.4 m (stage-6 fix, chimney); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-6 fix, re-judge pending; see README"}))
