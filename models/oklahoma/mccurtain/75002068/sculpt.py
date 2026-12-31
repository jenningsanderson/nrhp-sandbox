#!/usr/bin/env python3
"""Gardner, Jefferson, House (75002068), 3 mi. W of Eagletown off U.S. 70, Eagletown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1880s two-story frame Jefferson Gardner house, blunt T-plan 38x47 ft with porches/balconies, 9-10 high-ceiling rooms, two original sandstone chimneys/five fireplaces, wood lapsiding. Photos: south front full-width one-story porch with railing, central cross-gable, arched upper windows, hip/gable roof.
MATCH: score35.4 dist4.6m area146m2 footprint 17.1x14.6 incl porches fits nomination; margin over 339m2 neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.3m at 180deg, v depth 11.6m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75002068"; NAME="Gardner, Jefferson, House"; GERS="1ded615d-f5d5-431c-8802-5fb64d02c1a0"
ANG=180; EAVE=6.4; TOTAL=9.0; W=14.3; D=11.6; OU=0; OV=0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-94.62373797,34.04630582)
FOOTPRINTS=[{'gersId': '1ded615d-f5d5-431c-8802-5fb64d02c1a0', 'version': 2, 'outline': [[-94.6237501, 34.0463707], [-94.6237579, 34.0463446], [-94.623806, 34.0463541], [-94.6238208, 34.0463005], [-94.6237712, 34.0462907], [-94.6237913, 34.0462235], [-94.6237343, 34.0462104], [-94.6237132, 34.0462813], [-94.6236672, 34.0462738], [-94.6236538, 34.0463263], [-94.6236984, 34.0463335], [-94.6236914, 34.0463605], [-94.6237501, 34.0463707]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001c188a85eba757c00eff9f79ef054140c94741a6eba757c050acae9eee0541401c430070eca757c08cc45feeee05414022a413aeeca757c0eca4be2ced054140f20b0adeeba757c0f24d89daec054140e0415832eca757c04167d2a6ea0541402ef94443eba757c0175eee38ea0541405805c5eaeaa757c04bf5ae8bec054140a0e5d429eaa757c0b1d4c44cec054140acc1a0f1e9a757c0ebb82b05ee05414052a4b1aceaa757c0c89a9141ee054140f972558feaa757c0c1a90f24ef0541401c188a85eba757c00eff9f79ef054140",-94.62373797,34.04630582)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+1,U1-1,V0,V1-1.8,0,EAVE); s.roof_hip(U0+1,U1-1,V0,V1-1.8,EAVE,8.6,3.2,over=0.4)
    s.walls(OU-3.2,OU+3.2,V0+2,V1-1.8,0,EAVE); s.roof_gable(OU-3.2,OU+3.2,V0+2,V1-1.8,EAVE,9.0,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,.5,1.3,0.3,2.9,'door')
    for t in (.16,.34,.66,.84): s.win(F,t,1.0,1.1,3.0); s.win(F,t,1.0,4.0,5.9,'arch')
    for t in (.25,.55,.85):
     s.win(Lf,t,1.0,1.2,3.0); s.win(Lf,t,1.0,4.1,5.9); s.win(Rt,t,1.0,1.2,3.0); s.win(Rt,t,1.0,4.1,5.9)
    # Stage 3: materials/refinement
    s.box(U0,U1,V1-1.8,V1,2.95,3.2,mat='roof')
    for i in range(7): s.column(U0+0.6+i*(W-1.2)/6,V1-0.25,0.35,2.95,0.09)
    s.rail(((U0+0.4,V1-0.25),(U1-0.4,V1-0.25)),0.45,1.25,n=17)
    s.chimney(U0+2.2,OV-1,7.2,9.4,0.8); s.chimney(U1-2.2,OV-1,7.2,9.4,0.8)
    s.steps(F,.5,w=2.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
