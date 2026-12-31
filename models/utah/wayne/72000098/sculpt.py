#!/usr/bin/env python3
"""Fruita Schoolhouse (Capitol Reef National Park on UT 24, Fruita).
Evidence: Fruita Schoolhouse (1896), north side UT-24, Fruita, Capitol Reef. Section 7 + Photo p.1 viewed. One-story one-room squared-log building 17x20ft, Wingate sandstone masonry foundation, lime-mortar chinking (neat front/south, wider sides/rear), gabled ends + shingled roof (replaced sod, pre-WWI), pine fascia/soffit, pedimented window/door heads with brackets/diamond escutcheon, front door + 2 front windows in photo, brick flue ~2ft above ridge.
MATCH: Identity-held: named candidate 'Historic Fruita School' 48.8m2 9.2x8.3m, name-sim 0.65, 187.2m from NRHP point (point offset in Fruita cluster); name+size convergence (17x20ft=32m2 + eaves/foundation trace), nearer unnamed 4b79c121 33m2 136m south rejected (no name, south of highway cluster). Anchor unverified.
Frame u at -16 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="72000098"; NAME='Fruita Schoolhouse'; GERS="10aba0b7-9c85-46a8-990d-d8a12396cfcf"
ANG=-16; EAVE=2.75; TOTAL=4.75
WALL=[0.3, 0.21, 0.14, 1]; ROOF=[0.26, 0.2, 0.16, 1]; ACCENT=[0.15, 0.11, 0.08, 1]; TEXTURE="stucco"
ANCHOR=(-111.24816742, 38.28811524)
FOOTPRINTS=[
 {'gersId': '10aba0b7-9c85-46a8-990d-d8a12396cfcf', 'version': 1, 'outline': [[-111.2481253, 38.2881293], [-111.2482095, 38.2881492], [-111.2482306, 38.2880941], [-111.2481464, 38.2880743], [-111.2481253, 38.2881293]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da33f048e1cf5bc07b42c06be12443409e4319aae2cf5bc02d2faf12e224434074379902e3cf5bc0d5d57844e0244340b02770a1e1cf5bc0b7a8609edf244340da33f048e1cf5bc07b42c06be1244340",-111.24816742,38.28811524)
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

    # Documented 17x20 ft (5.2x6.1 m) plan centred in the named trace;
    # the trace is eaves/foundation extent, not the wall plan.
    a,b,c,d=CU-3.05,CU+3.05,CV-2.60,CV+2.60
    s.box(a-0.12,b+0.12,c-0.12,d+0.12,0,0.40,mat="trim")
    s.walls(a,b,c,d,0.40,2.75)
    s.roof_gable(a,b,c,d,2.75,4.15,axis="u",over=0.42)
    W((a,c),(b,c),[0.78],0.95,0.40,2.35)
    W((a,c),(b,c),[0.18,0.40],0.80,1.05,2.35)
    for t in (0.18,0.40,0.78): head_s(a+(b-a)*t,c,1.15,2.42)
    W((a,d),(b,d),[0.35],0.80,1.05,2.35); head_n(a+(b-a)*0.35,d,1.15,2.42)
    for i in range(7):
        h=0.68+i*0.30; s.band(a,b,c,d,h,h+0.07,mat="trim",off=0.035)
    for u in (a,b):
        for v in (c,d): s.box(u-0.10,u+0.10,v-0.10,v+0.10,0.40,2.75,mat="accent")
    s.chimney(CU+1.1,CV,3.75,4.75,0.38,mat="accent")
    s.steps(((a,c),(b,c)),0.78,w=1.2,top=0.40,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: documented 17x20ft plan centred in named trace, eave 2.75/ridge 4.15m, slim flue to 4.75m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
