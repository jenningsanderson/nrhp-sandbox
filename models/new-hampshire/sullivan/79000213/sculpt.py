#!/usr/bin/env python3
"""Dexter, David, House (79000213), Dexter Heights, Claremont.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. Rectangular 2.5-story Federal house, symmetrical south facade two windows either side of central entry, five second-story windows, east/west ends four windows first/second story plus three attic windows under roof slope, asphalt-tile roof with two south dormers and one rear dormer, granite-faced brick foundation, elaborate central doorway with pilasters/entablature/triglyph frieze/dentils, narrower similar east entrance, original 12/12 sash, narrow clapboards, two chimneys; moved 1975 to hilltop Dexter/Lincoln Heights, rear ell removed. Photos (south+east, south+west) viewed.
MATCH: REJECTED nearest aa1ab7fa (28.8m,32.5m2,5.4x6.0m) as shed-sized, cannot be the 5-bay 2.5-story house. REASSIGNED to 65fdd198 (38.4m,140.4m2,15.1x9.4m): only house-sized candidate, long axis E-W matching south facade/east-west ends in nomination. identity_held assumptive (25-50m, convergence on size/orientation).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 2deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000213"; NAME="Dexter, David, House"; GERS="65fdd198-dac3-4609-8815-398d80a8f6e3"
ANG=2; EAVE=6.8; TOTAL=9.8
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.55, 0.5, 0.45, 1]; TEXTURE="clapboard"
ANCHOR=(-72.336715225,43.376987975)
FOOTPRINTS=[
 {'gersId': '65fdd198-dac3-4609-8815-398d80a8f6e3', 'version': 4, 'outline': [[-72.3366237, 43.3770321], [-72.3368099, 43.3770285], [-72.3368068, 43.3769438], [-72.3366205, 43.3769475], [-72.3366237, 43.3770321]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bfa3213e8b1552c067857d9642b04540055e1c4b8e1552c079944a7842b0454082c41b3e8e1552c009b7c6b13fb0454071aab5308b1552c08c67d0d03fb04540bfa3213e8b1552c067857d9642b04540",-72.336715225,43.376987975)
T,_th=uv_transform(ANG)
W=15.1; D=9.4
F=((-W/2,-D/2),(W/2,-D/2)); Bk=((W/2,D/2),(-W/2,D/2)); Lf=((-W/2,D/2),(-W/2,-D/2)); Rt=((W/2,-D/2),(W/2,D/2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W/2,W/2,-D/2,D/2,0,EAVE)
    s.roof_gable(-W/2,W/2,-D/2,D/2,EAVE,9.8,axis='u',over=0.35)
    for u in (-6,-3,3,6): s.win(F,(u+W/2)/W,1.05,1.0,3.2)
    for u in (-6,-3,0,3,6): s.win(F,(u+W/2)/W,1.05,4.0,6.2)
    s.win(F,0.5,1.35,0.25,3.3,'door')
    for seg in (Lf,Rt):
     for t in (0.28,0.72): s.win(seg,t,1.0,1.0,3.2); s.win(seg,t,1.0,4.0,6.2)
     for t in (0.22,0.5,0.78): s.win(seg,t,0.72,7.15,8.55)
    s.dormer(-3.6,-D/2+0.9,'S',7.05,w=1.15,h=1.55,depth=1.5)
    s.dormer(3.6,-D/2+0.9,'S',7.05,w=1.15,h=1.55,depth=1.5)
    s.dormer(0,D/2-0.9,'N',7.05,w=1.15,h=1.55,depth=1.5)
    for u in (-5.2,-1.8,1.8,5.2): s.win(Bk,(W/2-u)/W,1.0,1.1,3.2); s.win(Bk,(W/2-u)/W,1.0,4.0,6.2)
    s.band(-W/2,W/2,-D/2,D/2,0,0.65,mat='accent',off=0.07)
    s.band(-W/2,W/2,-D/2,D/2,6.35,6.8,mat='trim',off=0.1)
    s.box(-1.15,1.15,-D/2-0.28,-D/2,3.3,3.85,mat='trim')  # doorway entablature
    s.box(-1.0,-0.72,-D/2-0.2,-D/2,0.25,3.3,mat='trim'); s.box(0.72,1.0,-D/2-0.2,-D/2,0.25,3.3,mat='trim')
    s.chimney(-4.6,0,8.9,10.7,0.85); s.chimney(4.6,0,8.9,10.7,0.85)
    s.steps(F,0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/ridge 9.8m from 2.5-story 5-bay form and photo proportions; chimneys to 10.7m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
