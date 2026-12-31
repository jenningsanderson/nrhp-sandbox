#!/usr/bin/env python3
"""Sevier Ward Church (E of Sevier U.S. 89, Sevier).
Evidence: 1928-29 LDS ward church: white-painted rough-faced ashlar, split-level raised ground floor + full basement, rectangular gable-roofed temple-like central mass with return cornices, extending gabled east pavilion (Greek returns, fanlight, diamond window, round-arch doorway) and similar south pavilion, five round-arch windows north, three south. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 15.5m (score 24.5), 193.6m2 16.0x14.8m trace east of Sevier on US-89; pavilion massing size converges. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003969"; NAME='Sevier Ward Church'; GERS="e0f59a5e-ec43-4560-be09-4f322db234ad"
ANG=0; EAVE=5.8; TOTAL=9.5
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="ashlar"
ANCHOR=(-112.25017366666667, 38.5954269)
FOOTPRINTS=[
 {'gersId': 'e0f59a5e-ec43-4560-be09-4f322db234ad', 'version': 2, 'outline': [[-112.250258, 38.5953716], [-112.2501776, 38.5953738], [-112.2501789, 38.595404], [-112.2500798, 38.5954066], [-112.2500841, 38.5955051], [-112.2502636, 38.5955003], [-112.250258, 38.5953716]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000007000000fe63213a04105cc0cd7bf722354c4340468ce8e802105cc097f26b35354c43408d695cee02105cc02cf4c132364c4340f998b44e01105cc049699148364c4340f9afbd6001105cc0f48cd882394c434045589e5104105cc00ca1945a394c4340fe63213a04105cc0cd7bf722354c4340",-112.25017366666667,38.5954269)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.8,8.2,-6.1,8.6  # footprint bbox in u/v metres about anchor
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

    s.box(a,b-2.5,c+2.5,d,0,1.2,mat='trim'); s.walls(a,b-2.5,c+2.5,d,1.2,5.8)
    s.roof_gable(a,b-2.5,c+2.5,d,5.8,8.6,axis='u',over=0.5)  # central temple mass
    s.walls(b-2.5,b,0.5,5.5,1.2,5.0); s.roof_gable(b-2.5,b,0.5,5.5,5.0,7.0,axis='u',over=0.4,gable='trim')  # east pavilion, pedimented gable
    s.walls(a+1,a+6,c,c+2.5,1.2,5.0); s.roof_gable(a+1,a+6,c,c+2.5,5.0,6.8,axis='v',over=0.4,gable='trim')  # south pavilion
    # identity: openings/features

    W(((a,d),(b-2.5,d)),[.14,.32,.5,.68,.86],1.05,2.2,4.9,'arch')
    W(((a+6,c+2.5),(b-2.5,c+2.5)),[.2,.5,.8],1.05,2.2,4.9,'arch')
    W(((b,0.5),(b,5.5)),[.5],1.5,1.2,4.2,'arch'); W(((b,0.5),(b,5.5)),[.5],0.65,5.4,6.1,'disc')
    W(((a+1,c),(a+6,c)),[.5],1.4,1.2,4.1,'arch')
    for seg in [((a,d),(b-2.5,d)),((a+6,c+2.5),(b-2.5,c+2.5))]:
        W(seg,[.25,.5,.75],0.9,0.25,1.05)
    # materials/refinement

    s.band(a,b-2.5,c+2.5,d,5.4,5.8,off=0.26)  # return cornice, temple mass
    s.band(b-2.5,b,0.5,5.5,4.62,5.0,off=0.22); s.band(a+1,a+6,c,c+2.5,4.62,5.0,off=0.22)  # Greek returns, pavilions
    s.chimney(a+0.7,3.55,7.9,9.5,0.85,mat='accent')  # chimney seated on ridge at west end (photo)
    s.steps(((b,0.5),(b,5.5)),0.5,w=2.0,top=1.2,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m raised floor, ridge 8.6 from photos; Overture ML 3.1 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
