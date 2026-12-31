#!/usr/bin/env python3
"""Smith, J. Homer, House (82001658), 600 5th Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Two-story house, asymmetrical massing, irregular plan, core about 30ft wide x 45ft deep, brick first floor and frame upper, all stuccoed, gabled roofs with deep overhangs and exposed eave ends, louvered upper gable walls, largest roof extends across front covering entry porch and carport, additions made. Photo: broad front roof, porch columns, upper windows under eaves.
MATCH: point-in-footprint; footprint 31x16m includes porch/carport/additions, modelled core plus front porch/carport mass within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.0m at -90.1deg, v depth 31.4m, front facade at +v (front E). Modelled main mass u -6.4..3.2, v -10.1..16.3; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Core cut to documented 30x45 ft (9.14x13.72 m, front-aligned) instead of 26 m modelled depth; front porch/carport roof re-spanned cleanly across core+carport below upper windows, louver moved to front gable wall.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001658"; NAME="Smith, J. Homer, House"; GERS="d1af398d-1770-4257-929d-f580b71153d4"
ANG=-90.14; EAVE=5.3; TOTAL=7.2; W=15.97; D=31.41
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.5, 0.44, 0.38, 1]; ACCENT=[0.36, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-114.62552800,32.71594090)
U0,U1,V0,V1=-6.42,2.72,2.61,16.33  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': 'd1af398d-1770-4257-929d-f580b71153d4', 'version': 4, 'outline': [[-114.6256624, 32.7158577], [-114.6253271, 32.715857], [-114.6253266, 32.7160014], [-114.6255949, 32.716002], [-114.625595, 32.7159636], [-114.625662, 32.7159637], [-114.6256624, 32.7158577]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008f954eda0aa85cc07e0ba139a15b40405df3f45b05a85cc06ccec133a15b40406814dc5905a85cc0f37112efa55b4040d70231bf09a85cc070ef1af4a55b4040a2629cbf09a85cc02f90fbb1a45b40406616a1d80aa85cc0c44fd2b2a45b40408f954eda0aa85cc07e0ba139a15b4040",-114.62552800,32.71594090)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,5.3)  # documented core 30x45 ft
    s.roof_gable(U0,U1,V0,V1,5.3,7.2,axis='v',over=0.4)
    s.walls(U1,7.5,5.0,13.19,0,3.1)  # side addition/carport mass
    s.roof_gable(U1,7.5,5.0,13.19,3.1,4.6,axis='v',over=0.32)
    for t in (0.25,0.55,0.85): s.win(((U0,V1),(U1,V1)),t,1.0,3.7,5.0,'rect')
    s.win(((U0,V1),(U1,V1)),0.4,1.2,0.15,2.7,'door')
    s.win(((U0,V1),(U1,V1)),0.5,1.1,5.7,6.6)  # louvered front gable
    for t in (0.3,0.7):
        s.win(((U0,V0),(U0,V1)),t,0.95,1.0,2.7,'rect')
        s.win(((U0,V0),(U0,V1)),t,0.95,3.7,5.0,'rect')
        s.win(((U1,V0),(U0,V0)),t,0.95,3.7,5.0,'rect')
    s.win(((U1,13.19),(7.5,13.19)),0.5,2.4,0.4,2.7,'rect')
    # largest roof across the front over porch+carport, clear of upper windows
    s.roof_gable(U0-0.4,7.7,V1-0.6,V1+2.1,3.15,4.2,axis='u',over=0.35)
    for u in (U0+0.3,0.6,3.8,7.3): s.column(u,V1+1.85,0,3.15,0.1)
    s.band(U0,U1,V0,V1,2.95,3.18,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.3m/total 7.2m from nomination form, story count and photo proportion; Overture height 4.562910079956055 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
