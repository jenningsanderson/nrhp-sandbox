#!/usr/bin/env python3
"""Grant County Courthouse (84003027), W. Guthrie St., Medford.
Evidence read/viewed: NPS nomination Text Section 7 + Photos (in Text PDF where Photos PDF not digitized). 1909 three-story rectangular red-brick + faced-limestone courthouse, limestone foundation, pitched red-tile roof, slightly projecting centre, monumental pedimented portico paired Corinthian columns + balustraded 2nd-floor balcony, wide limestone arch ground entry with buff-stone infill, modillion limestone cornice, patterned first-floor brick, pilasters above first floor, stone sills/lintel bands, smaller rear limestone pediment. Photo viewed: 7-bay front, triple centre windows upper floors.
MATCH: score37.8 dist2.2 area529.7 27.5x19.3m, margin 28.6; Overture height 8.2m below 3-story eave so heights from photo proportion. Front taken as +v (north); orientation inference flagged. GERS 07db608a-3c7b-4782-b106-e1821413bb42 v4 score 37.8 dist 2.2m area 529.7m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27.5m at 0deg, v depth 19.3m. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003027"; NAME="Grant County Courthouse"; GERS="07db608a-3c7b-4782-b106-e1821413bb42"
ANG=0; EAVE=11.4; TOTAL=14.2; W=27.5; D=19.3
WALL=[0.48, 0.24, 0.18, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-97.73429229999999,36.80856655)
FOOTPRINTS=[{'gersId': '07db608a-3c7b-4782-b106-e1821413bb42', 'version': 4, 'outline': [[-97.7341371, 36.8086525], [-97.7344452, 36.8086551], [-97.7344475, 36.8084806], [-97.7341394, 36.808478], [-97.7341371, 36.8086525]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f0d12c1afc6e58c011aad4ec8167424011ad7026016f58c02f1fa4028267424041481630016f58c0a939d44a7c674240206dd223fc6e58c08bc404357c674240f0d12c1afc6e58c011aad4ec81674240",-97.73429229999999,36.80856655)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.5,over=0.45)
    s.walls(-4.2,4.2,D2,D2+0.7,0,EAVE)  # projecting centre
    s.win(F,0.5,2.4,0.4,3.6,'arch')
    for t in (0.09,0.20,0.31,0.69,0.80,0.91):
        s.win(F,t,1.55,0.9,3.3); s.win(F,t,1.55,4.6,7.2); s.win(F,t,1.55,8.3,10.7)
    for du in (-1.7,0,1.7):
        seg=((-4.2,D2+0.7),(4.2,D2+0.7)); s.win(seg,0.5+du/8.4,1.25,4.6,7.2); s.win(seg,0.5+du/8.4,1.25,8.3,10.7)
    for seg in (Lf,Rt):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.4,0.9,3.3); s.win(seg,t,1.4,4.6,7.2); s.win(seg,t,1.4,8.3,10.7)
    s.win(Bk,0.5,1.8,0.3,3.2,'door')
    for t in (0.14,0.30,0.70,0.86):
        s.win(Bk,t,1.45,0.9,3.3); s.win(Bk,t,1.45,4.6,7.2); s.win(Bk,t,1.45,8.3,10.7)
    s.band(-W2,W2,-D2,D2,3.75,4.1,mat='trim',off=0.10)
    s.band(-W2,W2,-D2,D2,10.9,11.4,mat='trim',off=0.16)
    s.band(-W2,W2,-D2,D2,0,0.7,mat='trim',off=0.08)
    for u in (-3.7,-2.9,2.9,3.7): s.column(u,D2+2.5,3.9,10.9,0.30)  # paired Corinthian columns
    s.box(-4.6,4.6,D2+0.4,D2+3.0,10.9,11.55,mat='trim')
    s.roof_gable(-4.6,4.6,D2+0.4,D2+3.0,11.55,13.1,axis='v',over=0.18,mat='trim',gable='trim')
    s.box(-4.2,4.2,D2+0.7,D2+2.9,3.55,3.9,mat='trim')  # balcony deck
    s.rail(((-4.2,D2+2.85),(4.2,D2+2.85)),3.9,4.85,n=13)
    s.box(-2.6,2.6,-D2-1.2,-D2,2.9,3.25,mat='trim')
    s.roof_gable(-2.6,2.6,-D2-1.2,-D2,3.25,4.15,axis='v',over=0.12,mat='trim',gable='trim')
    s.steps(F,0.5,w=3.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 14.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
