#!/usr/bin/env python3
"""Johnson, Martin, House (45 W. 400 South, Glenwood).
Evidence: 1.5-story adobe Type IIB pair-house (c.1884), two rooms deep, gabled T section with front bay window perpendicular to main house, Gothic Revival cross gable asymmetrically over main entrance, Doric porch columns, plain gable cornice returns, scroll-cut bargeboards, pedimented window heads. NPS Text Sec.7 + photo viewed; facade taken as north to 400 South.
MATCH: Point-in-footprint, score 90, 166.9m2 14.2x12.2m at 45W400S. Strong match; facade orientation inferred from address.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="82001757"; NAME='Johnson, Martin, House'; GERS="0e9ce1ed-9de4-4d81-8992-03223efd8363"
ANG=0; EAVE=3.6; TOTAL=6.8
WALL=[0.81, 0.71, 0.57, 1]; ROOF=[0.36, 0.31, 0.26, 1]; ACCENT=[0.48, 0.38, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-111.9910385, 38.7573208)
FOOTPRINTS=[
 {'gersId': '0e9ce1ed-9de4-4d81-8992-03223efd8363', 'version': 5, 'outline': [[-111.9911175, 38.7572658], [-111.9909565, 38.7572678], [-111.9909595, 38.7573758], [-111.9911205, 38.7573738], [-111.9911175, 38.7572658]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000005000000923f18786eff5bc08cb0f215ee6043408dd0cfd46bff5bc02da8b926ee604340460a65e16bff5bc013e4b1b0f16043404a79ad846eff5bc073ecea9ff1604340923f18786eff5bc08cb0f215ee604340",-111.9910385,38.7573208)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.1,7.1,-6.1,6.1  # footprint bbox in u/v metres about anchor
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

    s.walls(a,b,c+2,d-1,0,3.6); s.roof_gable(a,b,c+2,d-1,3.6,6.4,axis='u',over=0.45)
    s.walls(0.5,4.5,d-1,d+0.6,0,3.6); s.roof_gable(0.5,4.5,d-1,d+0.6,3.6,6.1,axis='v',over=0.4,gable='trim')  # front bay section, perpendicular to main house
    s.band(a,b,c+2,d-1,0,0.6,mat='trim',off=0.08)  # stone foundation band
    s.walls(a+1,a+5,c,c+2,0,2.9); s.roof_shed_v(a+1,a+5,c,c+2,2.6,3.4,over=0.3)  # rear lean-to
    # identity: openings/features

    W(((a,d-1),(0.5,d-1)),[.3,.7],0.95,1.1,2.9); W(((4.5,d-1),(b,d-1)),[.5],0.95,1.1,2.9)
    W(((0.5,d+0.6),(4.5,d+0.6)),[.5],1.7,0.85,3.05); W(((0.5,d+0.6),(4.5,d+0.6)),[.5],1.1,4.0,5.5)  # bay window + upper bay door
    W(((4.5,d-1),(4.5,d+0.6)),[.5],0.95,0.95,2.95); W(((0.5,d+0.6),(0.5,d-1)),[.5],0.95,0.95,2.95)
    s.box(0.35,4.65,d+0.35,d+1.15,3.25,3.5,mat='trim'); s.rail(((0.5,d+1.0),(4.5,d+1.0)),3.5,4.35,n=9)  # balcony over bay
    W(((a,d-1),(b,d-1)),[.62],1.05,0.1,2.7,'door')
    for seg in [((b,c+2),(b,d-1)),((a,d-1),(a,c+2)),((b,c+2),(a,c+2))]:
        W(seg,[.22,.5,.78],0.95,1.05,2.95)  # regular sash, side/rear elevations
    # materials/refinement

    # Gothic Revival cross gable asymmetrically over entrance, seated into main roof
    s.walls(-1.7,0.5,d-1.9,d+0.35,3.4,5.1,mat='trim'); s.roof_gable(-1.7,0.5,d-1.9,d+0.35,5.1,6.8,axis='v',over=0.35,gable='trim')
    W(((-1.7,d+0.35),(0.5,d+0.35)),[.5],0.8,4.0,5.0,'gothic')
    s.box(-2.3,0.9,d-0.25,d+1.0,2.95,3.22,mat='trim'); s.roof_shed_v(-2.3,0.9,d-0.25,d+1.0,3.55,3.22,over=0.18)  # Doric porch
    for u in (-2.0,0.6): s.column(u,d+0.75,0.15,2.95,0.19)
    for u in (-5.6,-3.4,5.9): s.box(u-0.65,u+0.65,d-1.22,d-0.92,2.98,3.22,mat='trim')  # pedimented window heads
    s.band(a,b,c+2,d-1,3.32,3.6,off=0.18); s.chimney(a+2.5,0.6,5.5,7.1,0.7,mat='accent')  # cornice returns; chimney on ridge
    s.steps(((a,d-1),(b,d-1)),0.62,w=1.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m 1.5-story, ridge 6.4, cross gable 6.8 from photo; Overture ML 4.8 between eave/ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
