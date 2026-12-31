#!/usr/bin/env python3
"""M.S. Botelho Building and Garage (100002214). Evidence: Section 7 + photos in Text PDF viewed (Photos PDF placeholder). Two-story shiplap main ~50x80ft, 3 bays, 5 upper 4x4 sash, stepped false front with chevron apex + centered lunette vent, front-facing totan gable behind, green pent awning on 6 paneled Doric columns wrapping Hilo side, single-story garage ~40x70ft to Waipio with gabled totan roof, shiplap parapet, diagonal-board sliding doors. MATCH: main is west/center of merged c174096f (u=-14.1..1.2; east strip is First Bank, separate ref); garage is separate footprint d92c059d immediately west (u=-25..-14.1), included in FOOTPRINTS. Cream walls, tan trim, green metal roofs. u along Mamane (-23 deg), front v=-9.25."""
import math, sys
from pathlib import Path
REF = "100002214"; NAME = "M.S. Botelho Building and Garage"
GERS = "c174096f-366a-4207-9306-c0ae7941f4df"
FOOTPRINTS=[
 {'gersId': 'c174096f-366a-4207-9306-c0ae7941f4df', 'version': 1, 'outline': [[-155.4659256, 20.0785909], [-155.4659961, 20.0784377], [-155.4657481, 20.0783371], [-155.4656777, 20.0784903], [-155.4659256, 20.0785909]]},
 {'gersId': 'd92c059d-cee3-402f-90fc-d58701be4bb0', 'version': 1, 'outline': [[-155.4659032, 20.0786406], [-155.4659993, 20.0786793], [-155.4660915, 20.0784774], [-155.4659961, 20.0784377], [-155.4659256, 20.0785909], [-155.4659032, 20.0786406]]},
]
ANG = -23; EAVE = 7.0; TOTAL = 8.85
WALL = [0.88, 0.82, 0.67, 1]; ROOF = [0.15, 0.42, 0.3, 1]
ACCENT = [0.45, 0.36, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.465836875, 20.078464)
WKB = "01030000000100000005000000d0cbcddce86e63c0614381881e1434400932a770e96e63c001463c7e1414344093358f68e76e63c0409072e60d1434403f7febd4e66e63c0a08db7f017143440d0cbcddce86e63c0614381881e143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: garage (west, own footprint) + two-story main (merged footprint west/center)
    s.walls(-25.0,-14.1,-9.1,11.5,0,3.8)  # garage
    s.roof_gable(-25.0,-14.1,-9.1,11.5,3.8,5.3,axis="v",over=0.35)
    s.walls(-23.2,-15.2,11.5,15.2,0,3.2)  # historic rear garage extension
    s.roof_gable(-23.2,-15.2,11.5,15.2,3.2,4.4,axis="v",over=0.3)
    s.box(-25.0,-14.1,-9.35,-8.95,0,4.55,"wall")  # garage shiplap parapet
    s.walls(-14.1,1.2,-9.25,9.25,0,7.0)  # main two-story block
    s.roof_gable(-14.1,1.2,-9.25,9.25,7.0,8.55,axis="v",over=0.4)  # front-facing gable behind false front
    s.box(-14.1,1.2,-9.5,-9.05,0,7.85,"wall")  # false front
    s.box(-11.6,-1.3,-9.5,-9.05,7.85,8.15,"wall")  # shallow stepped shoulder
    # Stepped chevron pediment (judge stage-5): sloped sides rising to a
    # central apex at 8.85 m, extruded through the false-front thickness,
    # replacing the three blunt rectangular tiers to 9.0 m
    for v in (-9.5,-9.05):
        s.B.g.triangle("wall",P(s.T(-9.6,v),8.15),P(s.T(-3.3,v),8.15),P(s.T(-6.45,v),8.85))
    for (u0,h0),(u1,h1) in (((-9.6,8.15),(-6.45,8.85)),((-6.45,8.85),(-3.3,8.15))):
        s.B.g.quad("trim",P(s.T(u0,-9.56),h0),P(s.T(u1,-9.56),h1),
                   P(s.T(u1,-9.0),h1),P(s.T(u0,-9.0),h0))  # chevron coping
    s.box(-11.0,-1.9,-9.62,-9.48,7.12,7.62,"accent")  # painted name/date sign band
    s.roof_shed_v(-25.2,1.4,-12.1,-9.2,3.35,4.05,over=0.05)  # green pent awning, garage+main
    s.roof_shed_u(1.2,3.1,-9.25,7.0,4.05,3.35,over=0.05)  # awning wraps Hilo side (approx, into infill gap)
    # Openings/features: three differentiated storefront bays (judge stage-5)
    front=((-14.1,-9.25),(1.2,-9.25)); gfront=((-25.0,-9.1),(-14.1,-9.1))
    def fu(u): return (u + 14.1) / 15.3  # front u -> segment t
    # Waipio bay: door with nine-pane window flanked by paired displays;
    # stair door immediately right of the garage kept distinct at u=-13.55
    s.win(front,fu(-13.55),0.95,0.25,2.9,"door")
    s.win(front,fu(-12.35),1.25,0.75,2.9); s.win(front,fu(-9.85),1.25,0.75,2.9)
    s.win(front,fu(-11.1),1.0,0.25,2.9,"door"); s.win(front,fu(-11.1),0.8,1.55,2.75)  # nine-pane door window
    # Center bay: recessed double doors, canted two-pane windows, 8-lite displays
    s.box(-7.55,-7.35,-9.55,-9.2,0.1,3.5,"accent"); s.box(-5.55,-5.35,-9.55,-9.2,0.1,3.5,"accent")
    s.box(-7.55,-5.35,-9.55,-9.2,3.3,3.5,"accent")  # recessed entry jambs/head
    s.win(front,fu(-6.45),1.8,0.25,2.9,"door")
    for a,b in (((-8.55,-9.25),(-7.75,-9.62)),((-5.15,-9.62),(-4.35,-9.25))):
        s.win((a,b),0.5,0.72,0.85,2.9)  # canted entry windows
    s.win(front,fu(-8.95),1.35,0.75,2.9); s.win(front,fu(-3.95),1.35,0.75,2.9)  # 8-lite displays
    # Hilo bay: display window + single door
    s.win(front,fu(-2.15),2.1,0.75,2.9); s.win(front,fu(0.25),1.0,0.25,2.9,"door")
    # Wood-slat transoms over every storefront opening
    for u,w in ((-12.35,1.25),(-9.85,1.25),(-11.1,1.0),(-6.45,1.8),(-8.95,1.35),(-3.95,1.35),(-2.15,2.1),(0.25,1.0)):
        s.win(front,fu(u),w,3.02,3.42)
        for h in (3.14,3.28): s.box(u-w/2,u+w/2,-9.34,-9.28,h,h+0.05,"trim")
    for i in range(5): s.win(front,0.14+i*0.18,1.25,4.55,6.35)  # five upper 4x4 sash
    s.win(front,0.50,1.05,8.22,8.72,"arch")  # lunette vent centered in chevron field
    for du in (-0.32,0.0,0.32):  # wood-slat ventilators flanking lunette
        s.box(-6.45+du-0.05,-6.45+du+0.05,-9.58,-9.5,8.18,8.62,"trim")
    # Garage: cream diagonal-board sliding doors (not brown accent)
    s.win(gfront,0.42,3.6,0.2,3.1,mat="trim")
    gu = -25.0 + 10.9 * 0.42
    for i in range(5):  # diagonal boarding strips across the door face
        u0 = gu - 1.7 + i * 0.72
        s.B.g.quad("accent",P(s.T(u0,-9.24),0.25),P(s.T(u0+0.16,-9.24),0.25),
                   P(s.T(u0+1.35,-9.24),3.05),P(s.T(u0+1.19,-9.24),3.05))
    s.box(gu-0.05,gu+0.05,-9.26,-9.18,0.2,3.1,"accent")  # sliding-door centre seam
    s.win(gfront,0.82,1.1,0.9,2.6)
    east=((1.2,-9.25),(1.2,9.25)); rear=((1.2,9.25),(-14.1,9.25))
    s.seg((1.2,-9.25),(1.2,9.25),3.9,7.0,mat="trim",off=0.03)  # Hilo composition-shingle upper wall
    for t in (0.14,0.32,0.50,0.68,0.86):  # five pairs of 2x2 sash, Hilo side
        s.win(east,t-0.02,0.55,4.55,6.35); s.win(east,t+0.02,0.55,4.55,6.35)
    for t in (0.25,0.55): s.win(east,t,1.0,1.1,2.7)
    # Hilo covered walkway under the awning wrap: deck, posts, railing
    s.box(1.2,3.05,-9.0,7.0,0.82,0.98,"trim")
    for v in (-8.0,-4.0,0.0,4.0,6.5): s.box(2.78,2.94,v-0.08,v+0.08,0,3.38,"trim")
    s.rail(((3.0,-8.6),(3.0,6.8)),0.98,1.88,n=14)
    for t in (0.18,0.38,0.62,0.82): s.win(rear,t,1.05,4.55,6.35)
    for t in (0.25,0.50,0.75): s.win(rear,t,1.05,1.1,2.7)
    s.win(rear,0.50,1.2,7.15,7.75,"arch")  # rear pediment semicircular vent
    s.box(-14.1,1.2,9.05,9.42,7.78,7.95,"trim")  # rear pediment coping
    # Rear stair/landing complex + raised understory slats
    s.win(rear,0.88,0.95,3.65,5.85,"door")
    s.box(-2.6,-0.2,9.25,10.45,3.45,3.62,"trim")
    for u,v in [(-2.45,10.3),(-0.35,10.3)]: s.box(u-0.09,u+0.09,v-0.09,v+0.09,0,3.47,"trim")
    for i in range(8): s.box(-3.0-i*0.34,-2.6-i*0.34,9.55,10.35,0,3.25-i*0.4,"trim")
    s.rail(((-5.7,10.38),(-0.25,10.38)),3.62,4.5,n=10)
    for u in [-13.6 + x * 0.55 for x in range(26)]:
        s.box(u,u+0.3,9.14,9.22,0,0.9,"accent")  # rear understory slat skirt
    for u in (-23.5,-18.5,-13.5,-8.5,-3.5,0.6):  # six Doric columns on concrete-block bases
        s.box(u-0.26,u+0.26,-12.01,-11.49,0,0.55,"trim")
        s.column(u,-11.75,0.55,3.42,r=0.17,mat="trim")
    # Materials/refinement (generic bracket row at 7.85 removed per judge)
    s.band(-14.1,1.2,-9.25,9.25,6.72,7.0,mat="trim",off=0.08)  # cornice
    s.band(-14.1,1.2,-9.25,9.25,3.95,4.2,mat="trim",off=0.06)  # awning-level band
    s.band(-25.0,-14.1,-9.1,11.5,0,0.5,mat="trim",off=0.05)
    for u in (-14.05,1.15): s.box(u-0.16,u+0.16,-9.42,-9.08,0,7.85,"trim")
    s.box(-25.15,-13.95,-9.45,-8.9,4.55,4.72,"trim")  # garage parapet cap
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Main eave 7.0 / chevron false-front total 8.85 m; garage eave 3.8. Merged c174 west/center + d92 garage.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held; stage-5 judge fixes applied, re-judge pending; merged shared footprint c174096f (main modeled) + garage d92c059d"}))
