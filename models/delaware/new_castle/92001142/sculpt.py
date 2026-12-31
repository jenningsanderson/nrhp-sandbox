#!/usr/bin/env python3
"""Springer, Charles, Tavern (4921 Lancaster Pike, Christiana Hundred).
Evidence: Two-story four-bay tavern in phases 1750-1850: c.1750 two-story two-bay log section (16x18 ft, exposed log south facade, weatherboard east endwall), 1780 two-story two-bay uncoursed fieldstone section against its west endwall (datestone 'C.S. 1780', garrett window in west gable), log section later raised to match, one-and-a-half-story stone lean-to on rear (north) wall of log section ~15 ft deep with center rear door and pedimented porch; continuous side-gable asphalt roof, molded box cornice with partial returns, chimneys at log west endwall and stone southwest corner, full-facade open porch on five square posts with shed roof, enclosed porch on east endwall, 2-over-2 windows with panelled (1st) / louvered (2nd) shutters (Sec.7 pp.1-10). Photos pp.1,3,5,7,9,11: stone west + log east facade under full porch, rear lean-to, west stone gable, east weatherboard gable over enclosed porch. Barn/springhouse ruins and mile marker contributing but separate, not modelled.
MATCH: Top candidate name 'Charles Springer Tavern', score 44.5, dist 11.8 m, 118.4 m2; second candidate (356.5 m2, score 32.5) is a merged complex including outbuildings north and was rejected. Frame u=35.4deg (NE): main u-7.06..6.89 x v-6.74..0.27 (13.95x7.0 m; stone west half, log east half), lean-to u0.06..6.82 x v0.27..3.17 behind log section (footprint depth 2.9 m vs text ~4.6 m). Full porch modelled outside footprint per text/photos. Identity confident.
Frame u at 35.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001142"; NAME="Springer, Charles, Tavern"; GERS="1d26370c-3a55-4e8c-a89d-ace9e6fcf295"
ANG=35.4; EAVE=5.6; TOTAL=9.0
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.32, 0.22, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-75.62027522222223, 39.76173563333334)
FOOTPRINTS=[
 {'gersId': '1d26370c-3a55-4e8c-a89d-ace9e6fcf295', 'version': 1, 'outline': [[-75.6203443, 39.7617006], [-75.6202963, 39.7616492], [-75.620164, 39.7617221], [-75.6202317, 39.7617947], [-75.6202461, 39.7617868], [-75.6202776, 39.7617695], [-75.6202962, 39.7617592], [-75.6202765, 39.761738], [-75.6203443, 39.7617006]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000a43094b8b3e752c0fa2bbf677fe143401c9540efb2e752c0258392b87de14340058a58c4b0e752c0fa111a1c80e1434052dc4ce0b1e752c011621d7d82e143402ebeb21cb2e752c02343d83a82e143403f9cd1a0b2e752c08ecbb8a981e143405135d5eeb2e752c0acb6515381e143408d7e349cb2e752c06b0f7ba180e14340a43094b8b3e752c0fa2bbf677fe14340",-75.62027522222223,39.76173563333334)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.06,0.05,-6.74,0.27,0,5.6)  # 1780 fieldstone section, west
    s.walls(0.05,6.89,-6.74,0.27,0,5.6)  # c.1750 log section, east (raised)
    s.roof_gable(-7.06,6.89,-6.74,0.27,5.6,8.1,axis="u",over=0.35)  # continuous side-gable roof
    s.walls(0.06,6.82,0.27,3.17,0,3.6)  # stone lean-to, rear of log section
    s.roof_shed_v(0.06,6.82,0.27,3.17,5.5,3.7,over=0.25)  # lean-to roof as rear slope extension
    s.chimney(0.05,-3.23,5.6,9.0,w=0.9)  # log west-endwall chimney at junction
    s.chimney(-6.3,-5.9,5.6,8.8,w=0.9)  # stone southwest-corner chimney

def openings(s):
    F=((-7.06,-6.74),(6.89,-6.74))
    s.win(F,0.13,0.95,1.0,2.75); s.win(F,0.38,1.1,0.15,2.7,"door")  # stone facade: window + right-bay door
    s.win(F,0.65,0.95,1.0,2.75); s.win(F,0.88,1.1,0.15,2.7,"door")  # log facade: window + door
    for t in (0.13,0.38,0.65,0.88): s.win(F,t,0.95,3.7,5.25)
    R=((0.05,0.27),(-7.06,0.27))
    s.win(R,0.25,1.05,0.15,2.65,"door"); s.win(R,0.75,0.9,1.0,2.7)  # stone rear entry + window
    for t in (0.25,0.75): s.win(R,t,0.9,3.7,5.2)
    Lr=((6.82,3.17),(0.06,3.17))
    s.win(Lr,0.5,1.05,0.15,2.6,"door")  # lean-to center rear door
    for t in (0.18,0.82): s.win(Lr,t,0.85,1.0,2.55); s.win(Lr,t,0.7,2.85,3.45)
    Wg=((-7.06,0.27),(-7.06,-6.74))
    s.win(Wg,0.5,0.95,1.0,2.75)  # west gable first-floor window
    s.win(Wg,0.5,0.6,6.7,7.5)  # original four-light garrett window
    Eg=((6.89,-6.74),(6.89,0.27))
    s.win(Eg,0.5,2.6,0.9,2.6)  # enclosed east porch glazing
    s.win(Eg,0.5,0.75,6.6,7.5)  # east gable attic window

def refine(s):
    # exposed horizontal log courses, south facade of log section only (text)
    h=0.35
    while h<5.5:
        s.box(0.05,6.89,-6.79,-6.73,h,h+0.13,mat='accent'); h+=0.45
    s.seg((6.89,-6.74),(6.89,0.27),2.9,5.6,mat='trim',off=0.04)  # weatherboard east endwall above porch
    s.box(-7.16,-7.04,-3.55,-2.92,7.65,8.15,mat='trim')  # 1780 datestone, west gable
    s.band(-7.06,6.89,-6.74,0.27,5.32,5.6,mat='trim',off=0.12)  # molded box cornice
    # full-facade open porch on five square posts (outside footprint)
    s.box(-7.06,6.89,-8.7,-6.74,0,0.35,mat='trim')
    s.roof_shed_v(-7.06,6.89,-8.7,-6.74,3.0,3.75,over=0.2)
    for u in (-6.7,-3.4,-0.05,3.4,6.55): s.column(u,-8.45,0.35,3.0,0.11)
    # pedimented porch at lean-to rear door
    s.roof_gable(2.55,4.35,3.17,4.15,2.85,3.45,axis="v",over=0.1)
    s.column(2.75,4.0,0,2.85,0.08); s.column(4.15,4.0,0,2.85,0.08)
    s.steps(((6.82,3.17),(0.06,3.17)),0.5,w=1.6,top=0.4,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6 m, ridge 8.1 m, chimney tops 9.0 m from Photos pp.1-11 proportions; no Overture height. Lean-to rear wall 3.6 m (one-and-a-half story).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
