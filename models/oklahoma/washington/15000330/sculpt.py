#!/usr/bin/env python3
"""Comer, C.A., House (15000330), 1316 North Creek, Dewey.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). 1957 Bruce Goff C.A. Comer House: one-story gable-front irregular plan, wood frame brick walls+vertical wood siding, clerestory window, cantilevered beams from facade supported by cables above roof suspending carport, recessed central west entry double doors zigzag glass, brick walls flanking, projecting triangular wood-panel forms N/S with narrow glass. Section 7 read; Photos PDF placeholder - text-only.
MATCH: REJECTED cand0 37.7m2 tiny fragment at point; chosen cand1 score 19.3 dist 20.7m area 130.1 long N-S - identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 7.9m, v north depth 17.7m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000330"; NAME="Comer, C.A., House"; GERS="3d604460-f95f-4d11-9018-a698fe2f048f"
ANG=0; EAVE=3.6; TOTAL=5.2; W=7.9; D=17.7
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.75, 0.7, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-95.93309096,36.80539726)
FOOTPRINTS=[
 {'gersId': '3d604460-f95f-4d11-9018-a698fe2f048f', 'version': 4, 'outline': [[-95.9331262, 36.8054601], [-95.9331212, 36.8053013], [-95.9330381, 36.805303], [-95.9330431, 36.8054618], [-95.9331262, 36.8054601]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009c02f456b8fb57c0cfdd095119674240134dfb41b8fb57c09176ed1c14674240025b6fe5b6fb57c0732f302b146742408b1068fab6fb57c0b2964c5f196742409c02f456b8fb57c0cfdd095119674240",-95.93309096,36.80539726)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.5)
    s.prism([(-W2,-D2),(-W2-2.2,-D2+2.5),(-W2,-D2+5)],0,3.2,mat='accent',cap='roof')
    s.prism([(-W2,D2),(-W2-2.2,D2-2.5),(-W2,D2-5)],0,3.2,mat='accent',cap='roof')
    #STAGE2
    s.win(Lf,0.5,1.9,0.2,2.9,'door')
    for t in (.14,.86): s.win(Lf,t,0.7,1.0,2.9)
    for t in (.2,.45,.7,.9): s.win(F,t,1.2,1.1,2.8); s.win(Bk,t,1.2,1.1,2.8); s.win(Rt,t,1.2,1.1,2.8)
    s.win(Lf,0.5,3.4,3.75,4.55)
    #STAGE3
    for v in (-5.5,5.5):
        s.box(-W2-6.5,-W2,v-0.18,v+0.18,3.55,3.85,mat='trim')
        s.column(-W2-6.2,v,0,3.55,0.07,mat='accent')
    s.box(-W2-6.5,-W2+0.5,-6.2,6.2,3.15,3.38,mat='roof')
    s.steps(Lf,0.5,w=2.6,top=0.35,n=3)

    #STAGE5 fix: cantilever beams + cables, clerestory, triangular glass
    for v in (-5.5,5.5):
        s.box(-W2-7.2,-W2+0.6,v-0.3,v+0.3,3.8,4.25,mat='trim')  # deep cantilever beam
        for i in range(7):  # stepped cable from beam tip up to roof
            f=i/6; s.box(-W2-7.0+f*5.6-0.09,-W2-7.0+f*5.6+0.09,v-0.07,v+0.07,4.2+f*1.5,4.38+f*1.5,mat='accent')
    s.box(-W2-0.35,-W2+0.1,-5.6,5.6,3.62,4.5,mat='accent')  # clerestory band, west
    for v0,sgn in ((-D2,1),(D2,-1)):  # triangular N/S glass forms, glazed faces
        s.win(((-W2-2.2,v0+sgn*2.5),(-W2,v0)),0.5,1.7,0.7,2.9)
        s.win(((-W2-2.2,v0+sgn*2.5),(-W2,v0+sgn*5)),0.5,1.7,0.7,2.9)
    for dv in (-1.5,1.5): s.prism([(-W2,dv-0.8),(-W2-0.9,dv),(-W2,dv+0.8)],0.2,2.9,mat='accent')  # zigzag entry glass

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.2m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
