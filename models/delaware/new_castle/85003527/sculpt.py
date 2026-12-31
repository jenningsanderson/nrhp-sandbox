#!/usr/bin/env python3
"""Okolona (Rt. 429, Middletown).
Evidence: Text Sec.7 + Photos 1,3,5,7 viewed (5,7 are the excluded gambrel barn, not modelled). 'imposing three-story Italianate farm mansion of frame construction resting on a rubble stone foundation... center-passage plan with an original rear service ell... plain milled weatherboard... applied pilasters at the corners... four-over-four sash... central second-story window emphasized with sidelights and full pedimented entablature... third-story rooms under the low hipped roof illuminated by two-light windows piercing the frieze between Italianate consoles... open tetra-style porch or veranda' over central three bays. Photo 3: white 5-bay front, dark shutters, bracketed frieze; Photo 1: rear ell slightly lower, blank end wall with small 1-story gable appendage.
MATCH: Top candidate chosen: score 120.0, dist 0.0 m, area 253.1 m2, point-in-footprint, polygon-overlap 1.00. Similar nearby candidates (259.6 m2 at 11.5 m, 276.2 m2 at 22.4 m) rejected as the excluded agricultural buildings (gambrel barn Photos 5,7); footprint's two offset cubes read as main block + rear service ell. Identity confident.
Frame u at -15.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Front assigned to south face of east cube from Photo 1 blank end wall + Photo 3 bay spacing; ell openings inferred; appendage use unknown."""
import math, sys
from pathlib import Path
REF="85003527"; NAME="Okolona"; GERS="d80c5228-1510-4601-b896-f73020eda17e"
ANG=-15.6; EAVE=9.2; TOTAL=11.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.16, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-75.6305232875, 39.4764004)
FOOTPRINTS=[
 {'gersId': 'd80c5228-1510-4601-b896-f73020eda17e', 'version': 1, 'outline': [[-75.6305072, 39.476444], [-75.6306358, 39.476472], [-75.6306707, 39.4763766], [-75.6305375, 39.4763476], [-75.6305352, 39.4763541], [-75.6304162, 39.4763282], [-75.6303801, 39.4764269], [-75.6305036, 39.4764538], [-75.6305072, 39.476444]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000001ff9de3a5ae852c00e30f31dfcbc4340f42b42565ce852c0d8bad408fdbc4340e8c2a3e85ce852c033ca8ee8f9bc4340b459f5b95ae852c098c349f5f8bc434084be4fb05ae852c06368d02bf9bc4340977730bd58e852c0ce948c52f8bc43402663c62558e852c0a337818efbbc4340a880c52b5ae852c008872870fcbc43401ff9de3a5ae852c00e30f31dfcbc4340",-75.6305232875,39.4764004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-11.6,11.2,-6.0,6.2,0,0.45,mat='trim')  # rubble stone foundation plinth
    s.walls(0.0,11.1,-5.2,6.1,0,9.2)  # main block
    s.roof_hip(0.0,11.1,-5.2,6.1,9.2,11.0,inset=3.4,over=0.55)  # low hipped roof
    s.walls(-11.5,0.4,-5.9,5.0,0,8.6)  # rear service ell
    s.roof_hip(-11.5,0.4,-5.9,5.0,8.6,10.2,inset=3.2,over=0.5)
    s.walls(11.1,12.4,-1.2,2.0,0,2.5)  # small end appendage, Photo 1
    s.roof_gable(11.1,12.4,-1.2,2.0,2.5,3.4,axis="u",over=0.18)
def openings(s):
    for u in (1.6,3.7,7.8,9.9):  # main south front, outer bays
        s.win(((u-0.55,-5.2),(u+0.55,-5.2)),0.5,1.05,0.9,3.6)
        s.win(((u-0.55,-5.2),(u+0.55,-5.2)),0.5,1.05,4.9,7.4)
    s.win(((4.9,-5.2),(6.6,-5.2)),0.5,1.5,4.9,7.5)  # pedimented center window w/ sidelights
    s.win(((5.0,-5.2),(6.5,-5.2)),0.5,1.35,0.15,3.5,"door")  # main entry
    for u in (1.6,3.7,5.75,7.8,9.9):  # frieze two-light windows
        s.win(((u-0.45,-5.2),(u+0.45,-5.2)),0.5,0.85,8.05,8.75)
    for u in (-9.5,-6.0,-2.5):  # ell south
        s.win(((u-0.5,-5.9),(u+0.5,-5.9)),0.5,0.95,1.0,3.4); s.win(((u-0.5,-5.9),(u+0.5,-5.9)),0.5,0.95,4.8,7.1)
    for u in (-9.0,-5.5,-2.0,3.0,6.0,9.0):  # north rear
        v=5.0 if u<0 else 6.1
        s.win(((u+0.5,v),(u-0.5,v)),0.5,0.95,1.0,3.4); s.win(((u+0.5,v),(u-0.5,v)),0.5,0.95,4.8,7.1)
    s.win(((12.4,0.0),(12.4,0.9)),0.5,0.8,0.9,2.1)  # appendage window
    s.win(((-11.5,2.5),(-11.5,-1.5)),0.5,0.95,4.8,7.1)
def refine(s):
    s.band(0.0,11.1,-5.2,6.1,7.85,9.2,mat='trim',off=0.10)  # bracketed frieze band
    s.band(-11.5,0.4,-5.9,5.0,7.5,8.6,mat='trim',off=0.08)
    s.brackets(((0.2,-5.35),(10.9,-5.35)),7.9,n=14)  # Italianate consoles
    for u,v in ((0.15,-5.05),(10.95,-5.05),(0.15,5.95),(10.95,5.95)):  # corner pilasters
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,7.85,mat='trim')
    # tetra-style porch over central three bays
    s.box(2.4,9.1,-7.6,-5.1,0,0.35,mat='trim')
    for u in (2.8,4.8,6.7,8.7): s.column(u,-7.3,0.35,3.85,0.14)
    s.roof_hip(2.4,9.1,-7.6,-5.1,3.85,4.55,inset=1.1,over=0.25)
    s.steps(((5.0,-7.6),(6.5,-7.6)),0.5,w=2.0,top=0.35,n=2)
    # side porch at west end of main block (Photo 3 left edge)
    for v in (-6.9,-5.6): s.column(-0.9,v,0.3,3.5,0.11)
    s.roof_hip(-1.4,0.2,-7.3,-5.2,3.5,4.1,inset=0.7,over=0.2)
    s.chimney(8.6,2.2,9.6,11.4,w=0.9); s.chimney(-6.0,0.5,9.0,10.7,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 9.2/hip ridge 11.0 m, ell eave 8.6 m from Photos 1,3 proportions (two full stories + frieze third story under low hip); no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
