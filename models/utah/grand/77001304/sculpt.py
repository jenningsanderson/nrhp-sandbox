#!/usr/bin/env python3
"""Warner, Orlando W., House (Mill Creek Rd., Moab).
Evidence: Orlando W. Warner House (c.1890), Mill Creek Rd (1010 S Mill Creek Dr), Moab. Section 7 + Photos pp.1-6 viewed. Two-story I-form adobe brick painted white, 3-bay front (east) with two-story 4-column porch across entire facade, medium gables partial cornice return, corbelled end chimneys, large rear section broken gable roof, recessed 2-story side porches (west enclosed c.1910, south balcony rail in photo), sunroom/carport late-1950s. Fruit warehouse c.1910 150yd north is second contributing building, NOT modelled.
MATCH: REASSIGNED/identity-held: nearest candidate 45.2m, score 0, 197m2 15.5x12.9m rectangle NE of NRHP point; convergence: published coordinates 38.562383,-109.532599 fall ~5m from this footprint centroid (dx39,dy29 rel. NRHP point), size fits I-form+rear section; next candidate 87c15df6 154m2 NW rejected (no coordinate convergence). Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="77001304"; NAME='Warner, Orlando W., House'; GERS="f91aa6b4-89ac-4cef-9f31-b02e9546d2dd"
ANG=0; EAVE=6.6; TOTAL=9.3
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.33, 0.29, 0.26, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-109.53252984000001, 38.5623698)
FOOTPRINTS=[
 {'gersId': 'f91aa6b4-89ac-4cef-9f31-b02e9546d2dd', 'version': 1, 'outline': [[-109.5324576, 38.5624148], [-109.532636, 38.5624169], [-109.5326382, 38.5623023], [-109.5324598, 38.5623002], [-109.5324576, 38.5624148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006da00ac913625bc0a8644a35fd474340062b4eb516625bc0de1be846fd4743406b6688be16625bc0987b9285f9474340d2db44d213625bc063c4f473f94743406da00ac913625bc0a8644a35fd474340",-109.53252984000001,38.5623698)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat=mat)
    def tri(a,b,c,mat="trim"):
        def P(p):
            x,y=s.T(p[0],p[1]); return [x,p[2],-y]
        s.B.g.triangle(mat,P(a),P(b),P(c))
    def head_s(u,v,w,h):
        tri((u-w/2,v-0.07,h),(u+w/2,v-0.07,h),(u,v-0.07,h+0.30))
        s.box(u-0.09,u+0.09,v-0.10,v-0.04,h+0.02,h+0.20,mat="accent")
    def head_n(u,v,w,h):
        tri((u+w/2,v+0.07,h),(u-w/2,v+0.07,h),(u,v+0.07,h+0.30))
    def head_e(u,v,w,h):
        tri((u+0.07,v-w/2,h),(u+0.07,v+w/2,h),(u+0.07,v,h+0.30))
    def head_w(u,v,w,h):
        tri((u-0.07,v+w/2,h),(u-0.07,v-w/2,h),(u-0.07,v,h+0.30))

    # Porch inside trace: front wall inset 2.2 m from east edge.
    fx=U1-2.2
    s.box(U0,U1,V0,V1,0,0.55,mat="trim")
    s.walls(fx-5.2,fx,V0,V1,0.55,6.6)
    s.walls(U0+0.4,fx-5.2,V0+1.6,V1-1.6,0.55,6.6)
    s.roof_gable(fx-5.2,fx,V0,V1,6.6,9.3,axis="v",over=0.45)
    s.roof_gable(U0+0.4,fx-5.2,V0+1.6,V1-1.6,6.6,8.15,axis="u",over=0.45)
    s.roof_gable(U0+1.6,fx-6.4,V0+2.9,V1-2.9,8.05,8.85,axis="u",over=0.30)
    s.roof_shed_u(fx,U1,V0,V1,6.55,6.05,over=0.22)
    s.box(fx,U1,V0,V1,3.30,3.52,mat="trim"); s.box(fx,U1,V0,V1,0.32,0.58,mat="trim")
    for v in (V0+0.45,CV-2.1,CV+2.1,V1-0.45):
        s.column(U1-0.35,v,0.58,3.30,0.14); s.column(U1-0.35,v,3.52,6.05,0.13)
    s.rail(((U1-0.35,V0+0.4),(U1-0.35,V1-0.4)),3.52,4.42,n=16)
    W((fx,V0),(fx,V1),[0.5],1.15,0.55,2.95)
    W((fx,V0),(fx,V1),[0.18,0.82],1.05,1.15,3.05); W((fx,V0),(fx,V1),[0.18,0.5,0.82],1.05,4.05,5.95)
    # Recessed rear side porches: south balcony, west enclosed.
    s.box(U0+1.2,fx-6.2,V0+0.55,V0+1.6,3.30,3.50,mat="trim")
    s.rail(((U0+1.3,V0+0.62),(fx-6.3,V0+0.62)),3.50,4.35,n=10)
    for u in (U0+1.5,CU-2.0,fx-6.6): s.column(u,V0+0.75,0.55,3.30,0.11)
    s.walls(U0+0.4,U0+2.0,V0+2.2,V1-2.2,0.55,6.0,mat="trim")
    s.roof_shed_u(U0+0.4,U0+2.0,V0+2.2,V1-2.2,6.25,5.95,over=0.2)
    W((U0+0.4,V0+2.2),(U0+0.4,V1-2.2),[0.3,0.7],0.9,1.2,3.0); W((U0+0.4,V0+2.2),(U0+0.4,V1-2.2),[0.5],0.9,4.1,5.7)
    W((U0+0.4,V0+1.6),(fx-5.2,V0+1.6),[0.35,0.75],0.95,1.15,3.05)
    W((U0+0.4,V1-1.6),(fx-5.2,V1-1.6),[0.45],0.95,1.15,3.05); W((U0+0.4,V1-1.6),(fx-5.2,V1-1.6),[0.30,0.70],0.95,4.05,5.95)
    for v in (V0,V1): s.box(fx-5.2,fx-3.9,v-0.10,v+0.10,6.32,6.6,mat="trim")
    for u,v,h1 in ((fx-2.6,V0+0.55,9.75),(fx-2.6,V1-0.55,9.75),(U0+1.1,CV,9.25)):
        s.chimney(u,v,h1-1.7,h1,0.48,mat="accent")
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,h1-0.55,h1-0.38,mat="accent")
    s.steps(((U1,V0),(U1,V1)),0.5,w=1.7,top=0.58,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: porch inside trace, broken-gable rear, recessed side porches, slim corbelled chimneys.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
