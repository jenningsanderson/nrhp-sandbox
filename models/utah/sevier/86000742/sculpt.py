#!/usr/bin/env python3
"""Salina Municipal Building and Library (90 W. Main, Salina).
Evidence: Prairie School/Art Deco municipal building-library (1936-37): one-story rectangular brick box, flat roof, full basement, symmetrical design, abstract geometric stick-work at corners/above entrance/below roof edge, stone plastered foundation and curved stair to round-arch entrance, deep brown brick vs cream plaster panel with white stick-work. NPS Text Sec.7 + Photos viewed; facade south to Main St.
MATCH: Score 37.7 with margin, 2.3m, 261.5m2 at 90W Main. Strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="86000742"; NAME='Salina Municipal Building and Library'; GERS="1a92af3c-66b7-4d3b-87d2-46dfcc9f19c3"
ANG=0; EAVE=5.95; TOTAL=8.2
WALL=[0.41, 0.25, 0.19, 1]; ROOF=[0.58, 0.56, 0.52, 1]; ACCENT=[0.3, 0.2, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-111.8614579875, 38.957882325)
FOOTPRINTS=[
 {'gersId': '1a92af3c-66b7-4d3b-87d2-46dfcc9f19c3', 'version': 1, 'outline': [[-111.8615915, 38.9578018], [-111.8613185, 38.9578028], [-111.8613185, 38.9578919], [-111.8614334, 38.9578918], [-111.8614345, 38.9579418], [-111.8614875, 38.9579418], [-111.8614875, 38.9578939], [-111.8615925, 38.9578928], [-111.8615915, 38.9578018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000009000000bec0ac5024f75bc06486d73f997a4340253ca1d71ff75bc035023b48997a4340253ca1d71ff75bc039cda7339c7a4340a72b8eb921f75bc0a40dd1329c7a43405a492bbe21f75bc0563c3fd69d7a43406b9a779c22f75bc0563c3fd69d7a43406b9a779c22f75bc0dac46e449c7a4340a67ede5424f75bc07589343b9c7a4340bec0ac5024f75bc06486d73f997a4340",-111.8614579875,38.957882325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-11.6,12.1,-8.9,6.6  # footprint bbox in u/v metres about anchor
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

    s.box(a,b,c+2,d,0,1.3,mat='trim'); s.walls(a,b,c+2,d,1.3,5.6)
    s.walls(a,b,c+2,d,5.6,6.05)  # parapet
    for i in range(12): s.box(a+0.4+i*1.92,a+2.28+i*1.92,c+2.4,d-0.4,5.68,5.82,mat='roof')  # flat roof behind parapet
    s.band(a,b,c+2,d,5.98,6.16,mat='trim',off=0.2)  # coping
    # identity: openings/features

    W(((a,c+2),(b,c+2)),[.12,.24,.36,.64,.76,.88],1.05,2.2,4.6)
    W(((a,c+2),(b,c+2)),[.5],1.6,1.3,4.2,'arch')
    for seg in [((b,c+2),(b,d)),((a,d),(a,c+2)),((b,d),(a,d))]:
        W(seg,[.25,.5,.75],1.05,2.2,4.6); W(seg,[.35,.65],0.9,0.35,1.1)
    # materials/refinement

    s.band(a,b,c+2,d,4.72,5.62,mat='trim',off=0.1)  # cream plaster frieze panel, all elevations
    for u in (a+0.55,-6.5,-2.25,2.25,6.8,b-0.55):  # geometric stick-work drops, facade
        s.box(u-0.13,u+0.13,c+1.78,c+2.02,4.35,5.62,mat='trim')
    for v in (c+2.6,0.5,d-0.6):  # stick-work, end elevations
        s.box(a-0.22,a+0.02,v-0.13,v+0.13,4.35,5.62,mat='trim'); s.box(b-0.02,b+0.22,v-0.13,v+0.13,4.35,5.62,mat='trim')
    s.box(-1.7,1.7,c+1.72,c+2.02,4.55,5.45,mat='trim')  # panel above entrance
    s.chimney(b-2.5,d-1.5,5.5,8.2,1.05,mat='wall')  # tall brick chimney, rear (photo 2)
    s.steps(((a,c+2),(b,c+2)),0.5,w=3.6,top=1.35,n=7)  # broad curved-stair approximation
    s.box(-2.15,-1.75,c-0.4,c+2.0,0.4,1.75,mat='trim'); s.box(1.75,2.15,c-0.4,c+2.0,0.4,1.75,mat='trim')  # stair cheeks
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 5.6m incl. raised basement, chimney to 8.0; Overture ML 3.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
