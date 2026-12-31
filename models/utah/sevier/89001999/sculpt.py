#!/usr/bin/env python3
"""US Post Office--Richfield Main (93 N. Main, Richfield).
Evidence: Neo-Classical post office: two-story brick on raised basement, symmetrical five-bay east facade, three round-arch central bays (centered entry, Palladian windows), flat-arch end windows, paired upper windows, sandstone water table/belt/coping/entablature, granite entry steps, flat roof, small rear addition. NPS Text Sec.7 + Photos viewed.
MATCH: Point-in, score 90, name 'Richfield Post Office', 397.9m2 at 93N Main. Strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="89001999"; NAME='US Post Office--Richfield Main'; GERS="7bc80b6d-13c1-4c41-a80b-6c75d7a266b4"
ANG=0; EAVE=8.6; TOTAL=9.2
WALL=[0.57, 0.31, 0.25, 1]; ROOF=[0.58, 0.56, 0.52, 1]; ACCENT=[0.3, 0.2, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-112.0851389, 38.76922243333333)
FOOTPRINTS=[
 {'gersId': '7bc80b6d-13c1-4c41-a80b-6c75d7a266b4', 'version': 3, 'outline': [[-112.0850186, 38.7691444], [-112.0850208, 38.7693452], [-112.0852423, 38.7693438], [-112.0852405, 38.7691786], [-112.0851558, 38.7691791], [-112.0851554, 38.7691435], [-112.0850186, 38.7691444]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("010300000001000000070000004fa3daf170055cc066f3dd5273624340b4de14fb70055cc0d3aa4ce77962434018af1e9c74055cc0b0308edb79624340dcf2919474055cc03be4c171746243402404503173055cc024a2f37574624340fb84a22f73055cc02a37514b736243404fa3daf170055cc066f3dd5273624340",-112.0851389,38.76922243333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-9.0,10.4,-8.7,13.6  # footprint bbox in u/v metres about anchor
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

    s.box(a+2,b,c,d,0,1.6,mat='trim'); s.walls(a+2,b,c,d,1.6,8.6)
    s.walls(a+2,b,c,d,8.6,9.02)  # parapet
    for i in range(11): s.box(a+2.4+i*1.55,a+3.92+i*1.55,c+0.4,d-0.4,8.72,8.86,mat='roof')  # flat roof behind parapet
    s.walls(a,a+2,c+3,d-3,0,4.2); s.walls(a,a+2,c+3,d-3,4.2,4.55)
    s.box(a+0.25,a+1.8,c+3.25,d-3.25,4.32,4.46,mat='roof')  # rear addition, flat roof + parapet
    # identity: openings/features

    for vc in (-1.56,2.45,6.46): s.box(b-0.03,b+0.06,vc-1.4,vc+1.4,1.5,5.6,mat='trim')  # sandstone arch surrounds
    W(((b,c),(b,d)),[.5],1.9,1.6,5.4,'arch')  # centred entry, three round-arch central bays
    W(((b,c),(b,d)),[.32,.68],2.1,1.9,5.4,'arch')
    W(((b,c),(b,d)),[.265,.375,.625,.735],0.6,2.1,4.6)  # Palladian sidelights
    W(((b,c),(b,d)),[.1,.9],1.2,2.2,4.9)  # flat-arch end windows
    W(((b,c),(b,d)),[.27,.37,.5,.63,.73],1.05,6.5,8.15); W(((b,c),(b,d)),[.1,.9],1.05,6.5,8.15)  # paired upper windows, full size
    for seg in [((a+2,d),(b,d)),((b,c),(a+2,c))]:
        W(seg,[.25,.5,.75],1.05,2.4,4.9,'arch'); W(seg,[.25,.5,.75],0.95,6.6,8.1)
    # materials/refinement

    s.band(a+2,b,c,d,1.55,1.98,mat='trim',off=0.2)  # sandstone water table
    s.band(a+2,b,c,d,5.72,6.28,mat='trim',off=0.24)  # belt course
    s.band(a+2,b,c,d,8.28,8.92,mat='trim',off=0.28)  # entablature + coping
    W(((b,c),(b,d)),[.41,.59],0.7,6.8,7.5,'disc')  # medallions
    W(((a,c+3),(a,d-3)),[.3,.5,.7],0.95,1.6,3.6)  # rear addition openings
    s.steps(((b,c),(b,d)),0.5,w=3.2,top=1.65,n=7)  # granite entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m incl. raised basement + shortened second story, parapet 9.2 from photo; Overture ML 4.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
