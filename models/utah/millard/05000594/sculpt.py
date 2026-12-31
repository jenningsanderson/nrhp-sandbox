#!/usr/bin/env python3
"""George Hotel (100 N. Main, Kanosh).
Evidence: c.1887 1.5-story T-shaped crosswing random sandstone ashlar, primary section faces west to Main, rear wing centered east, symmetrical tripartite west facade, central entrance with stained-glass transom, semi-octagonal bay windows flanking, dentillated cornice, gabled dormers, 2/2 sash heavy stone headers, brick chimneys at gable apexes. NPS Text Sec.7 + Photos viewed.
MATCH: REASSIGNED: top candidate f14d13de 13.8m2 sliver rejected; chosen 84705401 (36.0m, 151.5m2) outline is exactly T-plan: west N-S block + centered east rear wing, size/plan convergence with Sec.7; NRHP point 35m SW in street. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="05000594"; NAME='George Hotel'; GERS="84705401-fcd2-431e-9d20-d38adb81cdb9"
ANG=0; EAVE=5.6; TOTAL=8.2
WALL=[0.74, 0.58, 0.4, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.55, 0.3, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-112.4373113375, 38.8017618625)
FOOTPRINTS=[
 {'gersId': '84705401-fcd2-431e-9d20-d38adb81cdb9', 'version': 1, 'outline': [[-112.4373138, 38.8018196], [-112.4373942, 38.8018215], [-112.4373987, 38.8017057], [-112.4373102, 38.8017037], [-112.4373093, 38.8017276], [-112.4372262, 38.8017256], [-112.4372236, 38.8017945], [-112.4373147, 38.8017967], [-112.4373138, 38.8018196]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ba4505f3fc1b5cc05aa54f06a2664340721d3e44fe1b5cc066dd3f16a266434007f41d57fe1b5cc02642d94a9e66434043cdebe3fc1b5cc0854a123a9e664340256f25e0fc1b5cc079268f029f664340147d9983fb1b5cc0d82ec8f19e66434085c2b178fb1b5cc06ccec133a1664340d8a3cbf6fc1b5cc036453646a1664340ba4505f3fc1b5cc05aa54f06a2664340",-112.4373113375,38.8017618625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.6,7.6,-6.4,6.6  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,a+7.6,c,d,0,5.6); s.roof_gable(a,a+7.6,c,d,5.6,8.2,axis='v',over=0.5)
    s.walls(a+7.6,b,c+2.4,d-2.6,0,5.0); s.roof_gable(a+7.6,b,c+2.4,d-2.6,5.0,7.4,axis='u',over=0.45)
    # identity: openings/features

    W(((a,c),(a,d)),[.5],1.4,0,3.2,'door'); W(((a,c),(a,d)),[.5],1.2,4.0,6.2)
    for t in (.18,.82):
        W(((a,c),(a,d)),[t],1.7,0.9,3.6); W(((a,c),(a,d)),[t],1.0,4.0,6.0)
    for seg in [((a+7.6,d-2.6),(b,d-2.6)),((b,c+2.4),(a+7.6,c+2.4))]:
        W(seg,[.3,.7],1.0,1.2,3.6); W(seg,[.3,.7],1.0,4.0,5.8)
    W(((b,c+2.4),(b,d-2.6)),[.5],1.0,1.2,3.6); W(((b,c+2.4),(b,d-2.6)),[.5],1.0,4.0,5.8)
    W(((a+7.6,c),(a+7.6,d)),[.12,.88],1.0,1.2,3.6)
    # materials/refinement

    s.band(a,a+7.6,c,d,5.25,5.6,off=0.18)
    for v in (c+2.2,d-2.2): s.cyl(a+0.4,v,1.15,0.4,3.9,seg=6); s.cone(a+0.4,v,1.35,3.9,4.6,seg=6)
    s.dormer(a+3.8,c+3.2,'S',4.6,w=1.4,h=1.7,depth=1.4); s.dormer(a+3.8,d-3.2,'N',4.6,w=1.4,h=1.7,depth=1.4)
    s.chimney(a+3.8,c+0.6,7.4,8.8,0.85,mat='accent'); s.chimney(a+3.8,d-0.6,7.4,8.8,0.85,mat='accent'); s.chimney(b-0.6,0,6.8,8.2,0.85,mat='accent')
    s.steps(((a,c),(a,d)),0.5,w=1.8,top=0.5,n=3)
    # Stage 5: tripartite west facade, bigger semi-octagonal bays, dormers, dentil cornice
    W(((a,c),(a,d)),[.5],1.25,3.25,3.95)  # stained-glass transom over central door
    for v in (c+2.2,d-2.2):
        s.cyl(a+0.35,v,1.35,0.35,4.0,seg=6); s.cone(a+0.35,v,1.55,4.0,4.85,seg=6)
        W(((a-0.95,v-0.9),(a-0.95,v+0.9)),[.5],1.15,1.0,3.6)
    s.band(a,a+7.6,c,d,4.95,5.3,mat='accent',off=0.2); s.brackets(((a-0.15,c),(a-0.15,d)),5.25,n=16)
    s.dormer(a+3.8,c+1.6,'S',4.7,w=1.25,h=1.55,depth=1.3); s.dormer(a+3.8,d-1.6,'N',4.7,w=1.25,h=1.55,depth=1.3)
    for seg in [((a+7.6,d-2.6),(b,d-2.6)),((b,c+2.4),(a+7.6,c+2.4))]: W(seg,[.5],0.95,1.2,3.6)
    s.steps(((a,c),(a,d)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m, ridge 8.2 from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
