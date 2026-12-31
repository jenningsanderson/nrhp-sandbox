#!/usr/bin/env python3
"""Trinity Church (78000419), W of Cornish Mills on NH 12-A, Cornish Mills.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. 1808 wood New England village church, originally 36x44ft with two porches and belfry with steeple, weathered clapboards, small-paned windows, king-post trusses; one porch removed, semicircular chancel added then removed. Photos viewed: west front elevation from NH 12A with tall square projecting tower/porch, door centre, three stacked small-paned tower windows, shuttered windows flanking at two levels; interior arched side windows.
MATCH: REJECTED top 1db2627e 'Cornish Auto Center' (70.3m) by name/use. REASSIGNED to d3d696d6 (46.6m,226m2): published address 833 Route 12A and exact location 43.466625,-72.385102 coincide with this footprint centroid; width 12.2m matches 36ft, ML length 18.5m overreaches 44ft body (modelled 13.4m body + west tower inside outline). identity_held assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000419"; NAME="Trinity Church"; GERS="d3d696d6-687f-4d15-8500-d115d465cea8"
ANG=0; EAVE=6.0; TOTAL=11.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.385102975,43.4666141)
FOOTPRINTS=[
 {'gersId': 'd3d696d6-687f-4d15-8500-d115d465cea8', 'version': 4, 'outline': [[-72.384985, 43.4666657], [-72.385214, 43.4666732], [-72.385221, 43.4665625], [-72.3849919, 43.466555], [-72.384985, 43.4666657]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d61c2098a31852c01dd59fb3bbbb454087fd9e58a71852c0b8f589f2bbbb4540e02efb75a71852c01f85eb51b8bb454065ee10b5a31852c084640113b8bb4540d61c2098a31852c01dd59fb3bbbb4540",-72.385102975,43.4666141)
T,_th=uv_transform(ANG)
W=13.4; D=11.0
F=((-9.2,-D/2),(-9.2,D/2)); Lf=((-9.2,-D/2),(4.2,-D/2)); Rt=((4.2,D/2),(-9.2,D/2)); Bk=((4.2,D/2),(4.2,-D/2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.2,4.2,-D/2,D/2,0,EAVE)
    s.roof_gable(-9.2,4.2,-D/2,D/2,EAVE,8.9,axis='u',over=0.3)
    s.walls(-9.4,-5.9,-1.4,1.4,0,11.2)  # stage5: slim projecting west tower/porch per photo
    s.box(-9.7,-5.6,-1.65,1.65,11.2,11.8,mat='trim')  # flat tower cap in photo (steeple gone)
    s.win(((-9.4,-1.4),(-9.4,1.4)),0.5,1.15,0.2,2.7,'door')
    for h0,h1 in ((3.4,5.2),(6.2,8.0),(9.0,10.8)): s.win(((-9.4,-1.4),(-9.4,1.4)),0.5,0.85,h0,h1)
    for seg in (Lf,Rt):
     for t in (0.2,0.42,0.64,0.86): s.win(seg,t,1.0,1.6,4.6,'arch')
    for v in (-3.8,3.8):
     s.win(F,(v+D/2)/D,1.0,1.2,3.0); s.win(F,(v+D/2)/D,1.0,3.8,5.6)
    s.band(-9.2,4.2,-D/2,D/2,5.62,6.0,mat='trim',off=0.09)
    for v in (-3.8,3.8):  # stage5: shutters flush on main front wall (u=-9.2), both levels, not floating beside tower
     for h0,h1 in ((1.2,3.0),(3.8,5.6)):
        s.box(-9.3,-9.18,v-0.85,v-0.58,h0,h1,mat='accent'); s.box(-9.3,-9.18,v+0.58,v+0.85,h0,h1,mat='accent')
    s.steps(((-9.4,-1.4),(-9.4,1.4)),0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/ridge 8.9m/tower cap 11.8m from 36x44ft body and west-front photo proportions.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
