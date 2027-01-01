#!/usr/bin/env python3
"""Grand Army of the Republic Hall (75000995), 370 N. Marshall St., Litchfield.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1885 GAR Memorial Hall, cream brick 28x60ft, walls 18ft, medieval-fortress manner: central front tower with arched door, fan transom, inscribed GAR/1885 stone, small round window above; two tall semi-elliptical 2/2 front windows flanking tower; small turrets at front corners and two more projecting from roofline along each side wall; four windows south wall, one north; 1961 brick museum addition butted to rear. Photo 1 viewed.
MATCH: identity_held: nearest footprint is merged hall+1961 museum complex (925m2, score19.6 dist20.4m); 107m2 north candidate rejected as neighbouring house. Hall modelled as documented 8.5x18.3m sub-polygon at NE/east-front portion of merged footprint; subdivision inferred.
Frame: u width 8.5m at -89.95deg, v depth 18.3m, front facade at +v, centre offset (-8.0,6.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000995"; NAME='Grand Army of the Republic Hall'; GERS="b05d3e1d-143e-42af-a566-0a7c7c92db95"
ANG=-89.95; EAVE=5.5; TOTAL=7.0; W=8.5; D=18.3; CU=-8.0; CV=6.0
WALL=[0.85, 0.78, 0.62, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-94.5263904909091,45.12828401818182)
FOOTPRINTS=[{'gersId': 'b05d3e1d-143e-42af-a566-0a7c7c92db95', 'version': 2, 'outline': [[-94.5263642, 45.1283894], [-94.5263641, 45.1283357], [-94.5264002, 45.1283357], [-94.5264339, 45.1283296], [-94.5264637, 45.1283129], [-94.5264849, 45.1282891], [-94.5265011, 45.1282531], [-94.5265447, 45.1282531], [-94.5265445, 45.1281179], [-94.5260969, 45.1281182], [-94.5260972, 45.1283895], [-94.5263642, 45.1283894]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000413278f3afa157c0981359106f90464076d20cf3afa157c06334e14d6d904640e7e6768ab0a157c06334e14d6d9046405e00d017b1a157c0ec8db51a6d904640fe81cd94b1a157c0d4939e8e6c9046409fd5b8edb1a157c07677f8c66b904640b773ab31b2a157c0290efb986a90464075988ae8b2a157c0290efb986a904640e0d8b3e7b2a157c01f44d72a66904640ba015592aba157c0de825b2d6690464019219793aba157c02cd32f116f904640413278f3afa157c0981359106f904640",-94.5263904909091,45.12828401818182)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2,W2,D2-0.2,D2+0.2,EAVE-0.3,EAVE+0.25,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.18,1.1,1.2,3.6,'arch'); s.win(F,0.82,1.1,1.2,3.6,'arch'); s.win(F,0.5,1.3,0.2,3.1,'arch')
    for t in (0.2,0.42,0.64,0.86): s.win(Rt,t,1.0,1.4,3.6,'arch')
    s.win(Lf,0.5,1.0,1.4,3.6,'arch')
    # Stage 3: materials/refinement
    s.box(-1.5,1.5,D2-0.5,D2+0.55,0,6.6,mat='wall'); s.box(-1.7,1.7,D2-0.6,D2+0.7,6.6,7.0,mat='wall')
    s.win(F,0.5,1.25,0.2,3.1,'door'); s.win((( -1.5,D2+0.56),(1.5,D2+0.56)),0.5,0.8,5.2,6.0,'disc')
    s.box(-0.9,0.9,D2+0.52,D2+0.62,3.7,4.5,mat='trim')
    for u,v in ((-W2,D2),(W2,D2),(-W2,1.5),(W2,1.5),(-W2,-4.5),(W2,-4.5)):
        s.cyl(u,v,0.55,0,6.3,mat='wall',seg=8); s.cyl(u,v,0.68,6.3,6.75,mat='wall',seg=8)
    s.band(-W2,W2,-D2,D2,5.15,5.5,mat='trim',off=0.08); s.steps(F,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 7.0m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
