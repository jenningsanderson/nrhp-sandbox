#!/usr/bin/env python3
"""Evidence: nomination Section 7 + front/side/rear photos in Text PDF viewed
(Photos PDF not digitized). Two-storey 1950 theatre, brick/structural tile,
flat vinyl roof, faces south on Main St; bottom 12 ft of facade irregular
rhyolite 'brick', marquee canopy over angled entrance with three sets of
glass double doors + six transoms, east storefront office with plate-glass
window, upper facade pink sheet-metal panels with eight casement windows
behind a large turquoise sheet-metal lattice, sheet-metal pylon over west
side with neon artist's palette + HYART. East wall: office entrance + six
second-storey windows; small one-storey brick shop/garage structures north.
Match: point-in-footprint named 'Hyart Theater' 97aa1de3, score 111.7.
Footprint L: theatre block west ~19x64 m + east office wing south ~7x22 m;
front (south) at v=-28.7, u east. Sculpt origin = ring vertex-mean.
Stage 5 (judge fix): east annex lowered to one storey, lattice/pink/casements
confined to main facade, diagonal diamond lattice, narrow pylon blade with
vertical HYART over palette, angled entrance recess, north annex expressed
as lower rear mass (tall block ends v=30.5).
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '97aa1de3-5f6c-4613-80a2-5e7d4d7c1f63', 'version': 2, 'outline': [[-108.388017, 44.8382321], [-108.3882574, 44.8382318], [-108.3882559, 44.8376538], [-108.3879287, 44.8376542], [-108.3879292, 44.8378547], [-108.3880159, 44.8378546], [-108.388017, 44.8382321]]},
]
import math, sys
from pathlib import Path

REF = "08001304"; NAME = "Hyart Theater"
GERS = "97aa1de3-5f6c-4613-80a2-5e7d4d7c1f63"
ANG = 0; EAVE = 7.1; TOTAL = 14.0
WALL = [0.55, 0.36, 0.28, 1]; ROOF = [0.86, 0.56, 0.58, 1]  # pink sheet-metal panel band (roof mat); flat vinyl roofs use trim
ACCENT = [0.15, 0.45, 0.48, 1]; TEXTURE = "brick"
ANCHOR = (-108.38806735, 44.83791353)
WKB = "01030000000100000007000000b1524145d5185bc08cfa7f304b6b464085db9035d9185bc0cebbfb2d4b6b4640a93e462fd9185bc0602f5e3d386b464082ebe5d2d3185bc0b42db940386b464076cafed4d3185bc063a6a3d23e6b4640fe34a440d5185bc0cee6ccd13e6b4640b1524145d5185bc08cfa7f304b6b4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    # tall theatre block (south front split for angled entrance recess),
    # lower one-storey north shop/garage annex, low east office annex
    s.walls(-15.0, 4.0, -28.7, 30.5, 0, EAVE, sides="NEW")
    s.seg((4.0,-28.7),(0.5,-28.7),0,EAVE,"wall")       # front east of entrance
    s.seg((-8.5,-28.7),(-15.0,-28.7),0,EAVE,"wall")    # front west of entrance
    s.seg((0.5,-28.7),(-8.5,-28.7),4.5,EAVE,"wall")    # front above entrance
    s.box(-15.0, 4.0, -28.7, 30.5, EAVE-0.15, EAVE+0.12, "trim")  # flat vinyl roof
    s.walls(-15.0, 4.0, 30.5, 35.2, 0, 3.6)            # north annex, lower rear mass
    s.box(-15.0, 4.0, 30.5, 35.2, 3.5, 3.72, "trim")
    s.walls(4.0, 10.9, -28.7, -6.5, 0, 3.6)            # east annex, ONE storey
    s.box(4.0, 10.9, -28.7, -6.5, 3.5, 3.72, "trim")
    # narrow sheet-metal pylon blade at west facade end (~2x facade height)
    s.box(-15.2, -13.4, -29.6, -28.4, 0, TOTAL, "trim")
    s.box(-15.35, -13.25, -29.7, -28.3, TOTAL, TOTAL+0.22, "accent")

    front=((4.0,-28.7),(-15.0,-28.7))  # main south facade only, east->west
    def t_of(seg, coord):
        a,b=seg; return (coord-a[0])/(b[0]-a[0]) if abs(b[0]-a[0])>abs(b[1]-a[1]) else (coord-a[1])/(b[1]-a[1])
    # angled entrance recess: angled side walls + back wall with
    # 3 glass double doors, each with 2 transoms (6 total)
    s.seg((-8.5,-28.7),(-6.8,-27.3),0,4.5,"trim")
    s.seg((-0.8,-27.3),(0.5,-28.7),0,4.5,"trim")
    s.seg((-0.8,-27.3),(-6.8,-27.3),0,4.5,"trim")
    back=((-0.8,-27.3),(-6.8,-27.3))
    for cu in (-5.7,-3.8,-1.9):
        s.win(back,t_of(back,cu),1.7,0,2.85,"door")
        for d in (-0.43,0.43):
            s.win(back,t_of(back,cu+d),0.78,2.95,3.65)
    # poster frames on west angled wall + front, stair door west, planter window
    s.win(((-8.5,-28.7),(-6.8,-27.3)),0.5,1.0,0.9,2.7)
    s.win(front,t_of(front,-10.6),1.15,0.9,2.7)
    s.win(front,t_of(front,-12.6),1.05,0,2.85,"door")
    s.box(-11.9,-9.3,-29.25,-28.75,0,0.55,"wall")      # planter
    # east office storefront in main facade + low annex front (dark door/window)
    s.win(front,t_of(front,2.2),2.9,0.7,3.3)
    s.win(front,t_of(front,0.95),0.0+0.95,0,2.85,"door")
    annex_front=((10.9,-28.7),(4.0,-28.7))
    s.win(annex_front,t_of(annex_front,8.6),2.6,0.4,2.9,"door")
    s.win(annex_front,t_of(annex_front,5.6),1.6,0.9,2.7)
    # marquee over entrance/main front: fascia with HYART lettering + returns
    s.box(-14.8, 3.8, -30.15, -28.55, 3.95, 4.55, "trim")
    s.box(-14.8, 3.8, -30.15, -28.55, 3.8, 3.95, "accent")   # soffit band
    s.box(-14.8,-14.55,-30.15,-28.55,3.8,4.55,"trim")        # west return
    s.box(3.55,3.8,-30.15,-28.55,3.8,4.55,"trim")            # east return
    for i in range(5):                                        # HYART on fascia
        u=0.6+i*0.62
        s.box(u-0.2,u+0.2,-30.32,-30.12,4.05,4.45,"accent")
    for i in range(12):                                       # changeable-letter ticks
        u=-13.6+i*0.85
        s.box(u-0.28,u+0.28,-30.32,-30.12,4.12,4.38,"accent")
    # pink sheet-metal panel band + 8 casements, main facade only
    s.seg((4.0,-28.7),(-15.0,-28.7),4.55,7.05,"roof",0.05)
    for i in range(8):
        cu=-12.9+i*2.18
        s.win(front,t_of(front,cu),1.05,5.0,6.45)
    # turquoise DIAGONAL diamond lattice over pink band, main facade only
    def diag(u0,h0,u1,h1):
        du,dh=u1-u0,h1-h0; L=(du*du+dh*dh)**0.5; w=0.055
        pu,ph=-dh/L*w,du/L*w
        s.B.g.quad("accent",P(s.T(u0+pu,-29.02),h0+ph),P(s.T(u1+pu,-29.02),h1+ph),
                   P(s.T(u1-pu,-29.02),h1-ph),P(s.T(u0-pu,-29.02),h0-ph))
    for i in range(15):
        u=-15.4+i*1.38
        diag(u,4.55,u+1.25,7.05); diag(u+1.25,4.55,u,7.05)
    s.box(-15.0,4.0,-29.08,-28.92,4.5,4.62,"accent")
    s.box(-15.0,4.0,-29.08,-28.92,6.98,7.1,"accent")
    # pylon: vertical HYART lettering over artist palette disc
    for i in range(5):
        h=13.55-i*0.68
        s.box(-14.75,-13.85,-29.82,-29.58,h-0.52,h,"accent")
    s.win(((-13.4,-29.6),(-15.2,-29.6)),0.5,1.55,8.55,10.1,"disc")
    s.box(-14.45,-14.15,-29.85,-29.6,7.6,8.55,"accent")  # palette stem/support
    # east wall: office entrance on low annex; six second-storey windows on
    # the MAIN block east wall above annex roof; fire doors E/W
    east_annex=((10.9,-28.7),(10.9,-6.5))
    s.win(east_annex,0.16,1.1,0,2.7,"door")
    s.win(east_annex,0.55,1.4,1.1,2.7)
    east_main=((4.0,-28.7),(4.0,30.5))
    for i in range(6):
        s.win(east_main,t_of(east_main,-24.0+i*3.4),1.0,4.7,6.2)
    s.win(east_main,t_of(east_main,-2.0),1.1,0,2.7,"door")   # east fire door
    s.win(((-15.0,30.5),(-15.0,-28.7)),0.10,1.1,0,2.7,"door")  # west fire door
    for cu in (-11.0,-5.5,0.0):                               # rear annex windows
        s.win(((4.0,35.2),(-15.0,35.2)),t_of(((4.0,35.2),(-15.0,35.2)),cu),1.3,1.2,2.7)
    s.win(((4.0,35.2),(-15.0,35.2)),t_of(((4.0,35.2),(-15.0,35.2)),2.8),1.1,0,2.6,"door")
    # rhyolite lower 12 ft: variegated stone blocks (alternating trim/wall)
    s.seg((10.9,-28.7),(0.5,-28.7),0,3.66,"trim",0.04); s.seg((-8.5,-28.7),(-15.0,-28.7),0,3.66,"trim",0.04)
    for row in range(5):
        h=0.18+row*0.7
        for i in range(18):
            u=-14.6+i*1.42+(0.7 if row%2 else 0)
            if u<10.4 and not (-8.5<u<0.5) and (row+i)%3==0:
                s.box(u-0.55,u+0.55,-28.92,-28.78,h,h+0.52,"wall")
    # parapet caps
    s.band(-15.0,4.0,-28.7,30.5,EAVE,EAVE+0.28,"trim",0.08)
    s.band(4.0,10.9,-28.7,-6.5,3.6,3.84,"trim",0.08)
    s.band(-15.0,4.0,30.5,35.2,3.6,3.84,"wall",0.08)
    s.chimney(-6,27,EAVE,EAVE+1.1,w=0.8)                        # rear chimney (photo)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Facade/auditorium eave 7.1 m (Overture height 7.07 m); sheet-metal pylon to ~14.0 m, about twice facade height (photo proportion, unverified). Pink panel band uses roof material; flat vinyl roofs are trim.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage 3 HELD (mean 3.0); stage 5 judge-fix candidate pending re-judge; anchor unverified"}))
