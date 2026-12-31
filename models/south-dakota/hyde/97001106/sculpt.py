#!/usr/bin/env python3
"""Gerhart, Augustus and Augusta, House (97001106) — NPS Text Section 7 + Photos exterior. Large two-story Folk Victorian asymmetrical cross plan: 1889 front-gable-and-wing + 1896 west wing + 1928 east enclosed sleeping porch with hipped roof and 2nd balcony, cross-gabled wood-shingle roof, weatherboard, stone/concrete foundation, 1/1 windows (east ribbon of 3 + coupled pair), south gable entry addition + bay, north/south shed dormers on 1896 wing, brick chimney, garage not modelled. Match: point-in-footprint score 90.0 but 24.2x20.7 m merged/oversize envelope; stage-5 cross plan re-proportioned smaller inside envelope (not filling it), porch hip roof raised above readable balcony, foundation clipped per volume, shed dormers. Held pending re-judge."""
FOOTPRINTS=[
 {'gersId': 'dc222dba-4857-49ae-8e5c-fadd8893df7b', 'version': 4, 'outline': [[-99.4421269, 44.5173064], [-99.4418775, 44.5173089], [-99.4418812, 44.5174935], [-99.4421401, 44.5174908], [-99.4421397, 44.5174707], [-99.4421826, 44.5174703], [-99.442181, 44.5173881], [-99.4421285, 44.5173886], [-99.4421269, 44.5173064]]},
]
import sys
from pathlib import Path
REF="97001106"; NAME="Gerhart, Augustus and Augusta, House"
GERS="dc222dba-4857-49ae-8e5c-fadd8893df7b"
ANG=0; EAVE=6.2; TOTAL=9.4
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.25, 0.20, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-99.4420821875, 44.5174146625)
WKB="01030000000100000009000000a40ba0ce4bdc58c079019b1837424640a6d590b847dc58c002b7932d37424640e7ad15c847dc58c040321d3a3d4246400370fd054cdc58c08dfd76233d424640d9f04f044cdc58c0b191da7a3c4246400e773fb84cdc58c05e937f773c424640687a89b14cdc58c0776bf4c5394246404a0856d54bdc58c05f2926ca39424640a40ba0ce4bdc58c079019b1837424640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
# Cross plan inside merged envelope: 1889 block u -3.8..4.2 v -7.5..5.5,
# 1896 west wing u -7.0..-3.8, 1928 east porch u 4.2..7.6. East strip left open.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-3.8,-7.5),(4.2,-7.5),(4.2,5.5),(-3.8,5.5)],0,EAVE,mat="wall")  # 1889 block
    s.roof_gable(-3.8,4.2,-7.5,5.5,EAVE,TOTAL,axis="v",over=0.45)
    s.prism([(-7.0,-2.5),(-3.8,-2.5),(-3.8,5.0),(-7.0,5.0)],0,EAVE,mat="wall")  # 1896 west wing
    s.roof_gable(-7.0,-1.0,-2.5,5.0,EAVE,8.8,axis="u",over=0.4)
    s.prism([(4.2,-5.5),(7.6,-5.5),(7.6,3.5),(4.2,3.5)],0,3.3,mat="wall")  # 1928 enclosed porch
    # balcony above porch, readable under hipped roof raised above it
    s.box(4.2,7.6,-5.5,3.5,3.3,3.55,"trim")  # balcony floor
    s.box(4.2,7.6,-5.5,-5.2,3.55,4.45,"wall"); s.box(4.2,7.6,3.2,3.5,3.55,4.45,"wall")  # balcony side walls
    s.rail(((7.6,-5.2),(7.6,3.2)),3.55,4.45,n=14)  # open east balcony rail
    for v in (-5.2,3.2): s.column(7.45,v,3.55,5.6,r=0.09)
    s.roof_hip(4.2,7.6,-5.5,3.5,5.6,6.9,1.6,over=0.35)  # hip roof above balcony
    s.win(((4.2,1.5),(4.2,-2.5)),0.5,1.0,3.55,5.9,"door")  # balcony door
    E=((7.6,-5.5),(7.6,3.5))
    s.win(E,0.12,1.0,0.15,2.6,"door")  # SE porch entrance
    for t in (0.38,0.50,0.62): s.win(E,t,0.85,1.05,2.7)  # ribbon of 3, divided
    for t in (0.82,0.93): s.win(E,t,0.8,1.05,2.7)  # coupled pair, divided
    N=((-3.8,5.5),(4.2,5.5)); S=((4.2,-7.5),(-3.8,-7.5)); W=((-7.0,5.0),(-7.0,-2.5))
    for t in (0.25,0.55,0.85): s.win(N,t,0.95,1.15,2.95); s.win(N,t,0.95,4.0,5.8)
    for t in (0.2,0.8): s.win(S,t,0.95,1.15,2.95)
    s.win(S,0.5,0.95,4.0,5.8); s.win(S,0.5,0.85,6.9,8.2)
    s.box(-1.2,1.2,-8.6,-7.5,0,3.1,"wall"); s.roof_gable(-1.2,1.2,-8.6,-7.5,3.1,4.2,axis="v",over=0.25)
    s.win(((1.2,-8.6),(-1.2,-8.6)),0.5,1.0,0.15,2.6,"door")  # south entry addition
    s.box(2.6,4.2,-8.15,-7.5,0,2.9,"wall"); s.win(((4.2,-8.15),(2.6,-8.15)),0.5,1.3,1.0,2.6)  # south bay
    s.win(W,0.35,0.95,1.15,2.95); s.win(W,0.3,0.95,4.0,5.8); s.win(W,0.65,0.95,4.0,5.8)
    s.win(W,0.85,0.95,0.4,2.7,"door")
    # shed (not gabled) dormers on 1896 wing, north + south
    s.box(-6.3,-4.5,3.9,5.0,6.4,7.6,"wall"); s.roof_shed_v(-6.3,-4.5,3.9,5.05,7.9,7.55,over=0.1)
    s.win(((-6.3,5.0),(-4.5,5.0)),0.5,1.1,6.6,7.45)
    s.box(-6.3,-4.5,-2.5,-1.4,6.4,7.6,"wall"); s.roof_shed_v(-6.3,-4.5,-2.55,-1.4,7.55,7.9,over=0.1)
    s.win(((-4.5,-2.5),(-6.3,-2.5)),0.5,1.1,6.6,7.45)
    s.chimney(0.2,2.5,8.8,10.2,w=0.85,mat="accent")
    # foundation clipped to each volume's plan (no floating outline)
    s.band(-3.8,4.2,-7.5,5.5,0,0.7,mat="trim",off=0.05)
    s.band(-7.0,-3.8,-2.5,5.0,0,0.7,mat="trim",off=0.05)
    s.band(4.2,7.6,-5.5,3.5,0,0.7,mat="trim",off=0.05)
    s.band(-3.8,4.2,-7.5,5.5,3.35,3.55,mat="trim",off=0.05)
    for u,v in ((-3.8,-7.5),(-3.8,5.5),(4.2,5.5)): s.box(u-0.13,u+0.13,v-0.13,v+0.13,0,EAVE,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: White two-story cross-gabled house re-proportioned inside merged envelope (eave 6.2, ridge 9.4 m), west wing, east enclosed porch with readable balcony under raised hip roof, shed dormers, clipped foundation. Held pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"merged","heldReason":"held pending independent re-judge after stage-5 fix; merged/oversize footprint, house placement inside envelope inferred; wing proportions from text/photo only."}))
