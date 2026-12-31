#!/usr/bin/env python3
"""Peterson--Burr House (190 W. Main, Salina).
Evidence: Queen Anne-Eastlake central-block-with-projecting-bays house (c.1900): two-story frame on plastered stone foundation, double-tiered veranda wrapping northwest corner with lathe-turned columns/bargeboards, smaller west side porch, central pyramidal roof, gable over front (south) bay, segmental hip west bay, hip east bay, conical veranda tower roof, segmented conical cupola, 1/1 sash with leaded transoms. NPS Text Sec.7 + Photos viewed.
MATCH: Score 38.2 with margin, 1.8m, 173.4m2 12.7x14.0m at 190W Main corner. Strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="94000037"; NAME='Peterson--Burr House'; GERS="866f0f87-e52a-45e2-8ff1-a50d4f8ee036"
ANG=0; EAVE=6.4; TOTAL=11.0
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.5, 0.44, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-111.862743475, 38.9578317)
FOOTPRINTS=[
 {'gersId': '866f0f87-e52a-45e2-8ff1-a50d4f8ee036', 'version': 1, 'outline': [[-111.8628169, 38.9577699], [-111.8626721, 38.9577684], [-111.86267, 38.9578935], [-111.8628149, 38.957895], [-111.8628169, 38.9577699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000005000000e9fb5f6438f75bc0eecb3e34987a4340fc2a0a0536f75bc03592a927987a4340614f3bfc35f75bc086c613419c7a43401980fc5b38f75bc03f00a94d9c7a4340e9fb5f6438f75bc0eecb3e34987a4340",-111.862743475,38.9578317)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.4,6.4,-7.0,7.0  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        # openings with depth: dark inset box + trim sill/lintel (regular, aligned; arch = stepped head)
        (ax,ay),(bx,by)=seg; n,_L=s.B.outward(s.T(ax,ay),s.T(bx,by)); horiz=abs(bx-ax)>abs(by-ay)
        def bx_(cx,cy,ww,dep,hh0,hh1,mat):
            if horiz: s.box(cx-ww/2,cx+ww/2,cy-n[1]*0.03,cy+n[1]*dep,hh0,hh1,mat=mat)
            else: s.box(cx-n[0]*0.03,cx+n[0]*dep,cy-ww/2,cy+ww/2,hh0,hh1,mat=mat)
        for t in ts:
            cx,cy=ax+(bx-ax)*t,ay+(by-ay)*t
            bx_(cx,cy,w+0.26,0.2,h0-0.12,h0-0.02,'trim'); bx_(cx,cy,w+0.26,0.2,h1+0.02,h1+0.14,'trim')
            bx_(cx,cy,w,0.17,h0,h1,'accent' if kind=='door' else 'roof')
            if kind in ('arch','gothic'):
                bx_(cx,cy,w*0.62,0.17,h1-0.05,h1+w*0.3,'roof'); bx_(cx,cy,0.2,0.2,h1+w*0.18,h1+w*0.42,'trim')
            elif kind=='disc':
                bx_(cx,cy,w*0.66,0.19,h0+(h1-h0)*0.18,h1-(h1-h0)*0.18,'roof')
            else:
                bx_(cx,cy,w,0.19,(h0+h1)/2-0.04,(h0+h1)/2+0.04,'trim')

    s.box(a+0.65,b-0.65,c+0.65,d-0.65,0,0.7,mat='trim'); s.walls(a+1,b-1,c+1,d-1,0.7,6.4)  # plastered stone foundation, central block
    s.pyramid(0,0,5.9,6.4,6.4,9.6)
    s.walls(-2.4,2.4,c,c+1.5,0.7,6.4); s.roof_gable(-2.4,2.4,c,c+1.5,6.4,8.6,axis='v',over=0.4)  # front south bay
    s.walls(b-1,b,c+3,d-3,0.7,6.0); s.roof_hip(b-1,b,c+3,d-3,6.0,7.8,1.8,over=0.35)  # east bay
    s.cyl(a+1.2,d-1.2,1.75,0.7,6.8,seg=12); s.cone(a+1.2,d-1.2,2.2,6.8,9.6,seg=12)  # NW veranda tower, conical roof
    s.walls(a,a+1,c+3.2,d-3.2,0.7,5.9); s.roof_hip(a,a+1,c+3.2,d-3.2,5.9,7.4,1.5,over=0.32)  # west bay, segmental hip
    # identity: openings/features

    for seg in [((a+1,c+1),(b-1,c+1)),((b-1,d-1),(a+1,d-1))]:
        W(seg,[.18,.82],1.05,1.3,3.4); W(seg,[.18,.82],1.05,4.2,6.0)
    W(((-2.4,c),(2.4,c)),[.5],1.6,1.2,3.6); W(((-2.4,c),(2.4,c)),[.5],1.2,4.3,6.0)
    for seg in [((b,c+3),(b,d-3)),((a+1,d-1),(a+1,c+1))]:
        W(seg,[.3,.7],1.0,1.3,3.4); W(seg,[.3,.7],1.0,4.2,6.0)
    W(((a+1,d-1),(b-1,d-1)),[.35],1.1,0.8,3.0,'door')
    # materials/refinement

    # double-tiered veranda wrapping the northwest corner: L decks, turned columns, balcony rails
    for h0,h1 in [(0.55,0.82),(3.32,3.6),(6.12,6.4)]:
        s.box(a-0.25,a+3.7,d-1.15,d+0.25,h0,h1,mat='trim'); s.box(a-0.25,a+1.15,d-3.6,d+0.25,h0,h1,mat='trim')
    cols=[(a+0.05,d-0.05),(a+1.9,d-0.05),(a+3.45,d-0.05),(a+0.05,d-1.9),(a+0.05,d-3.35)]
    for u,v in cols:
        s.column(u,v,0.82,3.32,0.14); s.column(u,v,3.6,6.12,0.13)
    for h0 in (0.82,3.6):
        s.rail(((a+0.05,d-0.05),(a+3.45,d-0.05)),h0,h0+0.92,n=9)
        s.rail(((a+0.05,d-3.35),(a+0.05,d-0.05)),h0,h0+0.92,n=8)
    s.cyl(0,0,0.8,9.35,10.2,mat='trim',seg=8); s.cone(0,0,1.0,10.2,11.0,seg=8)  # segmented conical cupola
    s.band(a+1,b-1,c+1,d-1,3.65,3.9,off=0.1)  # floating chimney deleted (undocumented)
    s.steps(((a+1,d-1),(b-1,d-1)),0.35,w=1.8,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m two-story, pyramidal ridge/cupola to 11.0 from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
