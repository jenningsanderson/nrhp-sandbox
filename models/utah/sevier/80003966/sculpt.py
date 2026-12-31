#!/usr/bin/env python3
"""Salina Hospital (330 West Main St., Salina).
Evidence: Prairie School two-story brick hospital, stucco trim: two-story front (south) portion with low hipped roof projecting from flat-roofed central mass, continuous wide cornice, horizontal windows/spandrels, four full-height brick piers with corbelled stucco capitals, segmental-arch side windows, east annex joined by breezeway (annex not modelled). NPS Text Sec.7 + Photos viewed.
MATCH: Point-in-footprint, score 90, 375.5m2 13.2x35.2m N-S trace at 330W Main; front width/depth converge. Strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003966"; NAME='Salina Hospital'; GERS="5d1bfebd-ea70-4607-bc17-8c4ffedb5268"
ANG=0; EAVE=7.0; TOTAL=8.2
WALL=[0.56, 0.32, 0.25, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.2, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-111.86585533333334, 38.95797951666666)
FOOTPRINTS=[
 {'gersId': '5d1bfebd-ea70-4607-bc17-8c4ffedb5268', 'version': 1, 'outline': [[-111.8659205, 38.9581238], [-111.8659205, 38.9580088], [-111.8658765, 38.9580088], [-111.8658765, 38.9578059], [-111.8657695, 38.9578059], [-111.8657685, 38.9581239], [-111.8659205, 38.9581238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000007000000e71bd13d6bf75bc07742f9cca37a4340e71bd13d6bf75bc0dea34808a07a4340ff7744856af75bc0dea34808a07a4340ff7744856af75bc03a353c62997a4340f4177ac468f75bc03a353c62997a43400c5a48c068f75bc00b02d0cda37a4340e71bd13d6bf75bc07742f9cca37a4340",-111.86585533333334,38.95797951666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.6,7.5,-19.2,16.0  # footprint bbox in u/v metres about anchor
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

    # projecting two-story front block (low hip, wide cornice) + flat-roofed central mass behind;
    # modelled depth trimmed at c+26: 35.2m trace merges east annex/breezeway mass (annex not modelled)
    s.walls(a,b,c,c+12,0,7.0); s.roof_hip(a,b,c,c+12,7.0,8.15,3.4,over=0.85)
    s.walls(a+0.6,b-0.6,c+12,c+26,0,7.0)
    s.walls(a+0.6,b-0.6,c+12,c+26,7.0,7.5,mat='wall'); s.band(a+0.6,b-0.6,c+12,c+26,7.42,7.62,mat='trim',off=0.2)  # parapet + coping
    for i in range(6): s.box(a+1.0+i*1.95,a+2.9+i*1.95,c+12.4,c+25.6,7.28,7.42,mat='roof')  # flat roof plane, panelized
    # identity: openings/features

    W(((a,c),(b,c)),[.2,.8],2.7,1.25,3.35); W(((a,c),(b,c)),[.2,.5,.8],2.7,4.3,6.45)  # horizontal grouped windows
    W(((a,c),(b,c)),[.5],1.6,0.2,3.2,'arch')  # centred entrance
    for seg in [((b,c),(b,c+26)),((a,c+26),(a,c))]:
        W(seg,[.14,.32,.5,.68,.86],1.25,1.5,3.4,'arch'); W(seg,[.14,.32,.5,.68,.86],1.25,4.5,6.45,'arch')
    # materials/refinement

    s.band(a,b,c,c+12,6.6,7.05,mat='trim',off=0.42); s.band(a+0.6,b-0.6,c+12,c+26,6.6,7.05,mat='trim',off=0.34)  # continuous wide cornice
    for u in (a+0.55,-1.7,2.5,b-0.55):  # four full-height brick piers, corbelled stucco capitals
        s.box(u-0.5,u+0.5,c-0.42,c+0.3,0,7.0,mat='wall'); s.box(u-0.72,u+0.72,c-0.55,c+0.42,6.4,7.0,mat='trim')
    s.band(a,b,c,c+12,3.5,4.2,mat='trim',off=0.1)  # stucco spandrel band
    s.box(b,b+3.2,c+9,c+12,3.1,3.4,mat='trim')  # breezeway canopy east
    s.steps(((a,c),(b,c)),0.5,w=2.2,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m two stories, front hip to 8.2 from photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
