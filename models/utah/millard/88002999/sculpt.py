#!/usr/bin/env python3
"""Scipio Town Hall (UT 63, Scipio).
Evidence: 1935 one-story brick PWA Moderne Scipio Town Hall, stylized classicism, narrow vertical side window bays divided low-relief pilasters, rock-work flat bay south, late-1940s brick entrance pavilion parapeted flat roof, small entrance flanked narrow windows, raised diamond panel above doorway. NPS Text Sec.7 + Photos viewed.
MATCH: Score 48.5 margin small over named 5bff7010 'Scipio Town Hall' 845m2 rejected as later larger town hall/school mass east; chosen 5336e02d 178.8m2 23x9m named museum = original hall. Rejection evidence recorded; identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="88002999"; NAME='Scipio Town Hall'; GERS="5336e02d-6fa0-43e0-b7f2-65b037497570"
ANG=0; EAVE=4.4; TOTAL=5.8
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.72, 0.64, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-112.10422666666666, 39.24597757777778)
FOOTPRINTS=[
 {'gersId': '5336e02d-6fa0-43e0-b7f2-65b037497570', 'version': 1, 'outline': [[-112.1041472, 39.245978], [-112.1041475, 39.2459999], [-112.1041938, 39.2459994], [-112.1041941, 39.2460159], [-112.1044129, 39.2460138], [-112.1044117, 39.245937], [-112.1041928, 39.2459391], [-112.1041931, 39.2459573], [-112.1041469, 39.2459578], [-112.1041472, 39.245978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000147e0459aa065cc08bc404357c9f4340739d465aaa065cc0dea8baec7c9f43408bdc781cab065cc0f6ea88e87c9f4340eafbba1dab065cc0e465f2727d9f4340f4b171b3ae065cc0aeae54617d9f4340773469aeae065cc02cf015dd7a9f4340a31e4718ab065cc062a7b3ee7a9f4340023e8919ab065cc032db5f877b9f4340b55ec257aa065cc01a99918b7b9f4340147e0459aa065cc08bc404357c9f4340",-112.10422666666666,39.24597757777778)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-16.1,6.9,-4.5,4.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+3,b,c,d,0,4.4); s.box(a+2.65,b+0.35,c-0.35,d+0.35,4.4,4.85,mat='roof')  # flat parapeted roof (Stage 5)
    s.walls(a,a+3,c+1.5,d-1.5,0,4.0); s.box(a-0.3,a+3.3,c+1.2,d-1.8,4.0,4.45,mat='roof')
    # identity: openings/features

    W(((a,c+1.5),(a,d-1.5)),[.5],1.3,0,2.9,'door'); W(((a,c+1.5),(a,d-1.5)),[.18,.82],0.65,1.0,3.4)
    for seg in [((a+3,d),(b,d)),((b,c),(a+3,c))]: W(seg,[.16,.36,.56,.76,.92],0.8,1.2,3.8)
    W(((b,c),(b,d)),[.5],1.1,1.2,3.6)
    # materials/refinement

    s.band(a+3,b,c,d,4.05,4.45,off=0.16); s.band(a,a+3,c+1.5,d-1.5,3.7,4.05,off=0.14)
    for t in [.08,.28,.48,.68,.88]:
        u=a+3+(b-a-3)*t; s.box(u-0.32,u+0.32,d-0.2,d+0.25,0,4.4,mat='accent'); s.box(u-0.32,u+0.32,c-0.25,c+0.2,0,4.4,mat='accent')
    s.pyramid(a-0.1,0,0.12,0.85,3.35,4.25,mat='trim')
    s.box(b-5,b-1.5,c-1.2,c+0.4,0,3.2,mat='trim')
    s.steps(((a,c+1.5),(a,d-1.5)),0.5,w=1.9,top=0.5,n=3)
    # Stage 5: flat parapet (above), entrance pavilion + diamond, rock bay, vertical bays
    s.walls(a-0.5,a+3.2,c+1.2,d-1.2,0,4.35); s.box(a-0.85,a+3.5,c+0.9,d-0.9,4.35,4.8,mat='roof')
    W(((a-0.5,c+1.2),(a-0.5,d-1.2)),[.5],1.35,0,3.0,'door'); W(((a-0.5,c+1.2),(a-0.5,d-1.2)),[.16,.84],0.62,1.0,3.5)
    s.pyramid(a-0.62,0,0.14,0.8,3.3,4.2,mat='trim')
    for seg in [((a+3,d),(b,d)),((b,c),(a+3,c))]: W(seg,[.26,.46,.66,.84],0.75,1.2,3.8)
    s.box(b-5.2,b-1.3,c-1.35,c+0.35,0,3.35,mat='accent'); W(((b-5.2,c-1.35),(b-1.3,c-1.35)),[.3,.7],0.85,1.1,2.9)
    s.band(a+3,b,c,d,4.35,4.8,mat='trim',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m, parapet 5.8 from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
