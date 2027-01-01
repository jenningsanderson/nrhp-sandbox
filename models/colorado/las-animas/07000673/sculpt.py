#!/usr/bin/env python3
"""Aultman House (07000673), 711 Colorado Ave., Trinidad, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1.5-story Queen Anne red brick buff sandstone foundation, steep hipped asphalt roof cross gables hipped dormer finials, massive two-story round brick tower conical roof west, square tower pyramidal, wraparound porch sandstone wall, segmental arches.
MATCH: score35 dist5m margin12; 260m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, W=18.2m D=20.1m centred CU=-1.01 CV=0.5 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000673"; NAME='Aultman House'; GERS="1f1cfcb6-2444-45fd-8706-6fa0d23a0209"
ANG=0.0; EAVE=4.2; TOTAL=8.0; W=18.2; D=20.1; CU=-1.01; CV=0.5
WALL=[0.6, 0.36, 0.3, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.82, 0.72, 0.56, 1]; TEXTURE='brick'
ANCHOR=(-104.51691104,37.175475490000004)
FOOTPRINTS=[
 {'gersId': '1f1cfcb6-2444-45fd-8706-6fa0d23a0209', 'version': 4, 'outline': [[-104.5168642, 37.1755046], [-104.5168642, 37.1755708], [-104.5169876, 37.1755708], [-104.5169875, 37.1754425], [-104.517025, 37.1754425], [-104.517025, 37.1753891], [-104.5168587, 37.1753892], [-104.5168588, 37.1754704], [-104.5168197, 37.1754704], [-104.5168197, 37.1755046], [-104.5168642, 37.1755046]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B00000049DE944D14215AC016A64AEF7696424049DE944D14215AC0F8109E1A79964240009C285316215AC0F8109E1A79964240363CBD5216215AC00CEA5BE674964240B98D06F016215AC00CEA5BE674964240B98D06F016215AC09549682673964240CC49833614215AC02A093F277396424096A9EE3614215AC041B566D0759642406D5BEF9213215AC041B566D0759642406D5BEF9213215AC016A64AEF7696424049DE944D14215AC016A64AEF76964240",-104.51691104,37.175475490000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3.6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=4; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.cyl(CU-W2+2.6,CV+D2-2.6,2.6,0,6.4); s.cone(CU-W2+2.6,CV+D2-2.6,3.0,6.4,9.4)
    s.box(CU+W2-4.4,CU+W2-0.6,CV+D2-4.4,CV+D2-0.6,0,5.8,mat='wall'); s.pyramid(CU+W2-2.5,CV+D2-2.5,2.3,2.3,5.8,8.4)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.4,2.9,3.15,mat='roof')
    for u in (CU-W2+0.6,CU,CU+W2-0.6): s.column(u,CV+D2+2.1,0.6,2.9,0.13)
    s.chimney(CU+2,CV,6.4,8.8,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.55m mid-roof; form eave/total towers above.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
