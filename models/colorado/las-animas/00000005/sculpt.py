#!/usr/bin/env python3
"""First Baptist Church (00000005), 809 San Pedro St., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1890 Romanesque buff rock-faced sandstone blue trim, T plan steep cross-gable asbestos shingle, round corner tower conical roof arched entry, rose window gable, row small arched windows, stucco rear, transepts.
MATCH: assumptive nearest score30 dist23m named United Presbyterian Church (later occupant) 260m2; no alternative <300m flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.5deg, W=23.1m D=13.0m centred CU=2.63 CV=-0.04 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000005"; NAME='First Baptist Church'; GERS="c3a28077-2fbe-4afa-856b-ea6817e61d6a"
ANG=-0.5; EAVE=6.2; TOTAL=10.5; W=23.1; D=13.0; CU=2.63; CV=-0.04
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.45, 0.6, 1]; TEXTURE='sandstone'
ANCHOR=(-104.508201125,37.1754971875)
FOOTPRINTS=[
 {'gersId': 'c3a28077-2fbe-4afa-856b-ea6817e61d6a', 'version': 2, 'outline': [[-104.5082228, 37.1755557], [-104.508301, 37.1755562], [-104.5083022, 37.1754387], [-104.5082388, 37.1754383], [-104.5082387, 37.1754501], [-104.5080418, 37.1754488], [-104.5080408, 37.1755443], [-104.5082229, 37.1755454], [-104.5082228, 37.1755557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003845ECB886205AC02D10F39B789642408BE1EA0088205AC016CE24A078964240085FF30588205AC0F4797BC674964240BB2308FC86205AC0A17B20C374964240F1C39CFB86205AC03BCA1C26759642401000C1C183205AC0AC0F351B7596424028428FBD83205AC0E6BF513C7896424003A557B986205AC04BFB8B45789642403845ECB886205AC02D10F39B78964240",-104.508201125,37.1754971875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.55), (4.1, 5.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.18)<0.51/FB: continue
            s.win(F,t,1.1,h0,h1,'arch')
            s.win(Bk,t,1.1,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.1,h0,h1,'arch')
            s.win(Rt,t,1.1,h0,h1,'arch')
    s.win(F,0.18,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.cyl(CU-W2+2.4,CV+D2-2.4,2.4,0,8.6)
    s.cone(CU-W2+2.4,CV+D2-2.4,2.8,8.6,12.4)
    s.cyl(CU+W2-1.0,CV+D2-1.0,1.0,0,7.4); s.cone(CU+W2-1.0,CV+D2-1.0,1.25,7.4,9.6)
    s.win(F,0.62,2.6,6.4,8.8,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.67m below eave; tower/gable form total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
