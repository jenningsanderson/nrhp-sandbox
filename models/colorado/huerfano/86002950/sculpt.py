#!/usr/bin/env python3
"""Francisco Plaza (86002950), 312 S. Main St., Le Veta.
Evidence (text+photos): Francisco Plaza: two historic adobe structures U-shape around courtyard, originally 100ft square, adobe bricks 18-24in, flat dirt roof on vigas later gabled (NE/NW sections), Territorial style. Modelled: Fort East Wing only (point-in footprint); West Wing + courtyard not modelled. Photo 1 viewed: low adobe wings under trees.
MATCH: point-in Fort East Wing score90; West Wing 14.1m noted not modelled; chosen GERS 89f71dc3-9e7a-49a0-8659-2882d04d8da6 v1 score90.0 dist0.0m area249.6m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.4m at 173.2deg, v depth 13.6m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86002950'; NAME='Francisco Plaza'; GERS='89f71dc3-9e7a-49a0-8659-2882d04d8da6'
ANG=173.2; EAVE=3.8; TOTAL=5.6; W=18.4; D=13.6
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe'
ANCHOR=(-105.00968699, 37.507602320000004)
FOOTPRINTS=[{"gersId":'89f71dc3-9e7a-49a0-8659-2882d04d8da6',"version":1,"outline":[[-105.0096456, 37.5076149], [-105.0098535, 37.5076404], [-105.0098682, 37.5075596], [-105.0097852, 37.5075473], [-105.0096972, 37.5075343], [-105.0096094, 37.5075213], [-105.0095979, 37.5075993], [-105.0095901, 37.5076519], [-105.0095866, 37.5076755], [-105.0096362, 37.5076787], [-105.0096456, 37.5076149]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000382394089e405ac02d3b6986f9c0424013109370a1405ac06e10525cfac042404e113baea1405ac0ab6285b6f7c04240077f1a52a0405ac02856574ff7c04240383701e19e405ac0940c4ae2f6c04240fdaebe709d405ac0ffc23c75f6c042400fa782409d405ac07b7c8c03f9c042406277cb1f9d405ac04a20cabcfac04240b65e1d119d405ac07fbdc282fbc04240e5f626e19d405ac01ab09a9dfbc04240382394089e405ac02d3b6986f9c04240',-105.00968699,37.507602320000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,5.6,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.35,"rect")
    s.win(F,0.373,1.25,0.9,3.35,"rect")
    s.win(F,0.627,1.25,0.9,3.35,"rect")
    s.win(F,0.88,1.25,0.9,3.35,"rect")
    s.win(Bk,0.12,1.05,0.9,3.35,"rect")
    s.win(Bk,0.5,1.05,0.9,3.35,"rect")
    s.win(Bk,0.88,1.05,0.9,3.35,"rect")
    s.win(Lf,0.18,1.0,0.9,3.35,"rect"); s.win(Rt,0.18,1.0,0.9,3.35,"rect")
    s.win(Lf,0.393,1.0,0.9,3.35,"rect"); s.win(Rt,0.393,1.0,0.9,3.35,"rect")
    s.win(Lf,0.607,1.0,0.9,3.35,"rect"); s.win(Rt,0.607,1.0,0.9,3.35,"rect")
    s.win(Lf,0.82,1.0,0.9,3.35,"rect"); s.win(Rt,0.82,1.0,0.9,3.35,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-6.6,D2),(6.6,D2),(6.6,D2+1.9),(-6.6,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-6.6,D2),(6.6,D2),(6.6,D2+1.9),(-6.6,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-6.6,D2+1.65,0.48,3.05,0.12)
    s.column(-3.3,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.3,D2+1.65,0.48,3.05,0.12)
    s.column(6.6,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
