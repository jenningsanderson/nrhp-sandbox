#!/usr/bin/env python3
"""Fremont Meeting House (93000461), 464 Main St., Fremont.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-rockingham-10).
1800 twin-porch meeting house, 2-story frame gable, main 46ft6 x 36ft8, broad south facade central double door Greek Revival entablature, 2 windows each side 12/12, 5 gallery windows 12/8, east/west stair porches project ~11ft, 9ft5 deep, low half-hip roofs, south porch doors, end windows, attic 9/6, rear 4 windows/level, clapboard, asphalt, granite underpinning, brick chimney c.1840 behind ridge centre. Photo 1 south/east viewed.
MATCH (confident): Top candidate score 36.2, dist 3.8m, 213.0m2; footprint 22.2x13.3m in frame vs documented main 46.5x36.7ft plus 11ft twin porches each end. Hearse house (1849) not in footprint, flagged not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -30deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000461"; NAME="Fremont Meeting House"; GERS="7ed22f88-bdd7-4dfd-a82a-00a1e3243b31"
ANG=-30; EAVE=6.6; TOTAL=10.0
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.2, 0.2, 0.22, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.12812579230769,42.98318470769231)
FOOTPRINTS=[
 {'gersId': '7ed22f88-bdd7-4dfd-a82a-00a1e3243b31', 'version': 2, 'outline': [[-71.1280661, 42.9831405], [-71.1280285, 42.9831222], [-71.1280035, 42.9831498], [-71.1280342, 42.9831647], [-71.1280059, 42.9831959], [-71.1281638, 42.9832726], [-71.1281963, 42.9832368], [-71.1282327, 42.9832545], [-71.1282585, 42.983226], [-71.1282275, 42.9832109], [-71.1282543, 42.9831814], [-71.1280979, 42.9831054], [-71.1280661, 42.9831405]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007bce273c32c851c0c16f438cd77d45402e1d739e31c851c05c7cc0f2d67d45408291973531c851c0d30847dad77d454040715bb631c851c0748a4457d87d45407c8ca83f31c851c0d807fe5cd97d4540fd61f0d533c851c0c50666e0db7d4540f7fd405e34c851c0a21c16b4da7d4540c731edf634c851c08a929048db7d4540c7bb236335c851c0d8497d59da7d4540a9bc1de134c851c00e49d2dad97d45409104865135c851c08b845be3d87d4540eccb88c132c851c0b0c2d265d67d45407bce273c32c851c0c16f438cd77d4540",-71.12812579230769,42.98318470769231)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.1,7.1,-5.6,5.6,0,EAVE); s.roof_gable(-7.1,7.1,-5.6,5.6,EAVE,TOTAL,axis='u',over=0.35)
    for a,b in ((-10.5,-7.1),(7.1,10.5)):
        s.walls(a,b,-1.45,1.45,0,4.6); s.roof_hip(a,b,-1.45,1.45,4.6,5.7,1.1,over=0.3)  # twin stair porches, half-hip
    s.chimney(0,0.8,8.5,11.0,w=0.8,mat='accent')

    F=((-7.1,-5.6),(7.1,-5.6)); Bk=((7.1,5.6),(-7.1,5.6))
    for u in (-5.7,-2.85,2.85,5.7): s.win(F,(u+7.1)/14.2,1.0,1.1,3.6)
    for u in (-5.7,-2.85,0,2.85,5.7): s.win(F,(u+7.1)/14.2,1.0,4.1,6.25)
    s.win(F,0.5,1.7,0.25,3.3,'door')
    for u in (-5.3,-1.8,1.8,5.3):
        s.win(Bk,(7.1-u)/14.2,1.0,1.1,3.6); s.win(Bk,(7.1-u)/14.2,1.0,4.1,6.25)
    for a,b in ((-10.5,-7.1),(7.1,10.5)):
        s.win(((a,-1.45),(b,-1.45)),0.5,1.05,0.25,2.9,'door')
        s.win(((b if b>0 else a,-1.45),(b if b>0 else a,1.45)),0.5,0.95,1.6,3.9)
    for u in (-7.1,7.1):
        seg=((u,-5.6),(u,5.6))
        for t in (0.14,0.86): s.win(seg,t,0.95,1.1,3.6); s.win(seg,t,0.95,4.1,6.25)
        s.win(seg,0.5,0.85,7.4,8.9)  # attic, above porch roof

    s.band(-7.1,7.1,-5.6,5.6,0,0.5,mat='trim',off=0.08)  # granite underpinning
    s.band(-7.1,7.1,-5.6,5.6,6.3,6.65,mat='trim',off=0.12)
    s.box(-1.25,1.25,-6.05,-5.6,3.35,3.75,mat='trim')  # door entablature
    s.box(-1.2,-0.95,-5.85,-5.6,0.25,3.35,mat='trim'); s.box(0.95,1.2,-5.85,-5.6,0.25,3.35,mat='trim')
    s.steps(((-7.1,-5.6),(7.1,-5.6)),0.5,w=2.2,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.0m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
