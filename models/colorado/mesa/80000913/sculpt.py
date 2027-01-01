#!/usr/bin/env python3
"""U.S. Post Office (80000913), 400 Rood Ave., Grand Junction, Colorado.
Evidence: Nomination + Photo 1 viewed: Wayne Aspinall federal building/post office monumental limestone, ground arcade eleven arches, mezzanine small windows, upper tall windows inscription band, balustrade parapet quoins.
MATCH: score90 point-in name margin71; 1031m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.1deg, W=41.5m D=24.7m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000913"; NAME='U.S. Post Office'; GERS="10f0428c-c74b-4f65-9296-5ea8251c4478"
ANG=-0.1; EAVE=13.2; TOTAL=14.2; W=41.5; D=24.7; CU=0.0; CV=-0.0
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE='limestone'
ANCHOR=(-108.565711625,39.0685669)
FOOTPRINTS=[
 {'gersId': '10f0428c-c74b-4f65-9296-5ea8251c4478', 'version': 2, 'outline': [[-108.5654716, 39.0686784], [-108.5659513, 39.0686788], [-108.5659516, 39.0684554], [-108.565472, 39.068455], [-108.5654716, 39.0686784]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004634CBAF30245BC087F82C74CA8843403C28CD8B38245BC0DAF68777CA8843409C470F8D38245BC0071E8425C388434070B378B130245BC0B41F2922C38843404634CBAF30245BC087F82C74CA884340",-108.565711625,39.0685669)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=11; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (5.4, 8.25), (9.8, 12.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,12.6,13.6,mat='trim',off=0.14)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,5.8,6.2,mat='trim',off=0.1)
    s.steps(F,0.5,w=5.0,top=0.8,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 10.29m below parapet; 3-level monumental form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
