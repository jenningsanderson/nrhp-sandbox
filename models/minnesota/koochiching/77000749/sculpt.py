#!/usr/bin/env python3
"""Koochiching County Courthouse (77000749), 4th St. and 7th Ave., International Falls.
Evidence: 1909-10 three-storey courthouse, central domed cupola: rusticated limestone first floor, red brick 2nd/3rd, stone belt courses, brick quoins, modillion cornice + brick parapet/stone coping; N facade three projecting pavilions, central 2-storey entry with Doric pilasters/broken segmental pediment, recessed 3rd-floor loggia/balustrade, full pediment; S central pavilion Palladian window, E/W central pavilions; cupola four tripartite colonnades, acroteria, dormer portholes. 1975-76 east addition excluded (separate footprint). Photos viewed.
MATCH: chosen candidate idx0 score 115.0 dist 0.0m area 529.6m2 margin_vs_other 84.4 sources OpenStreetMap name=Koochiching County Courthouse; footprint 27.0x20.0m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 27.0m at 0deg, v depth 20.0m, centre offset (-0.0,-0.45).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77000749"; NAME='Koochiching County Courthouse'; GERS="a90969ac-96bd-4f52-b302-f46d39383d01"
ANG=0; EAVE=12.5; TOTAL=19.0; W=27.0; D=20.0; CU=-0.0; CV=-0.45
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.35, 0.38, 0.4, 1]; ACCENT=[0.8, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-93.41052949,48.60123790)
FOOTPRINTS=[{'gersId': 'a90969ac-96bd-4f52-b302-f46d39383d01', 'version': 1, 'outline': [[-93.4103462, 48.6013213], [-93.4107098, 48.6013241], [-93.4107104, 48.6012889], [-93.410712, 48.6011961], [-93.4107129, 48.6011463], [-93.4103493, 48.6011436], [-93.4103485, 48.6011919], [-93.4103468, 48.601291], [-93.4103462, 48.6013213]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006d42b51c435a57c0b1f1aa18f84c484064c9c111495a57c0f8e52730f84c484022084614495a57c05279e008f74c4840c904fc1a495a57c0cbfd69fef34c4840e662c21e495a57c0434ea95cf24c4840efdbb529435a57c090190346f24c48409cdd5a26435a57c0608f2edbf34c48402b81391f435a57c088307e1af74c48406d42b51c435a57c0b1f1aa18f84c4840",-93.41052949,48.60123790)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2,W2,-D2,D2,EAVE,EAVE+0.7,mat='roof')
    s.walls(-4,4,D2-1,D2+1.2,0,EAVE); s.walls(-W2-0.8,-W2+2,-3,3,0,EAVE); s.walls(W2-2,W2+0.8,-3,3,0,EAVE)
    s.walls(-3.2,3.2,-3.2,3.2,EAVE,15.8); s.cone(0,0,3.4,15.8,TOTAL,seg=12)  # domed cupola simplified
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in (0.12,0.28,0.72,0.88):
            for h0,h1 in ((1.0,3.2),(5.0,7.6),(9.2,11.4)): s.win(seg,t,1.2,h0,h1,'arch' if h0>8 else 'rect')
    s.win(F,0.5,2.4,0.2,4.2,'door'); s.win(F,0.5,2.6,8.8,11.6,'arch'); s.win(Bk,0.5,2.6,8.8,11.6,'arch')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75):
            for h0,h1 in ((1.0,3.2),(5.0,7.6),(9.2,11.4)): s.win(seg,t,1.2,h0,h1)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,4.0,mat='trim',off=0.09); s.band(-W2,W2,-D2,D2,4.0,4.35,mat='trim',off=0.12)
    s.band(-W2,W2,-D2,D2,8.2,8.55,mat='trim',off=0.12); s.band(-W2,W2,-D2,D2,12.0,12.5,mat='trim',off=0.14)
    for u in (-2.6,2.6): s.column(u,D2+1.35,0.2,7.8,0.32,mat='trim')
    s.rail(((-3,D2+1.2),(3,D2+1.2)),8.8,9.7,n=11)
    for u,v in ((-3.2,-3.2),(3.2,-3.2),(-3.2,3.2),(3.2,3.2)): s.column(u,v,15.8,16.7,0.22,mat='trim')
    s.steps(F,0.5,w=3.4,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 19.0m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
