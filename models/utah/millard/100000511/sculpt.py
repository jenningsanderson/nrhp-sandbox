#!/usr/bin/env python3
"""Callister, Thomas Clark and Millie, House (155 S 100 E, Fillmore).
Evidence: 1896 1.5-story asymmetrical brick central-block-with-projecting-bays, sandstone rubble foundation, primary west facade with covered porch + octagonal gazebo, projecting gabled semi-octagonal bay, side-gabled core + front cross gable, segmental-arch 1/1 windows vine-pattern headers, rear dormer + c.1950s SE addition, kitchen wing chimney. NPS Text Sec.7 + embedded photos viewed.
MATCH: Score 38.9 with margin, 1.1m, 209.5m2; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100000511"; NAME='Callister, Thomas Clark and Millie, House'; GERS="876bcb75-3b29-495d-977e-2a7d29e2b469"
ANG=0; EAVE=5.4; TOTAL=8.4
WALL=[0.62, 0.35, 0.27, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.32047850000001, 38.9657565)
FOOTPRINTS=[
 {'gersId': '876bcb75-3b29-495d-977e-2a7d29e2b469', 'version': 2, 'outline': [[-112.320418, 38.965666], [-112.320418, 38.965847], [-112.320539, 38.965847], [-112.320539, 38.965666], [-112.320418, 38.965666]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002fc37fba81145cc0f86d88f19a7b43402fc37fba81145cc048f8dedfa07b4340ec8502b683145cc048f8dedfa07b4340ec8502b683145cc0f86d88f19a7b43402fc37fba81145cc0f86d88f19a7b4340",-112.32047850000001,38.9657565)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.2,5.2,-10.0,10.0  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.6,mat='trim'); s.walls(a+2,b,c+1,d-1,0.6,5.4)
    s.roof_gable(a+2,b,c+1,d-1,5.4,8.4,axis='v',over=0.5)
    s.walls(a+1,b-1,d-4.5,d,0.6,5.0); s.roof_gable(a+1,b-1,d-4.5,d,5.0,7.6,axis='u',over=0.4)
    s.walls(a,a+2.6,c+2,c+6,0.6,4.6); s.cone(a+1.3,c+4,2.1,4.6,7.0,seg=8)
    # identity: openings/features

    W(((a+2,c+1),(a+2,d-1)),[.25,.55,.85],1.05,1.3,3.8); W(((a+2,c+1),(a+2,d-1)),[.4,.75],1.0,4.1,5.9)
    W(((a+2,c+1),(a+2,d-1)),[.68],1.15,0.6,3.4,'door')
    for seg in [((b,c+1),(b,d-1)),((a+2,d-1),(b,d-1)),((b,c+1),(a+2,c+1))]:
        W(seg,[.3,.7],1.0,1.3,3.8); W(seg,[.3,.7],1.0,4.1,5.9)
    W(((a,c+2),(a,c+6)),[.5],1.5,1.2,3.9,'arch')
    # materials/refinement

    s.roof_hip(a-0.3,a+3.2,d-5.5,d-0.3,3.4,4.4,1.1,over=0.3)
    s.cyl(a+0.6,d-1.2,1.5,0.6,3.4,seg=8); s.cone(a+0.6,d-1.2,1.9,3.4,5.2,seg=8)
    for v in (d-4.8,d-3.2): s.column(a+0.3,v,0.6,3.4,0.12)
    s.band(a+2,b,c+1,d-1,5.05,5.4,off=0.15)
    s.chimney(b-1.2,c+2.2,5.2,8.9,0.8,mat='accent'); s.chimney(0,d-2,5.0,8.5,0.8,mat='accent')
    s.dormer(b-0.8,0,'E',4.8,w=1.5,h=1.7,depth=1.4)
    s.steps(((a+2,c+1),(a+2,d-1)),0.68,w=1.7,top=0.6,n=3)
    # Stage 5: seated chimneys (above), bigger gazebo/bay, segmental-arch rhythm, rear dormer
    s.cyl(a+0.55,d-1.15,1.75,0.6,3.45,seg=8); s.cone(a+0.55,d-1.15,2.15,3.45,5.45,seg=8)
    s.rail(((a-0.9,d-2.4),(a-0.9,d+0.1)),0.6,1.5,n=8)
    W(((a,c+2),(a,c+6)),[.22,.78],0.95,1.2,3.9,'arch')
    for seg in [((a+2,c+1),(a+2,d-1)),((b,c+1),(b,d-1))]:
        W(seg,[.4,.7],0.95,1.3,3.8,'arch')
    s.band(a+2,b,c+1,d-1,3.85,4.1,mat='accent',off=0.12)
    s.dormer(b-0.8,-4.5,'E',4.8,w=1.4,h=1.6,depth=1.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m, ridge 8.4 from photos; Overture ML 4.2 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
