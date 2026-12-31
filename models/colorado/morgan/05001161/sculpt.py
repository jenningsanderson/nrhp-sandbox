#!/usr/bin/env python3
"""German Evangelical Immanuel Congregational Church (05001161), 209 Everett St., Brush.
Evidence (text+photos (photo1 interior)): 1927 Late Gothic Revival red brick church 55x55ft incl 14ft SE bell tower crenellated parapet + lower SW gabled tower, steep cross-gable black asphalt roof, segmental-arch paired entry, basement sash, north chimney. Photo1 interior viewed.
MATCH: candidate#0 score90.0 dist0.0m area256m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 16.8m at 95.1deg, v depth 16.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='05001161'; NAME='German Evangelical Immanuel Congregational Church'; GERS='89b30937-43ed-44a5-bab8-0c6c5db48157'
ANG=95.1; EAVE=7.6; TOTAL=11.5; W=16.8; D=16.8
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.18, 0.18, 0.2, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.62067822727272, 40.259662999999996)
FOOTPRINTS=[{"gersId":'89b30937-43ed-44a5-bab8-0c6c5db48157',"version":4,"outline":[[-103.6205999, 40.2596877], [-103.6206375, 40.2596871], [-103.6206391, 40.2597444], [-103.6207543, 40.2597425], [-103.6207527, 40.2596852], [-103.6207929, 40.2596846], [-103.6207896, 40.2595639], [-103.6206475, 40.2595662], [-103.620649, 40.2596214], [-103.6205981, 40.2596223], [-103.6205999, 40.2596877]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000a899a4e8b7e759c0345651723d214440f54a5986b8e759c0b7d8486d3d2144409c470f8db8e759c0daa8f34d3f2144407d563e70bae759c0ce70033e3f214440d6598869bae759c0aba0585d3d214440b2c52412bbe759c02e2350583d2144409a6c4d04bbe759c072dcce633921444007b64ab0b8e759c0d1121a7739214440e35295b6b8e759c0be2b27463b2144406cdd17e1b7e759c0f9e7b34d3b214440a899a4e8b7e759c0345651723d214440',-103.62067822727272,40.259662999999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,5.24,'gothic')
        s.win(Bk,t,1.05,0.9,5.24,'gothic')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,5.24,'gothic'); s.win(Rt,t,1.0,0.9,5.24,'gothic')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(4.7,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(W2-3.4,W2-0.2,D2-3.4,D2+0.4,0,12.1,mat='wall')  # tower
    s.pyramid(W2-1.8,D2-1.5,1.9,1.9,12.1,13.7,mat='roof')
    s.win(F,0.92,0.8,10.3,11.7,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
