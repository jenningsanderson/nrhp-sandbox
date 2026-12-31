#!/usr/bin/env python3
"""George Rogers House (76000132), 76 Northwest St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
Mid-19th-c. 2.5-story house, five bays long by two bays wide, hillside (back NW level with Northwest St, SE facade/SW banked with visible brick foundation/cellar windows), grey clapboards, high asphalt gable roof boxed cornice/returns, two brick chimneys offset on NW roof plane, central entrance sidelights/transom Tuscan pilasters/entablature, regular 2/2 sash, irregular back fenestration, 1-story open white porch offset left SW elevation flat roof four posts. Photo: light clapboard SE facade + NE gable end, tall gable.
MATCH: assumptive identity_held: nearest 2ee87c59 131.7m2 dist18.5 score21.5, no name/address in footprint; size/orientation (14.7m 5-bay bar, SE facade) and sole candidate within 240m converge, but T stem SE is larger than documented SW porch - modelled as lower ell/porch projection and flagged. Next candidates >240m rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 55deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000132"; NAME="George Rogers House"; GERS="2ee87c59-6021-4a22-8dbf-b5616ad35280"
ANG=55; EAVE=6.8; TOTAL=10.2
WALL=[0.62, 0.62, 0.6, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.48, 0.27, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.766195325,43.081672637)
FOOTPRINTS=[
 {'gersId': '2ee87c59-6021-4a22-8dbf-b5616ad35280', 'version': 1, 'outline': [[-70.7661432, 43.0817273], [-70.7662098, 43.0817614], [-70.7663113, 43.0816523], [-70.7662495, 43.0816207], [-70.7662191, 43.0816506], [-70.7661479, 43.0816173], [-70.7661082, 43.0816583], [-70.7661736, 43.0816932], [-70.7661432, 43.0817273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000061037d7d08b151c05e58480a768a4540fb37d49409b151c09f895528778a454089038d3e0bb151c054122395738a4540e3c4573b0ab151c09c960e8c728a45408404d6bb09b151c07259e086738a45408b99339108b151c0d724896f728a4540a30cb0ea07b151c036f977c7738a4540c0c3fefc08b151c01d273bec748a454061037d7d08b151c05e58480a768a4540",-70.766195325,43.081672637)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: solid ell replaced by documented open flat-roof porch
    # (4 posts, offset left); pilaster/entablature door surround with
    # sidelights; accent=brick for chimneys + visible brick foundation
    # (windows dark 'roof'). Footprint T-stem larger than porch and
    # identity assumptive: stem left unmodelled, held (see README).
    s.walls(-7.3,7.4,0,6.6,0,6.8); s.roof_gable(-7.3,7.4,0,6.6,6.8,10.2,axis='u',over=0.35)
    # open porch, offset left of centre door, flat roof on 4 posts
    s.box(-6.0,-0.6,-3.4,0,0,0.35,mat='trim')
    for u in (-5.75,-4.05,-2.35,-0.85): s.column(u,-3.15,0.35,3.05,0.1)
    s.box(-6.15,-0.45,-3.6,0.15,3.05,3.32,mat='trim')
    s.rail(((-5.9,-3.25),(-0.7,-3.25)),0.35,1.15,n=10)
    s.rail(((-6.0,-3.3),(-6.0,-0.1)),0.35,1.15,n=6)
    F=((-7.3,0),(7.4,0)); Bk=((7.4,6.6),(-7.3,6.6)); Lf=((-7.3,6.6),(-7.3,0)); Rt=((7.4,0),(7.4,6.6))
    for t in (0.10,0.28,0.72,0.90):
        s.win(F,t,0.9,1.2,3.4,mat='roof'); s.win(F,t,0.9,4.4,6.4,mat='roof')
    s.win(F,0.5,1.15,1.0,3.6,'door'); s.win(F,0.5,0.9,4.4,6.4,mat='roof')
    # sidelights + Tuscan pilasters + entablature
    for t in (0.435,0.565): s.win(F,t,0.38,1.15,3.45,mat='roof')
    s.box(-0.95,-0.72,-0.2,0,1.0,3.75,mat='trim'); s.box(0.82,1.05,-0.2,0,1.0,3.75,mat='trim')
    s.box(-1.1,1.2,-0.28,0,3.75,4.05,mat='trim')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,0.85,1.2,3.3,mat='roof'); s.win(seg,t,0.85,4.4,6.3,mat='roof')
        s.win(seg,0.5,0.65,7.6,8.9,mat='roof')
    # irregular back fenestration as documented
    s.win(Bk,0.38,0.9,1.2,3.3,mat='roof'); s.win(Bk,0.72,0.85,4.4,6.3,mat='roof')
    s.win(Bk,0.58,0.7,1.6,3.0,mat='roof'); s.win(Bk,0.15,0.7,4.6,6.1,mat='roof')
    s.band(-7.3,7.4,0,6.6,6.45,6.8,mat='trim',off=0.1)
    s.band(-7.3,7.4,0,6.6,0,1.0,mat='accent',off=0.06)  # visible brick foundation
    s.chimney(-3.8,4.6,8.2,11.0,w=0.9,mat='accent'); s.chimney(3.8,4.6,8.2,11.0,w=0.9,mat='accent')
    s.steps(F,0.5,w=1.7,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.2m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
