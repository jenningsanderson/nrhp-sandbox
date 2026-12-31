#!/usr/bin/env python3
"""Teasdale Tithing Granary (Off UT 117, Teasdale).
Evidence: Teasdale Tithing Granary (c.1895, moved 1950s), Teasdale. Section 7 + Photos pp.1,3 viewed. Two-story frame rectangular gable roof exposed balloon frame 2x4 studs, interior horizontal siding crib ('inside-out' granary), west gable door flanked window, centered second-story door above, single second-story east door, small side openings, metal roof in photo, stovepipe.
MATCH: Top candidate score 36.4 (>=34, margin 16.0), 3.6m, 76m2 10.8x7.5m E-W rectangle converging granary.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85000688"; NAME='Teasdale Tithing Granary'; GERS="2ab89775-fdc3-4317-b4db-f2eed2b30507"
ANG=0; EAVE=6.4; TOTAL=9.0
WALL=[0.34, 0.25, 0.17, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-111.47395216, 38.28414166)
FOOTPRINTS=[
 {'gersId': '2ab89775-fdc3-4317-b4db-f2eed2b30507', 'version': 1, 'outline': [[-111.473905, 38.284169], [-111.4740256, 38.2841659], [-111.4740229, 38.2841007], [-111.4739023, 38.2841037], [-111.473905, 38.284169]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c1aa37554de5bc0bdc458a65f244340e05d786f56de5bc0b791578c5f2443408643256456de5bc0a7a267695d244340f3ff4f6a54de5bc0181692825d2443404c1aa37554de5bc0bdc458a65f244340",-111.47395216,38.28414166)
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

    s.box(U0,U1,V0,V1,0,0.30,mat="accent")
    s.walls(U0,U1,V0,V1,0.30,6.4)
    s.roof_gable(U0,U1,V0,V1,6.4,9.0,axis="u",over=0.45,mat="roof",gable="wall")
    W((U0,V0),(U0,V1),[0.40],1.15,0.30,2.65); W((U0,V0),(U0,V1),[0.70],0.95,0.95,2.55)
    W((U0,V0),(U0,V1),[0.50],1.10,3.75,6.05)
    W((U1,V0),(U1,V1),[0.50],1.10,3.75,6.05)
    for i in range(12):
        h=0.62+i*0.48; s.band(U0,U1,V0,V1,h,h+0.05,mat="accent",off=0.025)
    # Exposed studs wrapping ALL elevations incl. gable triangles.
    for i in range(15):
        u=U0+0.35+i*(Wd-0.7)/14
        s.box(u-0.06,u+0.06,V1,V1+0.09,0.30,6.4,mat="accent")
        s.box(u-0.06,u+0.06,V0-0.09,V0,0.30,6.4,mat="accent")
    for i in range(11):
        v=V0+0.35+i*(Dp-0.7)/10
        gh=6.4+2.6*(1-abs(v-CV)/(Dp/2))
        s.box(U0-0.09,U0,v-0.06,v+0.06,0.30,gh-0.08,mat="accent")
        s.box(U1,U1+0.09,v-0.06,v+0.06,0.30,gh-0.08,mat="accent")
    s.band(U0,U1,V0,V1,3.25,3.55,mat="accent",off=0.09)
    s.chimney(CU-2.0,CV,8.1,9.45,0.28,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: exposed balloon-frame studs on all elevations incl. gable ends, dark crib siding.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
