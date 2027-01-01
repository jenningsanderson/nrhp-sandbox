#!/usr/bin/env python3
"""Perry Armory (88001362), Delaware and Fourteenth Sts., Perry.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1936 Perry Armory rectangular 210x120 ft rusticated/cut multicolor native stone random coursed ashlar, arched roof over central drill floor, flat wings, parapets all segments, nine garage doors east side plus two entries in stone piers, pilasters/vertical insets/stepped cornices, elongated fixed metal windows stone lintels/concrete sills. Photos garages/front viewed.
MATCH: score90 point-in area2178m2 59.1x37.6 fits 210x120ft; margin large. Front modelled +v (east garages). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 36.6m at 90deg, v depth 59m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001362"; NAME="Perry Armory"; GERS="1019d5a8-b6d8-4a2a-88af-5f9784f03db2"
ANG=90; EAVE=5.6; TOTAL=8.8; W=36.6; D=59; OU=0; OV=0
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-97.29954552,36.2872166)
FOOTPRINTS=[{'gersId': '1019d5a8-b6d8-4a2a-88af-5f9784f03db2', 'version': 2, 'outline': [[-97.2993351, 36.2874841], [-97.2997539, 36.2874759], [-97.2997539, 36.2869516], [-97.2993392, 36.2869548], [-97.2993351, 36.2874841]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000df42684e285358c05ccf6b47cc2442404d56fb2a2f5358c0af71a202cc2442404d56fb2a2f5358c077c47cd4ba2442404b9a9a5f285358c011b754efba244240df42684e285358c05ccf6b47cc244240",-97.29954552,36.2872166)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.35,mat='roof')
    s.walls(OU-11,OU+11,V0+2,V1-2,EAVE,6.9)
    for _i,_h in enumerate((7.15,7.95,8.5,8.8,8.5,7.95,7.15)): s.box(OU-11+_i*3.15,OU-7.8+_i*3.15,V0+1.7,V1-1.7,6.85,_h,mat='roof')
    # Stage 2: openings/features
    for i in range(9):
     t=0.07+i*0.1075; s.win(F,t,3.55,0.1,4.05,'door')
    for t in (.12,.3,.5,.7,.88): s.win(Bk,t,1.45,1.55,5.25)
    for t in (.2,.4,.6,.8): s.win(Lf,t,1.4,1.55,5.2); s.win(Rt,t,1.4,1.55,5.2)
    # Stage 3: materials/refinement
    for i in range(10):
     u=U0+1+i*(W-2)/9; s.box(u-0.72,u+0.72,V1-0.08,V1+0.68,0,6.6,mat='wall')
    s.band(U0,U1,V0,V1,5.15,5.6,mat='trim',off=0.1)
    # Stage 5 fix: segmented arched drill-floor roof replacing gable/flat
    # slab (above), nine taller east garage doors, stronger pilasters,
    # elongated windows, stepped cornice bands.
    s.band(U0,U1,V0,V1,5.55,5.95,mat='accent',off=0.2)
    s.band(U0,U1,V0,V1,4.25,4.55,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.8m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
