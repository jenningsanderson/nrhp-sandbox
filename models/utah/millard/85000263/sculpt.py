#!/usr/bin/env python3
"""Kanosh Tithing Office (Off U.S. 91, Kanosh).
Evidence: 1.5-story rectangular brick Greek Revival temple-form tithing office, gable roof stone foundation, boxed cornice returns gable end, door centered gable end flanked single 6/6 window, upper gable window. Photo viewed: brick gable facade door+window, white lintels, cornice returns.
MATCH: Point-in-footprint score 90 but 323.3m2 trace is L-shaped merged row (north block + south strip); temple-form sculpted in north block, identity held. Dup candidate 84705401 rejected here as George Hotel T-plan.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="85000263"; NAME='Kanosh Tithing Office'; GERS="622a74a7-176e-454e-9adc-18d76318592a"
ANG=0; EAVE=5.0; TOTAL=8.0
WALL=[0.6, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.43708683333334, 38.80233031666666)
FOOTPRINTS=[
 {'gersId': '622a74a7-176e-454e-9adc-18d76318592a', 'version': 2, 'outline': [[-112.4370021, 38.8021625], [-112.4370105, 38.8024612], [-112.4371485, 38.8024589], [-112.437146, 38.802369], [-112.4371099, 38.8023696], [-112.437104, 38.8021607], [-112.4370021, 38.8021625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000022f2a7d7f71b5cc0efc9c342ad6643408d60e3faf71b5cc08b27710cb7664340b6bfb33dfa1b5cc02bf125f9b6664340f1643733fa1b5cc080290307b46643408050cd9bf91b5cc0fda60b0cb4664340da3c0e83f91b5cc07851aa33ad66434022f2a7d7f71b5cc0efc9c342ad664340",-112.43708683333334,38.80233031666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.3,7.4,-18.7,14.5  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,a+12.5,d-10,d,0,5.0); s.roof_gable(a,a+12.5,d-10,d,5.0,8.0,axis='u',over=0.5)
    # identity: openings/features

    W(((a,d-10),(a,d)),[.32],1.2,0,3.0,'door'); W(((a,d-10),(a,d)),[.68],1.1,1.1,3.4); W(((a,d-10),(a,d)),[.5],1.0,5.6,7.2)
    for seg in [((a,d),(a+12.5,d)),((a+12.5,d-10),(a,d-10))]:
        W(seg,[.25,.55,.85],1.05,1.1,3.6)
    W(((a+12.5,d-10),(a+12.5,d)),[.5],1.1,0,2.9,'door'); W(((a+12.5,d-10),(a+12.5,d)),[.5],0.95,5.6,7.2)
    # materials/refinement

    s.band(a,a+12.5,d-10,d,4.65,5.05,off=0.2)
    s.box(a-0.3,a+0.15,d-10,d,5.0,5.45,mat='trim')
    s.steps(((a,d-10),(a,d)),0.32,w=1.8,top=0.55,n=3)
    # Stage 5: undocumented chimney removed above; red brick, white lintels, cornice returns
    W(((a,d-10),(a,d)),[.5],1.25,0,3.1,'door')
    for seg in [((a,d),(a+12.5,d)),((a+12.5,d-10),(a,d-10))]:
        W(seg,[.4,.7],1.0,1.1,3.6); s.seg((seg[0][0],seg[0][1]),(seg[1][0],seg[1][1]),3.62,3.88,'trim',0.12)
    s.box(a-0.45,a+0.2,d-10.2,d+0.2,4.95,5.55,mat='trim'); s.box(a+12.3,a+12.95,d-10.2,d+0.2,4.95,5.55,mat='trim')
    s.band(a,a+12.5,d-10,d,0.25,0.6,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, ridge 8.0 from photo; Overture ML 3.3 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
