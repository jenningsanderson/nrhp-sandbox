#!/usr/bin/env python3
"""Casey, Patrick, House (82002925), 4th St. SE and 2nd Ave., Aitkin.
Evidence: 1901 Patrick Casey House Queen Anne/Classic Revival: 2.5-storey clapboard, raised stone foundation, steep cross-gable roof/gable returns/bracketed cornice, three attenuated brick chimneys south, flared 2nd level narrow clapboard/dentil moulding, wraparound porch S/W(front)/N with dentil cornice, turned balustrade, Tuscan columns, lattice skirting, pedimented front portal/fretwork, small polygonal 2nd-storey porch above, arched attic gable windows/keystones, north oriel/stained-glass fanlight. Photo viewed. Carriage house behind not modelled.
MATCH: chosen candidate idx0 score 32.5 dist 7.5m area 328.4m2 margin_vs_other 9.8 sources OpenStreetMap,Microsoft ML Buildings name=None; footprint 22.1x15.2m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 22.1m at 0deg, v depth 15.2m, centre offset (0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002925"; NAME='Casey, Patrick, House'; GERS="17ec30dd-aed0-4efb-9c56-5239f4260375"
ANG=0; EAVE=7.4; TOTAL=11.6; W=22.1; D=15.2; CU=0.0; CV=0.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.48, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-93.70355970,46.52655618)
FOOTPRINTS=[{'gersId': '17ec30dd-aed0-4efb-9c56-5239f4260375', 'version': 2, 'outline': [[-93.7034182, 46.5266249], [-93.7037037, 46.5266224], [-93.7037012, 46.5264875], [-93.7034157, 46.5264899], [-93.7034182, 46.5266249]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000511ac5cd046d57c03061d97168434740c0643e7b096d57c0a7abe05c68434740fb09c270096d57c05c2041f1634347408cbf48c3046d57c05016630564434740511ac5cd046d57c03061d97168434740",-93.70355970,46.52655618)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+2.2,W2-1,-D2+2.0,D2-2.0,0,EAVE)
    s.roof_gable(-W2+2.2,W2-1,-D2+2.0,D2-2.0,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(-W2+2.2,-W2+9,-D2+2.0,D2-2.0,EAVE,TOTAL-0.4,axis='v',over=0.35)  # cross gable west
    # Stage 2: openings/features
    s.win(Lf,0.5,1.5,1.0,3.6,'door')
    for seg in (F,Bk):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.05,1.4,3.6); s.win(seg,t,1.05,4.7,6.9)
    for t in (0.28,0.72): s.win(Lf,t,1.05,4.7,6.9)
    s.win(Lf,0.5,0.9,8.6,10.3,'arch'); s.win(F,0.5,0.9,8.6,10.3,'arch')
    # Stage 3: materials/refinement
    # wraparound porch S/W/N (front west)
    s.box(-W2,-W2+2.2,-D2,D2,0.75,1.0,mat='trim'); s.box(-W2,W2,D2-2.0,D2,0.75,1.0,mat='trim'); s.box(-W2,W2,-D2,-D2+2.0,0.75,1.0,mat='trim')
    s.box(-W2,-W2+2.2,-D2,D2,3.95,4.25,mat='roof'); s.box(-W2,W2,D2-2.0,D2,3.95,4.25,mat='roof'); s.box(-W2,W2,-D2,-D2+2.0,3.95,4.25,mat='roof')
    for v in (-D2+0.4,-3,0,3,D2-0.4): s.column(-W2+0.35,v,1.0,3.95,0.15,mat='trim')
    for u in (-6,-2,2,6,9.5): s.column(u,D2-0.35,1.0,3.95,0.15,mat='trim'); s.column(u,-D2+0.35,1.0,3.95,0.15,mat='trim')
    s.rail(((-W2+0.35,-D2+0.4),(-W2+0.35,D2-0.4)),1.0,1.95,n=15)
    s.pyramid(-W2+1.1,0,1.3,2.4,4.25,5.3,mat='roof')  # pedimented portal simplified
    s.box(-W2+0.2,-W2+2.0,-1.4,1.4,4.25,6.7,mat='wall'); s.pyramid(-W2+1.1,0,1.1,1.6,6.7,7.5,mat='roof')  # polygonal upper porch simplified
    s.band(-W2+2.2,W2-1,-D2+2.0,D2-2.0,4.25,4.55,mat='trim',off=0.09)
    for u in (-2,2,6): s.chimney(u,-D2+2.7,8.2,11.9,0.62)
    s.box(1.5,3.6,D2-2.0,D2-1.35,3.2,6.2,mat='accent')  # north oriel simplified
    s.steps(Lf,0.5,w=2.2,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.6m from nomination form + photo proportion; Overture height 7.3100056648254395 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
