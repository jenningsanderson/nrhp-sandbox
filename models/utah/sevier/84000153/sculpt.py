#!/usr/bin/env python3
"""Richfield Carnegie Library (83 E. Center St., Richfield).
Evidence: Craftsman Carnegie library (1913): one-story rectangular yellow clinker-brick, raised concrete basement, steep gable roof, half-timbered gable ends, symmetrical facade with centered entrance pavilion between bands of three windows, two small gable dormers, belt course at sill level, ogee entrance opening with double doors/sidelights, stick-work gables, monumental brackets. NPS Text Sec.7 + Photos viewed; facade south to Center St.
MATCH: Point-in, score 109.8 with name-sim 'Richfield Library', 293.0m2. Strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="84000153"; NAME='Richfield Carnegie Library'; GERS="8362fa0c-4752-4415-a138-9f0ff6f7e888"
ANG=0; EAVE=5.2; TOTAL=8.8
WALL=[0.77, 0.59, 0.35, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.45, 0.34, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-112.083274875, 38.7682555875)
FOOTPRINTS=[
 {'gersId': '8362fa0c-4752-4415-a138-9f0ff6f7e888', 'version': 2, 'outline': [[-112.0833982, 38.7683554], [-112.0834008, 38.7682321], [-112.0833042, 38.7682309], [-112.0833047, 38.7682058], [-112.0832297, 38.7682048], [-112.0832291, 38.768232], [-112.0831674, 38.7682312], [-112.0831649, 38.7683525], [-112.0833982, 38.7683554]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000009000000e662676556055cc03d5a417859624340751d4f7056055cc0639ef06d55624340a5a723db54055cc069a3df635562434099863cdd54055cc07bcc51915462434094e3a9a253055cc0ab50ee8854624340d5a425a053055cc0cede196d55624340f9c55b9d52055cc028e2636655624340356bdf9252055cc061a6ed5f59624340e662676556055cc03d5a417859624340",-112.083274875,38.7682555875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-10.9,9.5,-5.6,11.0  # footprint bbox in u/v metres about anchor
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

    s.box(a,b,c+3,d,0,1.5,mat='trim'); s.walls(a,b,c+3,d,1.5,5.2)
    s.roof_gable(a,b,c+3,d,5.2,8.8,axis='u',over=0.65)
    s.walls(-2.6,2.6,c,c+3,0,4.6); s.roof_gable(-2.6,2.6,c,c+3,4.6,7.4,axis='v',over=0.55,gable='trim')  # entrance pavilion, stick-work gable
    # identity: openings/features

    for seg_t in [((a,c+3),(-2.6,c+3)),((2.6,c+3),(b,c+3))]:
        W(seg_t,[.2,.5,.8],1.25,1.95,4.55)  # bands of three windows
    W(((-2.6,c),(2.6,c)),[.5],2.0,0.7,3.7,'arch'); W(((-2.6,c),(2.6,c)),[.14,.86],0.65,1.0,3.3)  # ogee entrance, double doors + sidelights
    for seg in [((b,c+3),(b,d)),((a,d),(a,c+3)),((b,d),(a,d))]:
        W(seg,[.3,.55,.8],1.1,2.0,4.5)
    # materials/refinement

    s.band(a,b,c+3,d,1.85,2.15,mat='trim',off=0.14)  # belt course
    s.dormer(-6.2,c+3.6,'S',5.6,w=1.5,h=1.3,depth=1.6); s.dormer(6.0,c+3.6,'S',5.6,w=1.5,h=1.3,depth=1.6)
    for u in (-2.3,2.3): s.box(u-0.3,u+0.3,c-0.15,c+0.75,3.75,4.75,mat='trim')  # monumental brackets
    s.brackets(((a,c+2.75),(b,c+2.75)),5.15,n=14); s.brackets(((a,d-0.25),(b,d-0.25)),5.15,n=14)
    # half-timber stick-work: entrance gable + end gables (no chimneys documented; airborne blocks deleted)
    for u in (-1.7,-0.85,0,0.85,1.7): s.box(u-0.09,u+0.09,c-0.62,c-0.38,4.75,6.55-abs(u)*0.55,mat='accent')
    s.box(-2.35,2.35,c-0.62,c-0.38,5.05,5.3,mat='accent')
    for uu in (a-0.55,b+0.3):
        for v in (c+5.2,c+7.15,c+9.1): s.box(uu,uu+0.25,v-0.09,v+0.09,5.35,7.6-abs(v-7.15)*0.75,mat='accent')
        s.box(uu,uu+0.25,c+4.4,c+9.9,5.7,5.95,mat='accent')
    s.steps(((-2.6,c),(2.6,c)),0.5,w=2.6,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m incl. raised basement, ridge 8.8 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
