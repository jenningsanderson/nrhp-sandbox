#!/usr/bin/env python3
"""Moab LDS Church (Off U.S. 160, Moab).
Evidence: Moab LDS Church (1888-89, rear T extension), 45 N 200 East, Moab (DUP building). Section 7 + Photos pp.1-4 viewed. One-story stuccoed adobe, rock foundation, I-plan extended to T, gable end to road (south), boxed cornice returns, belfry on ridge over main entrance with pyramidal cap + bell, slender decorative brick chimneys at extension ends, 3 two-over-two windows each side original, pedimented single door, circular window over door lost. Log cabin at SE corner of lot is separate NRHP Moab Cabin, NOT modelled.
MATCH: REASSIGNED/identity-held: top 675f5f61 (49m2 9.3x5.3m, 13.2m) rejected as too small for T-plan church (extension/cabin-scale trace); chosen 7f1a2acc 93m2 8.2x11.4m N-S rectangle 28.8m east, orientation/size converge gable-to-road stem; 8bbe0489 96m2 square north may be rear T-extension split trace (not chosen, gap between traces). Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003907"; NAME='Moab LDS Church'; GERS="7f1a2acc-6051-481a-9104-820a8760ef14"
ANG=0; EAVE=4.2; TOTAL=8.75
WALL=[0.82, 0.77, 0.67, 1]; ROOF=[0.28, 0.25, 0.23, 1]; ACCENT=[0.34, 0.22, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-109.5456484, 38.5741898)
FOOTPRINTS=[
 {'gersId': '7f1a2acc-6051-481a-9104-820a8760ef14', 'version': 1, 'outline': [[-109.545686, 38.574231], [-109.545686, 38.574128], [-109.545592, 38.574128], [-109.545592, 38.574231], [-109.545686, 38.574231]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a5f8f884ec625bc0b8acc26680494340a5f8f884ec625bc0e4dbbb067d494340643db5faea625bc0e4dbbb067d494340643db5faea625bc0b8acc26680494340a5f8f884ec625bc0b8acc26680494340",-109.5456484,38.5741898)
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

    s.box(CU-2.75,CU+2.75,V0-0.1,V1-2.4,0,0.50,mat="accent")
    s.box(U0-0.1,U1+0.1,V1-4.6,V1+0.1,0,0.50,mat="accent")
    s.walls(CU-2.6,CU+2.6,V0,V1-2.5,0.50,4.2)
    s.walls(U0,U1,V1-4.5,V1,0.50,4.2)
    s.roof_gable(CU-2.6,CU+2.6,V0,V1-2.5,4.2,6.75,axis="v",over=0.42)
    s.roof_gable(U0,U1,V1-4.5,V1,4.2,6.25,axis="u",over=0.42)
    W((CU-2.6,V0),(CU+2.6,V0),[0.5],1.15,0.50,2.85); head_s(CU,V0,1.65,2.95)
    for sd in (CU-2.6,CU+2.6):
        W((sd,V0),(sd,V1-4.5),[0.22,0.52,0.82],0.90,1.30,3.35)
    W((U0,V1-4.5),(U0,V1),[0.5],0.90,1.30,3.35); W((U1,V1-4.5),(U1,V1),[0.5],0.90,1.30,3.35)
    W((U0,V1),(U1,V1),[0.32,0.68],0.90,1.30,3.35)
    for v in (V0,V1-2.5):
        s.box(CU-2.6,CU-1.5,v-0.10,v+0.10,3.95,4.2,mat="trim")
        s.box(CU+1.5,CU+2.6,v-0.10,v+0.10,3.95,4.2,mat="trim")
    s.band(CU-2.6,CU+2.6,V0,V1-2.5,3.95,4.2,mat="trim",off=0.07)
    # Tall open belfry on ridge over entrance, visible bell, pyramid cap.
    tw=1.05; tv=V0+1.25
    s.box(CU-tw/2,CU+tw/2,tv-tw/2,tv+tw/2,6.15,7.05,mat="trim")
    s.box(CU-tw/2-0.08,CU+tw/2+0.08,tv-tw/2-0.08,tv+tw/2+0.08,7.05,7.18,mat="accent")
    for du in (-tw/2+0.07,tw/2-0.07):
        for dv in (-tw/2+0.07,tw/2-0.07):
            s.box(CU+du-0.07,CU+du+0.07,tv+dv-0.07,tv+dv+0.07,7.18,7.95,mat="accent")
    s.cyl(CU,tv,0.22,7.32,7.72,mat="accent",seg=10)
    s.cone(CU,tv,0.28,7.72,7.90,mat="accent",seg=10)
    s.box(CU-tw/2-0.10,CU+tw/2+0.10,tv-tw/2-0.10,tv+tw/2+0.10,7.95,8.07,mat="trim")
    s.pyramid(CU,tv,0.82,0.82,8.07,8.75,mat="roof")
    s.chimney(U0+0.65,V1-2.2,5.0,6.85,0.38,mat="accent")
    s.chimney(U1-0.65,V1-2.2,5.0,6.85,0.38,mat="accent")
    s.steps(((CU-2.6,V0),(CU+2.6,V0)),0.5,w=1.5,top=0.50,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: tall open belfry + bell, lost circular window deleted, pedimented door, slim chimneys.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
