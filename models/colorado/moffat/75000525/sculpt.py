#!/usr/bin/env python3
"""Old Ladore School (75000525), By Green River on SR 318, Brown's Park.
Evidence (text+photos): Single-story horizontal-planking school medium gable shingle roof, hipped cupola bell tower fore, brick chimney behind, boxed plain eaves pedimented cornice semicircular vent, flat plain doors/windows double-hung formerly shutters, entry transom double side stairs post railing, many windows. 50x30ft per history. Photo 1 viewed: dark weathered siding, front gable door+window, side four windows, louvered cupola hip cap, chimney.
MATCH: score57.8 name-sim0.80 Lodore School dist2.2m sole; footprint 15.9x11.1m vs text 15.2x9.1m close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=15.9m at -92.9deg, v=11.1m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000525"; NAME='Old Ladore School'; GERS="f5a4eae2-b42a-4773-9f40-7c0fed18f3ce"
ANG=-92.9; EAVE=3.4; TOTAL=6.0; W=15.9; D=11.1
WALL=[0.42, 0.33, 0.26, 1]; ROOF=[0.25, 0.22, 0.2, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="wood"
ANCHOR=(-108.89287165,40.7800635)
FOOTPRINTS=[
 {'gersId': 'f5a4eae2-b42a-4773-9f40-7c0fed18f3ce', 'version': 1, 'outline': [[-108.892801, 40.7801326], [-108.8929328, 40.7801376], [-108.8929423, 40.7799944], [-108.8928105, 40.7799894], [-108.892801, 40.7801326]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008335cea623395bc090c59162db634440a5619dcf25395bc0a230838cdb634440c3ed75f725395bc0158843dbd6634440a0c1a6ce23395bc0031d52b1d66344408335cea623395bc090c59162db634440",-108.89287165,40.7800635)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    #STAGE2
    s.win(Rt,0.62,1.1,0.35,2.6,'door'); s.win(Rt,0.3,0.95,1.1,2.7); s.win(Rt,0.5,0.8,4.2,5.0,'disc')
    for t in (0.18,0.4,0.62,0.84): s.win(F,t,1.0,1.1,2.8); s.win(Bk,t,1.0,1.1,2.8)
    #STAGE3
    s.box(W2-2.6,W2-0.9,-0.85,0.85,5.4,7.3,mat='wall')
    for seg in (((W2-0.9,-0.85),(W2-0.9,0.85)),((-0.85+W2-1.75,-0.85),(W2-1.75,0.85))): pass
    s.win(((W2-0.9,-0.85),(W2-0.9,0.85)),0.5,1.1,5.8,7.0)
    s.pyramid(W2-1.75,0,1.15,1.15,7.3,8.4,mat='roof')
    s.chimney(W2-3.6,0,5.2,7.2,0.75,mat='accent')
    s.steps(Rt,0.62,w=1.8,top=0.5,n=3); s.rail(((W2+0.7,-0.2),(W2+0.7,2.2)),0.5,1.4,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4/total 6.0m, cupola to 8.4m photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
