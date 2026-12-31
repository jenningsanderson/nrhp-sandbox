#!/usr/bin/env python3
"""Behunin, Elijah Cutler, Cabin (UT 24, 1.5 mi. SE of tip of Horse Mesa, Torrey).
Evidence: Elijah Cutler Behunin Cabin (1883-84), Capitol Reef UT-24. Section 7 + Photos pp.1,3 viewed. Single-story rectangular ~13x16.5ft coursed sandstone thick wash, low-pitched gable roof wood poles/sheathing/bentonite, low sandstone chimney east elevation, entry centered north wood lintel/frame/door, single window east of entry shutter, small west gable opening, dirt floor.
MATCH: Top candidate point-in score 106.2, name 'Behunin Cabin' sim 0.65, 18.2m2 5.4x5.0m converging 13x16.5ft. Only candidate.
Frame u at 12 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="99001094"; NAME='Behunin, Elijah Cutler, Cabin'; GERS="0a5ea25d-4bd2-4f5e-900e-7772c2ced6a4"
ANG=12; EAVE=2.45; TOTAL=3.15
WALL=[0.58, 0.44, 0.32, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.3, 0.22, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.17061673999999, 38.282184799999996)
FOOTPRINTS=[
 {'gersId': '0a5ea25d-4bd2-4f5e-900e-7772c2ced6a4', 'version': 1, 'outline': [[-111.1706416, 38.2821946], [-111.1706304, 38.2821599], [-111.1705794, 38.2821701], [-111.1705907, 38.2822048], [-111.1706416, 38.2821946]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000093d5becaebca5bc0cc0de1f31e24434004edc49bebca5bc00f5fcbd01d244340c317dcc5eaca5bc05cb45b261e2443401d6041f5eaca5bc01a6371491f24434093d5becaebca5bc0cc0de1f31e244340",-111.17061673999999,38.282184799999996)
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

    s.walls(U0,U1,V0,V1,0,2.45)
    s.roof_gable(U0,U1,V0,V1,2.45,3.15,axis="u",over=0.38)
    # Documented only: north entry, shuttered window east of it, west gable
    # opening. No south window.
    W((U0,V1),(U1,V1),[0.42],0.92,0,2.05)
    W((U0,V1),(U1,V1),[0.75],0.70,1.0,1.95)
    for t,w in ((0.42,1.15),(0.75,0.92)):
        u=U0+Wd*t; s.box(u-w/2,u+w/2,V1+0.02,V1+0.12,2.08,2.24,mat="accent")
    u=U0+Wd*0.75; s.box(u+0.42,u+0.78,V1+0.02,V1+0.09,1.0,1.95,mat="accent")
    W((U0,V0),(U0,V1),[0.5],0.50,1.65,2.25)
    for i in range(6):
        h=0.32+i*0.38; s.band(U0,U1,V0,V1,h,h+0.06,mat="accent",off=0.03)
    s.box(U1-0.18,U1+0.42,CV-0.42,CV+0.42,0,2.85,mat="wall")
    s.box(U1-0.24,U1+0.48,CV-0.48,CV+0.48,2.85,3.0,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: documented openings only, low-pitch roof, low tight east sandstone chimney.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
