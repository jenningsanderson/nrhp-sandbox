#!/usr/bin/env python3
"""Kirk Hotel, The (57 West Vine St., Tooele).
Evidence: 1927-28 three-story brick/cement Kirk Hotel, Ashton & Evans, fireproof, ballroom top story, restaurant/coffee shop, converted apartments 1973. NPS Text/Photos NOT digitized; secondary evidence: three stories brick, corner at Main/Vine, photo alt-text three-story brick corner building. Regular hotel window rhythm inferred, labelled.
MATCH: Score 110.8 point-in named 'Kirk Hotel', 1092.6m2; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100004880"; NAME='Kirk Hotel, The'; GERS="40ef22c4-9929-43f6-9251-5d9b8b21ac48"
ANG=0; EAVE=10.4; TOTAL=11.6
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.30029872222222, 40.53029684444444)
FOOTPRINTS=[
 {'gersId': '40ef22c4-9929-43f6-9251-5d9b8b21ac48', 'version': 2, 'outline': [[-112.3005226, 40.5305102], [-112.3005255, 40.5301228], [-112.3003851, 40.5301207], [-112.3003851, 40.5303895], [-112.3002441, 40.5303852], [-112.3002526, 40.5301255], [-112.3001214, 40.5301282], [-112.3001264, 40.5303863], [-112.3001257, 40.5305032], [-112.3005226, 40.5305102]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000005ead24c33b135cc0e3981bc2e74344404d874ecf3b135cc0966e5c10db4344402a2d6d8239135cc060b7befeda4344402a2d6d8239135cc026529acde34344404994073337135cc0262488a9e34344407e62ae5637135cc048a30227db4344401a75633035135cc0fbd7a83ddb434440a32a5c4535135cc08c5fc2b2e34344401a8c6c4235135cc030366387e74344405ead24c33b135cc0e3981bc2e7434440",-112.30029872222222,40.53029684444444)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-19.2,15.0,-19.5,23.6  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,b,c,d,0,10.4); s.box(a-0.35,b+0.35,c-0.35,d+0.35,10.4,11.0,mat='roof')
    s.walls(a+8,b-8,c+10,d-10,10.4,11.6); s.box(a+7.7,b-7.7,c+9.7,d-9.7,11.6,11.9,mat='roof')
    # identity: openings/features

    W(((a,d),(b,d)),[.5],2.4,0,3.6,'door')
    W(((a,d),(b,d)),[.1,.24,.38,.62,.76,.9],1.7,0.8,3.6)
    for h0,h1 in [(4.3,6.5),(7.3,9.8)]:
        W(((a,d),(b,d)),[.09,.2,.31,.42,.58,.69,.8,.91],1.05,h0,h1)
        W(((b,c),(b,d)),[.12,.28,.44,.6,.76,.9],1.05,h0,h1)
        W(((a,d),(a,c)),[.12,.28,.44,.6,.76,.9],1.05,h0,h1)
        W(((b,c),(a,c)),[.15,.35,.55,.75,.9],1.05,h0,h1)
    # materials/refinement

    s.band(a,b,c,d,9.95,10.45,off=0.24); s.band(a,b,c,d,3.85,4.2,off=0.14)
    for u in (a+0.5,b-0.5):
        s.box(u-0.5,u+0.5,d-0.3,d+0.3,0,10.4,mat='accent')
    s.box(-3.2,3.2,d,d+2.2,3.7,4.05,mat='trim')
    for u in (-2.8,2.8): s.column(u,d+1.8,0,3.7,0.16)
    s.steps(((a,d),(b,d)),0.5,w=3.0,top=0.5,n=3)
    # Stage 5: regular 3-story hotel bays both street facades, parapet, corner entry, commercial base
    for h0,h1 in [(4.3,6.5),(7.3,9.8)]:
        W(((a,d),(b,d)),[.5],1.05,h0,h1); W(((b,c),(b,d)),[.2,.52,.84],1.05,h0,h1)
        W(((a,d),(a,c)),[.2,.52,.84],1.05,h0,h1)
    W(((b,c),(b,d)),[.14,.3,.46,.62,.78,.92],1.65,0.8,3.6)
    W(((a,d),(a,c)),[.14,.3,.46,.62,.78,.92],1.65,0.8,3.6)
    s.box(b-3.4,b+0.4,d-0.4,d+0.4,0,4.15,mat='accent'); W(((b-3.4,d+0.4),(b+0.4,d+0.4)),[.5],2.0,0,3.6,'door')
    s.band(a,b,c,d,10.35,10.95,mat='trim',off=0.26); s.band(a,b,c,d,6.75,7.05,mat='accent',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.4m three stories, parapet 11.6; Overture ML 6.2 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
