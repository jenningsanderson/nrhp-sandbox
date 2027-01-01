#!/usr/bin/env python3
"""St. Joseph's Catholic Church (80003296), Off OK 31, Krebs.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. St Joseph's Catholic Church, Krebs: red brick eclectic/Romanesque, central entrance tower/campanile with original 1886 bell, arcaded openings stacked three high on front, small wheel window, arched stained-glass windows flanking and along sides, steep gable roof, pyramidal tower cap with cross; photo front viewed.
MATCH: score 39.1 dist 0.9m area 179.3, margin 13.6; 19.8x9.6m nave plan fits. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2.5deg from east; model rect u[-12.32,7.51] v[-4.54,5.06] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003296"; NAME="St. Joseph's Catholic Church"; GERS="875db3b9-99bb-4b08-b923-64506baa1f5f"
ANG=-2.53; EAVE=6.5; TOTAL=15.0
U0,U1,V0,V1=-12.32,7.51,-4.54,5.06
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-95.71808090,34.93233015)
FOOTPRINTS=[
 {'gersId': '875db3b9-99bb-4b08-b923-64506baa1f5f', 'version': 4, 'outline': [[-95.7179963, 34.9323729], [-95.7182131, 34.9323808], [-95.7182179, 34.9322941], [-95.7180305, 34.9322872], [-95.7180285, 34.9323235], [-95.7179991, 34.9323224], [-95.7179963, 34.9323729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000089c9c0a6f3ed57c09d96c4fe57774140c3031434f7ed57c08bb5094158774140b7f93548f7ed57c07be0be6955774140f4c13236f4ed57c05d3ddd2f557741402446cf2df4ed57c069e55e6056774140ad437fb2f3ed57c003aa24575677414089c9c0a6f3ed57c09d96c4fe57774140",-95.71808090,34.93233015)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1,V0,V1,0,EAVE); s.roof_gable(U0+4,U1,V0,V1,EAVE,10.0,axis='u',over=0.3); s.walls(U0,U0+4.5,(V0+V1)/2-2.2,(V0+V1)/2+2.2,0,12.0)
    [s.win(F,t,1.1,1.8,4.8,'arch') for t in (0.35,0.55,0.75,0.92)]; [s.win(Bk,t,1.1,1.8,4.8,'arch') for t in (0.35,0.55,0.75,0.92)]; s.win(Lf,0.5,1.6,0.2,3.2,'arch'); s.win(Lf,0.5,1.4,4.2,6.2,'arch')
    s.win(Lf,0.5,1.3,7.0,8.3,'disc'); s.win(Lf,0.5,1.2,9.2,11.0,'arch'); s.pyramid(U0+2.25,(V0+V1)/2,2.4,2.4,12.0,15.0); s.column(U0+2.25,(V0+V1)/2,15.0,16.2,0.06,mat='trim'); s.box(U0+1.8,U0+2.7,(V0+V1)/2-0.05,(V0+V1)/2+0.05,15.6,15.75,mat='trim'); s.steps(Lf,0.5,w=2.4,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 15.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
