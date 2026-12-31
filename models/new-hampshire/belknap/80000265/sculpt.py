#!/usr/bin/env python3
"""House by the Side of the Road (80000265), 61 School St., Tilton, NH.
Evidence: Text + Photos viewed: c.1783 late-18th-c. New England cape, 1.5-story 5-bay center-hall, clapboard, Greek Revival center door rectangular sidelights, 6/6 sash, gable roof one interior chimney corbel cap, rear ell from kitchen. Photo: facade 2 windows-door-2 windows, steep roof, gable-end window, ell behind east end with door/windows.
MATCH: Assumptive nearest: 781f8490 score24.3 dist15.7m area140.7m2 only candidate <=25m (others >230m, school etc rejected); irregular outline = cape + rear ell merged. identity_held.
Frame: u at 20 deg from east, explicit dimensions rooted in Overture footprint
781f8490-01c0-4906-9f48-e9ddede99621 v2 area 140.7 m2 score 24.3 dist 15.7 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="80000265"; NAME="House by the Side of the Road"; GERS="781f8490-01c0-4906-9f48-e9ddede99621"
ANG=20; EAVE=3.5; TOTAL=6.3
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.55, 0.28, 0.2, 1]; TEXTURE="clapboard"  # brick chimney/door; glass uses roof mat
ANCHOR=(-71.589599817,43.447731717)
FOOTPRINTS=[{'gersId': '781f8490-01c0-4906-9f48-e9ddede99621', 'version': 2, 'outline': [[-71.5895613, 43.4478216], [-71.5896861, 43.4478005], [-71.5896548, 43.4477031], [-71.589597, 43.4477129], [-71.5895833, 43.4476704], [-71.5895164, 43.4476818], [-71.5895613, 43.4478216]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002f9f515fbbe551c0a038db3752b94540f899c46abde551c0f450db8651b945407c7b7ce7bce551c0ae68ce554eb9454076340ef5bbe551c0a8bf03a84eb9454023f197bbbbe551c091b17f434db94540299dfea2bae551c0d80121a34db945402f9f515fbbe551c0a038db3752b94540",-71.589599817,43.447731717)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.3,6.3,-1.5,6.0,0,3.5)
    s.roof_gable(-5.3,6.3,-1.5,6.0,3.5,6.3,axis='u',over=0.28)
    s.walls(0.5,6.3,6.0,9.5,0,2.9)
    s.roof_gable(0.5,6.3,6.0,9.5,2.9,5.0,axis='v',over=0.22)
    # Openings/features
    for u in (-3.9,-1.6,2.6,4.9): s.win(((-5.3,-1.5),(6.3,-1.5)),(u+5.3)/11.6,0.9,0.95,2.65,mat='roof')
    s.win(((-5.3,-1.5),(6.3,-1.5)),(0.5+5.3)/11.6,1.35,0.15,2.75,'door')
    for v in (0.5,3.5): s.win(((6.3,-1.5),(6.3,6.0)),(v+1.5)/7.5,0.9,0.95,2.65,mat='roof')
    s.win(((6.3,-1.5),(6.3,6.0)),0.5,0.8,4.1,5.4,mat='roof')
    for v in (0.5,3.5): s.win(((-5.3,6.0),(-5.3,-1.5)),(6.0-v)/7.5,0.9,0.95,2.65,mat='roof')
    s.win(((0.5,9.5),(6.3,9.5)),0.35,0.95,0.15,2.4,'door')
    s.win(((0.5,9.5),(6.3,9.5)),0.75,0.85,0.95,2.4,mat='roof')
    # stage5: Greek Revival door surround with rectangular sidelights
    for u in (-0.55,1.55):
        s.win(((-5.3,-1.5),(6.3,-1.5)),(u+5.3)/11.6,0.38,0.85,2.6,mat='roof')
    for u in (-1.0,2.0): s.box(u-0.15,u+0.15,-1.72,-1.5,0.15,3.0,mat='trim')  # pilasters
    s.box(-1.25,2.25,-1.75,-1.5,3.0,3.32,mat='trim')  # entablature over door
    for u in (-5.3,6.3): s.box(u-0.16,u+0.16,-1.66,-1.5,0.5,3.2,mat='trim')  # corner pilasters
    # Materials/refinement: brick interior chimney with corbel cap
    s.chimney(2.8,2.2,5.2,7.2,w=0.95,mat='accent')
    s.box(2.2,3.4,1.6,2.8,6.75,7.05,mat='accent')  # corbel course
    s.band(-5.3,6.3,-1.5,6.0,0,0.5,mat='trim',off=0.05)  # granite foundation
    s.band(0.5,6.3,6.0,9.5,0,0.45,mat='trim',off=0.05)
    s.band(-5.3,6.3,-1.5,6.0,3.2,3.5,mat='trim',off=0.07)  # cornice/frieze
    s.steps(((-5.3,-1.5),(6.3,-1.5)),(0.5+5.3)/11.6,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.3m from nomination form/photo proportion (Overture height 4.45568323135376 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
