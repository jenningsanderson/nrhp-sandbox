#!/usr/bin/env python3
"""Salina Presbyterian Church (204 S. 1st East, Salina).
Evidence: 1884 Crosby Memorial Chapel: one-story gable-roofed native stone church, rough-faced coursed ashlar, wooden three-part belfry atop symmetrical east front gable, single central entrance flanked by two windows, four tall shuttered windows north/south, shed-roofed frame rear (west) addition, two brick ridge chimneys, crossed bargeboards. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 16.2m (score 23.8), 164.6m2 20.0x8.7m E-W trace; east-front nave axis and address converge. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003967"; NAME='Salina Presbyterian Church'; GERS="51e92740-069e-48c6-b1af-1fecd082a855"
ANG=0; EAVE=4.8; TOTAL=12.5
WALL=[0.81, 0.75, 0.65, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.4, 0.32, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-111.858598475, 38.95455775)
FOOTPRINTS=[
 {'gersId': '51e92740-069e-48c6-b1af-1fecd082a855', 'version': 2, 'outline': [[-111.858712, 38.9545973], [-111.8587142, 38.9545223], [-111.858485, 38.9545182], [-111.8584827, 38.9545932], [-111.858712, 38.9545973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000005000000b22b2d23f5f65bc0ca2c8c3e307a43401767672cf5f65bc0bfe666c92d7a4340d2c6116bf1f65bc0e93702a72d7a4340a22b6c61f1f65bc0f37d271c307a4340b22b2d23f5f65bc0ca2c8c3e307a4340",-111.858598475,38.95455775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-10.0,10.0,-4.4,4.4  # footprint bbox in u/v metres about anchor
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

    s.walls(a+4,b,c,d,0,4.8); s.roof_gable(a+4,b,c,d,4.8,7.4,axis='u',over=0.45)  # stone nave
    s.walls(a,a+4,c+0.6,d-0.6,0,3.2,mat='trim'); s.roof_shed_u(a,a+4,c+0.6,d-0.6,2.7,3.7,over=0.3)  # frame rear shed addition
    # identity: openings/features

    for seg in [((a+4,d),(b,d)),((b,c),(a+4,c))]:
        W(seg,[.16,.39,.61,.84],1.1,1.35,4.3,'arch')  # four tall shuttered windows each side
    W(((b,c),(b,d)),[.5],1.2,0,3.0,'arch'); W(((b,c),(b,d)),[.18,.82],1.0,1.4,4.2,'arch')  # central east entrance flanked by windows
    W(((a,c+0.6),(a,d-0.6)),[.5],0.9,1.1,2.6)
    # materials/refinement

    s.band(a+4,b,c,d,4.5,4.8,off=0.14)
    # three-part belfry on east gable: base, open arched stage, tall steep spire + weathervane
    s.pyramid(b-1.8,0,1.95,1.95,6.8,8.25,mat='roof')
    s.walls(b-2.9,b-0.7,-1.1,1.1,8.25,9.8,mat='trim')
    for seg in [((b-2.9,-1.1),(b-0.7,-1.1)),((b-0.7,1.1),(b-2.9,1.1)),((b-0.7,-1.1),(b-0.7,1.1)),((b-2.9,1.1),(b-2.9,-1.1))]:
        W(seg,[.5],1.1,8.45,9.75,'arch')
    s.box(b-3.15,b-0.45,-1.35,1.35,9.8,10.05,mat='trim'); s.pyramid(b-1.8,0,1.55,1.55,10.05,12.1)
    s.column(b-1.8,0,12.0,12.5,0.05)  # finial/weathervane
    s.box(b-0.05,b+0.16,-0.11,0.11,5.3,7.3,mat='trim'); s.box(b-0.05,b+0.16,-1.5,1.5,6.15,6.38,mat='trim')  # crossed bargeboards
    for u in (a+6.6,a+10.2,a+13.8,a+17.4):  # shutters, south windows
        s.box(u-1.05,u-0.62,c-0.18,c+0.02,1.45,4.2,mat='accent'); s.box(u+0.62,u+1.05,c-0.18,c+0.02,1.45,4.2,mat='accent')
    s.chimney(b-4.4,0,6.8,8.25,0.55,mat='accent'); s.chimney(a+4.8,0,6.8,8.25,0.55,mat='accent')  # ridge chimneys, seated
    s.steps(((b,c),(b,d)),0.5,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m, ridge 7.4, belfry to 12.0 from photo; Overture ML 3.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
