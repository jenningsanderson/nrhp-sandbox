#!/usr/bin/env python3
"""Stroppel Hotel and Hot Mineral Baths (100012183) — NPS PDFs not digitized; substitute South Dakota nomination Section 7 + exterior photos. Gable-front 2.5-story hotel, smaller cross-gabled + shed rear additions, 1940 east shed lean-to baths (southern half), Masonite S/W vs faux-brick asphalt shingle N/E, metal roof, south storefront pent roof + enclosed 2nd porch, gabled south dormer, hipped W/E dormers, HOTEL/STROPPEL INN signs. Match: point-in-footprint, score 113.5, name-sim 0.94, 12.5x29.9 m merged rectangle; stage-5 rear additions shrunk/stepped inside envelope, east wall restored with 5+8 windows, faux-brick N/E differentiated (accent) from light Masonite S/W (wall), glass in roof-grey. Held pending re-judge."""
FOOTPRINTS=[
 {'gersId': '25094444-f1ea-4bd9-b95b-5badc2f92994', 'version': 2, 'outline': [[-101.1539741, 44.0709321], [-101.1541249, 44.0709305], [-101.1541198, 44.070662], [-101.1539688, 44.0706636], [-101.1539741, 44.0709321]]},
]
import sys
from pathlib import Path
REF="100012183"; NAME="Stroppel Hotel and Hot Mineral Baths"
GERS="25094444-f1ea-4bd9-b95b-5badc2f92994"
ANG=0; EAVE=7.2; TOTAL=9.8
WALL=[0.90, 0.88, 0.82, 1]; ROOF=[0.42, 0.48, 0.52, 1]; ACCENT=[0.48, 0.30, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-101.1540469, 44.07079705)
WKB="0103000000010000000500000096fb2eb6da4959c049de944d14094640f43faf2edd4959c0fce4284014094640a12a4b19dd4959c0f488d1730b094640ae26f49fda4959c042823d810b09464096fb2eb6da4959c049de944d14094640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
# accent = faux-brick asphalt shingle (N/E); wall = light Masonite (S/W); roof-grey = glass/metal.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-6.0,-14.8),(2.8,-14.8),(2.8,9.0),(-6.0,9.0)],0,EAVE,mat="wall")  # main hotel
    s.roof_gable(-6.0,2.8,-14.8,9.0,EAVE,TOTAL,axis="v",over=0.35)
    s.prism([(2.8,-14.8),(6.1,-14.8),(6.1,0.0),(2.8,0.0)],0,3.1,mat="wall")  # 1940 east bath lean-to (Masonite)
    s.roof_shed_u(2.8,6.1,-14.8,0.0,3.9,3.1,over=0.2)
    # smaller rear additions, stepped inside merged envelope (not full-width)
    s.prism([(-4.8,9.0),(1.6,9.0),(1.6,13.4),(-4.8,13.4)],0,4.6,mat="wall")  # cross-gabled rear
    s.roof_gable(-4.8,1.6,9.0,13.4,4.6,6.3,axis="u",over=0.3)
    s.prism([(-4.8,13.4),(0.4,13.4),(0.4,14.8),(-4.8,14.8)],0,3.1,mat="wall")  # shed rear
    s.roof_shed_v(-4.8,0.4,13.4,14.8,3.6,3.1,over=0.2)
    # faux-brick N/E cladding overlays; S/W stay light Masonite
    s.seg((2.8,-14.8),(2.8,9.0),3.1,EAVE,"accent",off=0.03)   # east main above lean-to
    s.seg((2.8,0.0),(2.8,9.0),0,3.1,"accent",off=0.03)        # east main north of lean-to
    s.seg((2.8,9.0),(-6.0,9.0),0,EAVE,"accent",off=0.03)      # north main (behind rear addn partly)
    s.seg((1.6,9.0),(1.6,13.4),0,4.6,"accent",off=0.03)       # rear east
    s.seg((0.4,13.4),(0.4,14.8),0,3.1,"accent",off=0.03)
    s.seg((0.4,14.8),(-2.2,14.8),0,3.1,"accent",off=0.03)     # eastern north shed
    S=((2.8,-14.8),(-6.0,-14.8)); W=((-6.0,9.0),(-6.0,-14.8))
    E=((2.8,-14.8),(2.8,9.0))  # restored east wall of main block
    for t in (0.18,0.42,0.66,0.88): s.win(S,t,1.15,3.9,6.3,mat="roof")  # enclosed 2nd porch, arched-trim approx
    for t in (0.22,0.5): s.win(S,t,1.05,0.15,2.7,"door")  # recessed storefront entries
    s.win(S,0.78,1.5,0.9,2.7,mat="roof")
    s.roof_shed_v(-6.0,2.8,-15.35,-14.8,3.35,3.65,over=0.08)  # storefront pent roof
    for v in (-11,-7,-3,1,5): s.win(W,(9.0-v)/23.8,0.95,1.15,2.75,mat="roof")  # west 1st (5)
    s.win(W,(9.0-7.5)/23.8,1.3,1.15,2.75,mat="roof")  # west fixed pane
    for v in (-12,-9,-6,-3,0,3,5.5,7.5): s.win(W,(9.0-v)/23.8,0.85,4.15,5.9,mat="roof")  # west 2nd 4+4
    for v in (-12.5,-9.7,-6.9,-4.1,-1.3,1.5,4.3,7.1):  # east 2nd: 8 above lean-to
        s.win(E,(v+14.8)/23.8,0.9,4.15,5.9,mat="roof")
    for v in (1.2,3.0,4.8,6.6,8.2):  # east 1st: 5 north of lean-to
        s.win(E,(v+14.8)/23.8,0.9,1.15,2.75,mat="roof")
    for v in (-11,-7,-3): s.win(((6.1,-14.8),(6.1,0.0)),(v+14.8)/14.8,1.0,1.3,2.5,mat="roof")  # glass-block baths
    s.win(((1.6,9.0),(-4.8,9.0)),0.5,0.95,3.9,5.5,mat="roof")  # north 2nd centre (on main north, above rear roof approx)
    s.win(((0.4,14.8),(-4.8,14.8)),0.65,1.0,0.15,2.5,"door")  # rear shed door
    s.win(((-4.8,13.4),(-4.8,9.0)),0.5,0.85,1.2,2.6,mat="roof")  # rear west window
    s.dormer(-1.6,-13.2,"S",7.35,w=1.7,h=1.6,depth=1.8)  # south gabled dormer
    # hipped (not gabled) side dormers: box + hip cap
    s.box(-5.3,-3.9,3.3,4.7,7.5,8.6,"wall"); s.roof_hip(-5.3,-3.9,3.3,4.7,8.6,9.25,0.55,over=0.12)
    s.win(((-5.3,4.7),(-5.3,3.3)),0.5,0.8,7.7,8.45,mat="roof")
    s.box(0.7,2.1,-6.7,-5.3,7.5,8.6,"wall"); s.roof_hip(0.7,2.1,-6.7,-5.3,8.6,9.25,0.55,over=0.12)
    s.win(((2.1,-6.7),(2.1,-5.3)),0.5,0.8,7.7,8.45,mat="roof")
    # foundations clipped to actual volumes
    s.band(-6.0,2.8,-14.8,9.0,0,0.5,mat="trim",off=0.05)
    s.band(2.8,6.1,-14.8,0.0,0,0.5,mat="trim",off=0.05)
    s.band(-4.8,1.6,9.0,13.4,0,0.5,mat="trim",off=0.05)
    s.band(-4.8,0.4,13.4,14.8,0,0.5,mat="trim",off=0.05)
    s.box(-6.0,2.8,-15.05,-14.8,0,0.45,"trim")
    # light sign boards with dark lettering band
    s.box(-4.6,1.4,-14.95,-14.8,6.55,7.1,"trim"); s.box(-4.3,1.1,-15.01,-14.95,6.72,6.93,"accent")
    s.box(-6.15,-6.0,-14.8,-9.5,6.55,7.1,"trim"); s.box(-6.21,-6.15,-14.5,-9.8,6.72,6.93,"accent")
    s.band(-6.0,2.8,-14.8,9.0,3.55,3.75,mat="trim",off=0.05)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: 2.5-story gable-front main block (eave 7.2, ridge 9.8 m), light Masonite S/W, faux-brick N/E, south storefront/enclosed porch, east bath lean-to, smaller stepped rear cross-gable+shed, hipped side dormers, light signs. Held pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"merged","heldReason":"held pending independent re-judge after stage-5 fix; NPS PDFs not digitized, substitute state nomination used; rear addition proportions inferred inside merged rectangle; heights photo-estimated."}))
