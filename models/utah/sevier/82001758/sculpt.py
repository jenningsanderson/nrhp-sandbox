#!/usr/bin/env python3
"""Simonsen, Soren, House (55 W. 200 North, Monroe).
Evidence: 1.5-story brick Type II pair-house, three-bay facade, paired internal chimneys, central shingled cross gable with flared pent, Greek-return side gables, decorative brick relieving arches, rear T extension, later hipped-roof front porch on tapering bungalow piers. NPS Text Sec.7 + photo viewed; facade south to 200 North.
MATCH: Nearest 8.8m (score 31.2), 94.4m2 12.5x7.9m; pair-house size and address converge. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="82001758"; NAME='Simonsen, Soren, House'; GERS="fd58a64a-d994-46c4-bf98-f99d3833ccc7"
ANG=0; EAVE=3.8; TOTAL=6.7
WALL=[0.56, 0.31, 0.25, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.32, 0.22, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-112.12282445, 38.6348987)
FOOTPRINTS=[
 {'gersId': 'fd58a64a-d994-46c4-bf98-f99d3833ccc7', 'version': 2, 'outline': [[-112.1227524, 38.634932], [-112.1228945, 38.6349345], [-112.1228965, 38.6348654], [-112.1227544, 38.6348629], [-112.1227524, 38.634932]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("010300000001000000050000005ae0e12cdb075cc08997a77345514340ee96e480dd075cc0124da08845514340be124889dd075cc0552ef944435143402b5c4535db075cc0cc780030435143405ae0e12cdb075cc08997a77345514340",-112.12282445,38.6348987)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.3,6.3,-4.0,4.0  # footprint bbox in u/v metres about anchor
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

    s.walls(a,b,c+1.2,d,0,3.8); s.roof_gable(a,b,c+1.2,d,3.8,6.2,axis='u',over=0.45)
    s.walls(-2.2,2.2,d-2.2,d,0,3.2)  # rear T extension absorbed in trace depth
    # identity: openings/features

    W(((a,c+1.2),(b,c+1.2)),[.14,.36,.64,.86],1.0,1.15,3.05)  # rectangular sash, three-bay facade
    W(((a,c+1.2),(b,c+1.2)),[.5],1.1,0.15,2.8,'door')
    for u in (-4.53,-1.76,1.76,4.53): s.box(u-0.68,u+0.68,c+0.95,c+1.28,3.08,3.34,mat='accent')  # decorative brick relieving arches
    for seg in [((b,c+1.2),(b,d)),((a,d),(a,c+1.2)),((b,d),(a,d))]:
        W(seg,[.3,.7],0.95,1.15,3.05)
    # materials/refinement

    s.walls(-2.2,2.2,c+0.7,c+3.2,3.7,4.9,mat='roof')  # shingled central cross gable
    s.roof_gable(-2.4,2.4,c+0.4,c+3.4,4.9,6.6,axis='v',over=0.38,gable='roof')
    s.roof_hip(-2.7,2.7,c+0.25,c+1.6,4.55,4.95,0.9,over=0.25)  # flared pent
    W(((-2.2,c+0.7),(2.2,c+0.7)),[.38,.62],0.85,4.0,5.15)  # paired gable window
    s.box(-3.5,3.5,c-1.0,c+1.25,0.1,0.38,mat='trim')  # porch deck
    s.roof_hip(-3.5,3.5,c-1.0,c+1.35,3.1,3.85,1.3,over=0.32)  # hipped front porch
    for u in (-3.15,3.15):  # tapering bungalow piers, correct scale
        s.box(u-0.34,u+0.34,c-0.95,c-0.3,0.38,1.5,mat='trim'); s.box(u-0.24,u+0.24,c-0.88,c-0.37,1.5,3.1,mat='trim')
    s.rail(((-3.15,c-0.72),(-0.95,c-0.72)),0.45,1.35,n=6); s.rail(((0.95,c-0.72),(3.15,c-0.72)),0.45,1.35,n=6)
    s.box(-3.4,3.4,c-0.95,c-0.78,0.05,0.42,mat='trim')  # lattice skirt
    s.band(a,b,c+1.2,d,3.55,3.82,off=0.2)  # Greek-return eaves
    s.chimney(-2.6,0.6,5.4,6.7,0.55,mat='wall'); s.chimney(2.6,0.6,5.4,6.7,0.55,mat='wall')  # paired internal chimneys on ridge
    s.steps(((a,c-0.9),(b,c-0.9)),0.5,w=1.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m, ridge 6.2, cross gable 6.6 from photo; Overture ML 2.1 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
