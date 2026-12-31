#!/usr/bin/env python3
"""Plainfield Town Hall (85001200), NH 12A, Plainfield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). One-story clapboard, broad gable front facing west, set back ~20ft from Route 12A; original 3-bay sides + 1916 rear stage addition (2 bays, same height) + rear shed; slate gable roof, asphalt shed; facade windowless projecting gable, central 6-panel door + 6-light transom + plaque, half-size 20-light fixed sash each side, small 6/6 above-left, boxed cornice; south 3 tall 20/20 + side door, stage 2x15/15; north 5 windows (3x20/20 + 2x15/15); rear shed 2x15/15; brick chimneys near front ridge both slopes + tall shed chimney. Photo 1 viewed.
MATCH: confident by name convergence: exact name 'Plainfield Town Hall', 64.4m (NRHP point offset toward road), 346.6m2, 14.2x24.5m long rectangle matching original+1916 stage+shed sections set back from NH 12A. Rejected nearer 32.2m/91m2 fragment and named churches 204m+. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.2m at 67.0deg, v depth 24.5m (see build() for front side).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001200"; NAME='Plainfield Town Hall'; GERS="4721ae7d-ad00-4b64-bdb7-28acef0d1821"
ANG=67.0; EAVE=4.4; TOTAL=9.2; W=14.2; D=24.5
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="clapboard"  # brick (chimneys); glazing uses roof mat
ANCHOR=(-72.3551128,43.5355333)
FOOTPRINTS=[
 {'gersId': '4721ae7d-ad00-4b64-bdb7-28acef0d1821', 'version': 2, 'outline': [[-72.3549385, 43.5355489], [-72.3552173, 43.5356357], [-72.3552871, 43.5355177], [-72.3550083, 43.5354309], [-72.3549385, 43.5355489]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d865f84fb71652c05374c9dd8cc445404d9e57e1bb1652c0f808ebb58fc4454034cc1a06bd1652c0eef60fd88bc44540bf93bb74b81652c04962eeff88c44540d865f84fb71652c05374c9dd8cc44540",-72.3551128,43.5355333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.1,7.1,-4.0,12.25,0,EAVE)  # original + stage, gable front +v (west)
    s.roof_gable(-7.1,7.1,-4.0,12.25,EAVE,8.8,axis='v',over=0.35)  # stage6: steeper broad gable (stage-5 lowering read bulky/shallow); 14.2m exact-name width retained
    s.walls(-2.7,2.7,12.25,12.95,0,EAVE)  # windowless projecting front gable bay
    s.roof_gable(-2.7,2.7,12.1,12.95,EAVE,6.7,axis='v',over=0.22)
    s.walls(-6.2,6.2,-12.25,-4.0,0,3.4)  # rear shed section
    s.roof_shed_v(-6.2,6.2,-12.25,-4.0,3.1,4.3,over=0.3)
    F=((7.1,12.25),(-7.1,12.25)); S=((7.1,12.25),(7.1,-4.0)); N=((-7.1,-4.0),(-7.1,12.25)); Bk=((-6.2,-12.25),(6.2,-12.25))
    PF=((2.7,12.95),(-2.7,12.95))
    s.win(PF,0.5,1.15,0.25,2.75,'door','roof'); s.win(PF,0.5,1.15,2.8,3.2,'rect','roof')  # door+6-light transom on projection
    for u in (-4.6,4.6): s.win(F,(7.1-u)/14.2,1.15,1.4,2.85,'rect','roof')  # half-size 20-light fixed sash
    s.win(PF,0.32,0.75,4.75,5.75,'rect','roof')  # small 6/6 above-left in projecting gable
    for v in (9.5,6.0,2.5):  # south original tall 20/20
        s.win(S,(12.25-v)/16.25,0.95,1.05,3.65,'rect','roof'); s.win(N,(v+4.0)/16.25,0.95,1.05,3.65,'rect','roof')
    for v in (-1.2,-3.2):
        s.win(S,(12.25-v)/16.25,0.9,1.2,3.4,'rect','roof'); s.win(N,(v+4.0)/16.25,0.9,1.2,3.4,'rect','roof')
    s.win(S,(12.25-0.4)/16.25,0.95,0.3,2.6,'door','roof')  # south side entrance
    for t in (0.35,0.65): s.win(Bk,t,0.95,1.1,2.85,'rect','roof')
    s.box(-1.0,1.0,12.95,13.1,3.35,4.05,mat='trim')  # Town Hall plaque on projection (lettering not modelled)
    s.band(-7.1,7.1,-4.0,12.25,4.08,4.4,mat='trim',off=0.1)  # boxed cornice
    s.band(-2.7,2.7,12.25,12.95,4.08,4.4,mat='trim',off=0.08)
    s.chimney(-1.6,10.6,7.4,9.2,0.7,mat='accent'); s.chimney(1.6,10.6,7.4,9.2,0.7,mat='accent')  # brick, both front-ridge slopes
    s.chimney(1.8,-9.5,3.6,5.9,0.7,mat='accent')
    for u in (-7.1,7.1): s.box(u-0.14,u+0.14,12.1,12.4,0,EAVE,mat='trim')  # stage6: front corner boards break up wide facade
    s.steps(PF,0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 8.8m (chimney total 9.2m) from one-story hall + broad gable in Photo 1; exact-name footprint width 14.2m retained.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
