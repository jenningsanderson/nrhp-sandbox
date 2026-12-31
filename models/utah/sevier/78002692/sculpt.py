#!/usr/bin/env python3
"""Elsinore White Rock Schoolhouse (15 East 200 North, Elsinore).
Evidence: White limestone 2.5-story school, 35x76ft rectangle, full basement half out of ground, central entrance bay projects 14ft south with wide stair, entrance gable + square belfry, corner notches, bracketed cornice, double-hipped ends. NPS Text Sec.7 + photo viewed.
MATCH: Nearest 19.7m (score 20.3), 272.1m2 23.5x12.1m; 76ft length and 15E200N address converge. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="78002692"; NAME='Elsinore White Rock Schoolhouse'; GERS="1899b86a-0ca2-4652-92c9-3e1135a1e915"
ANG=0; EAVE=8.6; TOTAL=14.6
WALL=[0.89, 0.87, 0.81, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="ashlar"
ANCHOR=(-112.148103575, 38.68641755)
FOOTPRINTS=[
 {'gersId': '1899b86a-0ca2-4652-92c9-3e1135a1e915', 'version': 2, 'outline': [[-112.1479714, 38.6864715], [-112.1482398, 38.6864699], [-112.1482337, 38.686362], [-112.1479694, 38.6863668], [-112.1479714, 38.6864715]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("0103000000010000000500000093ef085d78095cc06b11514cde574340cc3dc9c27c095cc01d18e53ede574340916a33a97c095cc0cc9bc3b5da574340c273a55478095cc0b48707deda57434093ef085d78095cc06b11514cde574340",-112.148103575,38.68641755)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-11.8,11.7,-6.1,6.0  # footprint bbox in u/v metres about anchor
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

    s.box(a,b,c+3.6,d,0,1.4,mat='trim'); s.walls(a,b,c+3.6,d,1.4,8.6)  # main block, half-exposed basement
    s.roof_hip(a,b,c+3.6,d,8.6,11.0,4.5,over=0.6)
    s.box(-3.5,3.5,c,c+3.6,0,1.4,mat='trim'); s.walls(-3.5,3.5,c,c+3.6,1.4,8.6)  # entrance bay projects ~14ft south
    s.roof_gable(-3.5,3.5,c,c+3.6,8.6,10.8,axis='v',over=0.45,gable='trim')  # entrance gable/pediment
    for u in (a+0.35,b-0.35):  # corner notch piers
        s.box(u-0.35,u+0.35,c+3.25,c+3.95,1.4,8.6,mat='trim'); s.box(u-0.35,u+0.35,d-0.7,d,1.4,8.6,mat='trim')
    # identity: openings/features

    for seg in [((a,c+3.6),(-3.5,c+3.6)),((3.5,c+3.6),(b,c+3.6)),((b,d),(a,d))]:
        W(seg,[.25,.5,.75],1.35,2.0,4.2); W(seg,[.25,.5,.75],1.35,5.2,7.6); W(seg,[.25,.5,.75],1.0,0.35,1.2)
    for seg in [((b,c+3.6),(b,d)),((a,d),(a,c+3.6))]:
        W(seg,[.3,.7],1.2,2.0,4.2); W(seg,[.3,.7],1.2,5.2,7.6)
    W(((-3.5,c),(3.5,c)),[.5],1.9,1.0,3.9,'arch'); W(((-3.5,c),(3.5,c)),[.5],1.5,5.4,7.9,'arch'); W(((-3.5,c),(3.5,c)),[.5],0.8,9.0,10.2,'arch')
    # materials/refinement

    s.band(a,b,c+3.6,d,8.1,8.6,off=0.28); s.brackets(((a,c+3.35),(b,c+3.35)),8.1,n=14)
    s.band(a,b,c+3.6,d,4.55,4.85,off=0.12); s.band(-3.5,3.5,c,c+3.6,4.55,4.85,off=0.12)
    # square belfry directly over entrance bay: arched stage + tiered pyramidal cap
    s.box(-1.55,1.55,c+0.25,c+3.35,10.3,11.0,mat='trim'); s.walls(-1.3,1.3,c+0.5,c+3.1,11.0,12.55,mat='trim')
    for seg in [((-1.3,c+0.5),(1.3,c+0.5)),((1.3,c+3.1),(-1.3,c+3.1)),((1.3,c+0.5),(1.3,c+3.1)),((-1.3,c+3.1),(-1.3,c+0.5))]:
        W(seg,[.5],1.15,11.2,12.5,'arch')
    s.box(-1.65,1.65,c+0.15,c+3.45,12.55,12.8,mat='trim'); s.pyramid(0,c+1.8,1.45,1.45,12.8,14.35); s.column(0,c+1.8,14.25,14.6,0.05)
    s.chimney(b-3,d-1.5,9.2,11.8,0.9,mat='accent')
    s.steps(((-3.5,c),(3.5,c)),0.5,w=3.2,top=1.1,n=6)  # wide entrance stair
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m (basement+2 stories), hip ridge 11.0, belfry to 14.0 from photo; Overture height 6.9 rejected as ML eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
