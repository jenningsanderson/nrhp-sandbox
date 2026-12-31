#!/usr/bin/env python3
"""Redmond Hotel (15 E. Main St., Redmond).
Evidence: Two-story hotel evolved from c.1879 single-story stone T-plan dwelling: c.1904 adobe second story + hipped north wing + two-story front (south) portico with gabled pediment, turned balusters, Tuscan columns; western shed porch, eastern frame shiplap extensions c.1920, end chimneys. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 11.1m (score 28.9), 372.7m2 irregular 19.6x27.6m trace east of town hall on Main St; size/irregular additions converge. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003964"; NAME='Redmond Hotel'; GERS="1ef7ce16-effe-4247-87ef-96bbc8c26b5a"
ANG=0; EAVE=6.6; TOTAL=9.2
WALL=[0.79, 0.71, 0.59, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-111.86418666666667, 39.006275975)
FOOTPRINTS=[
 {'gersId': '1ef7ce16-effe-4247-87ef-96bbc8c26b5a', 'version': 2, 'outline': [[-111.8643129, 39.006304], [-111.8643099, 39.0062032], [-111.8642214, 39.0062048], [-111.8642201, 39.0061598], [-111.8641129, 39.0061617], [-111.8641148, 39.0062275], [-111.8640867, 39.006228], [-111.8640903, 39.0063509], [-111.8641439, 39.00635], [-111.8641457, 39.0064091], [-111.8642422, 39.0064074], [-111.8642392, 39.0063053], [-111.8643129, 39.006304]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("0103000000010000000d000000b3c00de750f75bc0c0eac891ce804340fa8678da50f75bc0b6903644cb804340376046674ff75bc0038aa251cb804340ef82d2614ff75bc063c625d8c98043404f6331a04df75bc06ffe15e8c9804340557f29a84df75bc0fd6a0e10cc804340265a4d324df75bc0e5284014cc8043409dd266414df75bc06ce6351bd08043406d6237224ef75bc0302aa913d0804340a81ec4294ef75bc0ca726d03d2804340ae3484be4ff75bc0e8b92af5d1804340f5faeeb14ff75bc04fa5b09cce804340b3c00de750f75bc0c0eac891ce804340",-111.86418666666667,39.006275975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-10.9,8.6,-12.8,14.7  # footprint bbox in u/v metres about anchor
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

    s.walls(a+2,b-3,c+3,c+13,0,6.6); s.roof_hip(a+2,b-3,c+3,c+13,6.6,9.2,3.4,over=0.5)  # main block
    s.walls(a+4,b-5,c+13,d,0,5.8); s.roof_hip(a+4,b-5,c+13,d,5.8,8.0,3.0,over=0.4)  # north wing
    s.walls(b-3,b,c+6,c+16,0,4.2,mat='trim'); s.roof_gable(b-3,b,c+6,c+16,4.2,5.9,axis='v',over=0.3)  # east frame shiplap extension, subordinate
    # identity: openings/features

    W(((a+2,c+3),(b-3,c+3)),[.2,.5,.8],1.05,1.2,3.3); W(((a+2,c+3),(b-3,c+3)),[.2,.5,.8],1.05,4.1,6.1)
    W(((a+2,c+3),(b-3,c+3)),[.5],1.1,0.2,2.9,'door')
    for seg in [((b-3,c+3),(b-3,c+13)),((a+2,c+13),(a+2,c+3))]:
        W(seg,[.3,.7],1.0,1.2,3.3); W(seg,[.3,.7],1.0,4.1,6.1)
    W(((b,c+6),(b,c+16)),[.3,.7],0.95,1.2,3.2)
    # materials/refinement

    s.band(a+2,b-3,c+3,c+13,0,3.3,mat='trim',off=0.04)  # stone ground floor below adobe second story
    # two-story front portico: full-width decks, Tuscan columns both tiers, balcony railing, pedimented gable
    s.box(a+2.4,b-3.4,c+0.45,c+3.1,0.15,0.45,mat='trim')
    s.box(a+2.4,b-3.4,c+0.45,c+3.1,3.3,3.62,mat='trim'); s.box(a+2.4,b-3.4,c+0.45,c+3.1,6.3,6.62,mat='trim')
    s.roof_gable(-3.1,1.5,c+0.35,c+3.2,6.62,7.95,axis='v',over=0.3,gable='trim')  # pediment over centre
    for u in (a+3.0,-3.4,-0.8,1.8,b-4.0):
        s.column(u,c+0.85,0.45,3.3,0.21); s.column(u,c+0.85,3.62,6.3,0.18)
    s.rail(((a+3.0,c+0.85),(b-4.0,c+0.85)),3.62,4.6,n=18)
    s.rail(((a+3.0,c+0.85),(a+3.0,c+3.0)),3.62,4.6,n=5); s.rail(((b-4.0,c+0.85),(b-4.0,c+3.0)),3.62,4.6,n=5)
    s.chimney(a+3.2,c+8,7.6,9.7,0.8,mat='accent'); s.chimney(b-4.2,c+8,7.6,9.7,0.8,mat='accent')  # end chimneys on ridge
    s.steps(((a+2,c+0.6),(b-3,c+0.6)),0.5,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, hip ridge 9.2 from front photo; Overture ML 4.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
