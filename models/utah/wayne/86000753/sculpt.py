#!/usr/bin/env python3
"""Grover School (Off UT 117, Grover).
Evidence: Grover School (1935 WPA), off UT-117 / W 100 North, Grover. Section 7 + Photos pp.1,3 viewed. One-story tightly fitted sawed-log building stuccoed outside/plastered inside, low-pitched hip roof, rectangular single classroom, hip-roof entrance portico symmetrically on principal (south) facade between bands of windows, architrave molding, paneled double doors, tall stovepipe/chimney in photo, fenced yard.
MATCH: Identity-held: nearest candidate 29.9m score 10.1, 156m2 15.4x13.4m with north protrusion, size convergence single-classroom school; smaller east candidates 87d55a0c 57m2 / 79018c97 89m2 rejected as house-scale despite published town coordinate east. Portico modelled south per nomination (trace protrusion north noted as possible rear trace). Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86000753"; NAME='Grover School'; GERS="fb9b8c4d-f46c-497a-8dc8-a378f529f2ca"
ANG=0; EAVE=3.6; TOTAL=5.2
WALL=[0.72, 0.65, 0.54, 1]; ROOF=[0.3, 0.26, 0.23, 1]; ACCENT=[0.24, 0.19, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.35166471111111, 38.229643588888884)
FOOTPRINTS=[
 {'gersId': 'fb9b8c4d-f46c-497a-8dc8-a378f529f2ca', 'version': 3, 'outline': [[-111.3517041, 38.2296444], [-111.351745, 38.2296441], [-111.3517442, 38.2295797], [-111.3515694, 38.229581], [-111.3515702, 38.2296492], [-111.35162, 38.2296488], [-111.3516206, 38.2297007], [-111.3517048, 38.2297], [-111.3517041, 38.2296444]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a0d7e95182d65bc0d2dad9fc641d434004e275fd82d65bc0149c55fa641d4340b1e31afa82d65bc0aaa91bde621d43408fd1f01c80d65bc0396403e9621d4340e2cf4b2080d65bc0bac61d25651d4340a6272cf180d65bc067c8c221651d43406566b0f380d65bc0252f21d5661d43402876d95482d65bc013f241cf661d4340a0d7e95182d65bc0d2dad9fc641d4340",-111.35166471111111,38.229643588888884)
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

    # Full trace: main block V0..V0+7.7 plus centred north protrusion
    # (u CU-4.17..CU+3.20, to V1) -- no discarded depth.
    mn=V0+7.68; pa,pb=CU-4.17,CU+3.20
    s.box(U0,U1,V0,mn,0,0.40,mat="trim"); s.box(pa,pb,mn,V1,0,0.40,mat="trim")
    s.walls(U0,U1,V0,mn,0.40,3.6); s.walls(pa,pb,mn,V1,0.40,3.6)
    s.roof_hip(U0,U1,V0,mn,3.6,5.2,3.0,over=0.45)
    s.roof_hip(pa,pb,mn-0.7,V1,3.6,4.85,2.2,over=0.40)
    W((U0,V0),(U1,V0),[0.5],1.70,0.40,2.85)
    W((U0,V0),(U1,V0),[0.13,0.25,0.75,0.87],1.05,1.15,2.95)
    for t in (0.13,0.25,0.5,0.75,0.87):
        u=U0+Wd*t; s.box(u-0.68,u+0.68,V0-0.09,V0-0.02,3.02,3.20,mat="trim")
    W((U0,V0),(U0,mn),[0.35,0.70],1.05,1.15,2.95)
    W((U1,V0),(U1,mn),[0.35,0.70],1.05,1.15,2.95)
    W((pa,V1),(pb,V1),[0.30,0.70],1.05,1.15,2.95)
    W((pa,mn),(pa,V1),[0.5],1.05,1.15,2.95); W((pb,mn),(pb,V1),[0.5],1.05,1.15,2.95)
    # Hip portico with entablature (documented; projects south of trace wall).
    s.roof_hip(CU-1.7,CU+1.7,V0-2.0,V0+0.35,3.05,3.75,0.85,over=0.28)
    s.box(CU-1.7,CU+1.7,V0-2.0,V0-1.78,2.78,3.05,mat="trim")
    s.box(CU-1.7,CU-1.48,V0-2.0,V0+0.2,2.78,3.05,mat="trim")
    s.box(CU+1.48,CU+1.7,V0-2.0,V0+0.2,2.78,3.05,mat="trim")
    for u in (CU-1.45,CU+1.45): s.column(u,V0-1.75,0.40,2.78,0.13)
    s.band(U0,U1,V0,mn,3.32,3.6,mat="trim",off=0.07)
    for u,v in ((U1-2.2,CV-0.5),(CU-2.5,V1-2.0)):
        s.cyl(u,v,0.11,4.2,5.95,mat="accent",seg=8)
    s.steps(((U0,V0-2.0),(U1,V0-2.0)),0.5,w=1.9,top=0.40,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: full trace incl. centred north protrusion; portico entablature, tall stovepipes.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
