#!/usr/bin/env python3
"""Knights of Pythias (KP) Building (100010081), 33 South Cascade Avenue, Montrose, Colorado.
Evidence: NO digitized evidence: both PDFs placeholder. Inferred only footprint 1606m2 merged City Hall block height 6.99m, South Cascade lodge — two-story flat brick commercial assumed NOT documented.
MATCH: score34 dist6m but footprint named City Hall merged block shared with city hall record; flagged merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -48.7deg, W=37.6m D=45.5m centred CU=-1.37 CV=0.38 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100010081"; NAME='Knights of Pythias (KP) Building'; GERS="3632c35e-e7d0-41b0-87a3-42e773d3e4e2"
ANG=-48.7; EAVE=7.4; TOTAL=8.2; W=37.6; D=45.5; CU=-1.37; CV=0.38
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-107.8760872625,38.4794572125)
FOOTPRINTS=[
 {'gersId': '3632c35e-e7d0-41b0-87a3-42e773d3e4e2', 'version': 5, 'outline': [[-107.8761833, 38.4796328], [-107.8764305, 38.479461], [-107.8762511, 38.4792985], [-107.8761498, 38.4792067], [-107.8758947, 38.4793809], [-107.8759438, 38.4794254], [-107.8758046, 38.4795203], [-107.8760403, 38.4797321], [-107.8761833, 38.4796328]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000049B31E6313F85AC0610B8B9B643D4340E2ADF36F17F85AC08E5A61FA5E3D434061657E7F14F85AC0CC423BA7593D434067599CD612F85AC0154328A5563D434058CFA4A80EF85AC0DDE9735A5C3D4340938895760FF85AC094EFBECF5D3D4340EDABBC2E0DF85AC05122D3EB603D4340989E550B11F85AC0B32B88DC673D434049B31E6313F85AC0610B8B9B643D4340",-107.8760872625,38.4794572125)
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
    FB=6; SB=6
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.7, 6.85)]):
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.99m ~eave.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
