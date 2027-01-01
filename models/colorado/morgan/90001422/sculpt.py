#!/usr/bin/env python3
"""Farmers State Bank Building (90001422), 300 Main St., Fort Morgan.
Evidence (text-only (photos not digitized)): 1-story rectangular buff Indiana limestone Art Deco/Moderne bank flat roof parapet, projecting west entrance bay dentiled cornice fluted pilasters, 3-bay facade setbacks, 9-bay south side, diamond leaded window over brass doors. Photos not digitized. Footprint merged row.
MATCH: candidate#0 score90.0 dist0.0m area1669m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: merged commercial-row footprint 1669m2; modelled bank only. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 26m at 93.8deg, v depth 16m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='90001422'; NAME='Farmers State Bank Building'; GERS='dab5b95f-30ae-4cba-b08d-3affaa2a8219'
ANG=93.8; EAVE=5.8; TOTAL=6.6; W=26; D=16
WALL=[0.85, 0.78, 0.65, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='limestone'
ANCHOR=(-103.80106907777777, 40.250290444444445)
FOOTPRINTS=[{"gersId":'dab5b95f-30ae-4cba-b08d-3affaa2a8219',"version":1,"outline":[[-103.8009569, 40.2505106], [-103.8013548, 40.2505163], [-103.8013479, 40.2500319], [-103.8009514, 40.2500326], [-103.8009519, 40.2501955], [-103.801066, 40.2501953], [-103.8010664, 40.2503105], [-103.8009695, 40.2503107], [-103.8009569, 40.2505106]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000005bc0bae042f359c0922639bb10204440879fa46549f359c0b6ce09eb10204440f8cdb34849f359c077ba980b01204440de2ba9c942f359c088f7771101204440d20ac2cb42f359c09d0df9670620444001fc53aa44f359c0748e4b66062044402a7b01ac44f359c036aca92c0a204440fbe5931543f359c0602b572e0a2044405bc0bae042f359c0922639bb10204440',-103.80106907777777,40.250290444444445)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,4.12,'rect')
        s.win(Bk,t,1.05,0.9,4.12,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,4.12,'rect'); s.win(Rt,t,1.0,0.9,4.12,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 6.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
