#!/usr/bin/env python3
"""Glenwood Cooperative Store (15 W. Center St., Glenwood).
Evidence: Two-story coursed rough-faced ashlar cooperative store (1878, facade 1912), one-story gable-roofed brick extension at west, boomtown facade shielding rear gable, symmetrical street facade, upper wood cornice + central frame parapet, four 2nd-story sash, indented double-door entrance with pressed-tin pilasters/cornice, large ground windows/transoms. NPS Text Sec.7 + Photos viewed (photo 3 looking southeast).
MATCH: REASSIGNED: top candidate 459d060e north of point rejected; chosen 5037269d (score 31.8, 8.2m, 135.9m2 14.0x9.7m) south of Center St because photo 3 looking southeast shows north-facing facade with west extension at frame right, and width fits four-window facade + west extension. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003960"; NAME='Glenwood Cooperative Store'; GERS="5037269d-93e4-41a5-85c8-70ec620fa64d"
ANG=0; EAVE=6.8; TOTAL=8.5
WALL=[0.81, 0.75, 0.64, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.52, 0.31, 0.23, 1]; TEXTURE="ashlar"
ANCHOR=(-111.990705975, 38.7628148)
FOOTPRINTS=[
 {'gersId': '5037269d-93e4-41a5-85c8-70ec620fa64d', 'version': 5, 'outline': [[-111.9907864, 38.7627708], [-111.9906255, 38.7627708], [-111.9906255, 38.7628588], [-111.9907865, 38.7628588], [-111.9907864, 38.7627708]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("0103000000010000000500000095545c0b69ff5bc0002c3c79a26143405a457f6866ff5bc0002c3c79a26143405a457f6866ff5bc09fbb6e5ba56143405fb4c70b69ff5bc09fbb6e5ba561434095545c0b69ff5bc0002c3c79a2614340",-111.990705975,38.7628148)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.0,7.0,-4.9,4.9  # footprint bbox in u/v metres about anchor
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

    s.walls(a+4.5,b,c,d,0,6.8)  # main two-story store, east
    s.roof_gable(a+4.5,b,c,d,6.8,8.4,axis='v',over=0.35)
    s.walls(a,a+4.5,c+0.8,d,0,3.4,mat='accent')  # west one-story brick extension, subordinate
    s.roof_gable(a,a+4.5,c+0.8,d,3.4,5.0,axis='v',over=0.3)
    # identity: openings/features

    W(((a+4.5,d),(b,d)),[.16,.39,.61,.84],1.1,4.15,6.35)  # four upper sash, north boomtown facade
    W(((a+4.5,d),(b,d)),[.5],1.9,0.25,3.1,'door')  # indented double-door entrance
    W(((a+4.5,d),(b,d)),[.18,.82],2.1,0.65,2.9); W(((a+4.5,d),(b,d)),[.18,.82],2.1,3.0,3.45)  # storefront + transoms
    W(((b,c),(b,d)),[.35,.7],1.0,1.4,3.2); W(((b,c),(b,d)),[.35,.7],1.0,4.2,6.3)
    W(((a,d),(a+4.5,d)),[.5],1.0,1.1,2.8); W(((a,c+0.8),(a,d)),[.5],0.9,1.1,2.8)
    # materials/refinement

    # flat boomtown front shielding the rear gable: full-height facade parapet, wood cornice, central frame parapet
    s.box(a+4.5,b,d-0.3,d+0.22,6.8,7.65,mat='wall'); s.box(a+4.35,b+0.15,d-0.35,d+0.35,7.65,7.85,mat='trim')
    s.box(0.2,3.4,d-0.3,d+0.22,7.85,8.35,mat='trim'); s.box(0.05,3.55,d-0.35,d+0.35,8.35,8.5,mat='trim')
    s.band(a+4.5,b,c,d,6.5,6.85,off=0.22)
    s.band(a+4.5,b,c,d,3.45,3.85,off=0.2)  # pressed-tin first-floor cornice / sign band
    for u in (a+4.85,a+6.4,b-1.4,b-0.35): s.box(u-0.26,u+0.26,d-0.05,d+0.38,0.25,3.5,mat='trim')  # pressed-tin pilasters
    s.steps(((a+4.5,d),(b,d)),0.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m two-story store, rear gable ridge 8.4, parapet 7.6 from photo; Overture ML 4.5 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
