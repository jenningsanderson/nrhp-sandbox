#!/usr/bin/env python3
"""All Saints Church of Eben Ezer (82002310), 120 Hospital Rd., Brush.
Evidence (text+photos): Wire-cut brick basilica church steep gable stone-capped stepped gable ends, off-center Gothic compound-arch entrance, Gothic windows incl 7 clerestory, bell tower completed 1951. Photo1 viewed: stepped gable+tower.
MATCH: candidate#0 score27.9 dist12.1m area862m2 name=None evidence=['dist 12.1m']; problem: assumptive nearest 12.1m; footprint long basilica+annex. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 45.0m at 91.4deg, v depth 20.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82002310'; NAME='All Saints Church of Eben Ezer'; GERS='8b5f44ca-fd1e-4423-ab01-e4d4bc8240f6'
ANG=91.4; EAVE=8.8; TOTAL=12.8; W=45.0; D=20.9
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.64407161428572, 40.25442678571428)
FOOTPRINTS=[{"gersId":'8b5f44ca-fd1e-4423-ab01-e4d4bc8240f6',"version":2,"outline":[[-103.6439565, 40.2546241], [-103.644184, 40.2546263], [-103.6441871, 40.2544411], [-103.6441907, 40.2542251], [-103.6440633, 40.2542239], [-103.6439632, 40.2542229], [-103.6439565, 40.2546241]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000fce2529536e959c00023c38597204440d026874f3ae959c0ca9937989720444053c0875c3ae959c00fa1a58691204440ca38a16b3ae959c04229b5728a2044407283465538e959c0482ea4688a204440f6f46cb136e959c078b240608a204440fce2529536e959c00023c38597204440',-103.64407161428572,40.25442678571428)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,5.98,'gothic')
        s.win(Bk,t,1.05,0.9,5.98,'gothic')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,5.98,'gothic'); s.win(Rt,t,1.0,0.9,5.98,'gothic')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(W2-3.4,W2-0.2,D2-3.4,D2+0.4,0,13.4,mat='wall')  # tower
    s.pyramid(W2-1.8,D2-1.5,1.9,1.9,13.4,15.0,mat='roof')
    s.win(F,0.92,0.8,11.6,13.0,'gothic')
    s.box(-0.09,0.09,D2-0.12,D2+0.12,TOTAL-0.2,TOTAL+1.1,mat='trim')  # cross vertical
    s.box(-0.42,0.42,D2-0.12,D2+0.12,TOTAL+0.45,TOTAL+0.63,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 12.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
