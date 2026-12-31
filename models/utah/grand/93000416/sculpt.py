#!/usr/bin/env python3
"""Star Hall (159 E. Center St., Moab).
Evidence: Star Hall (1905-06), 159 E Center St, Moab. Section 7 + Photos pp.1-2 viewed. Richardsonian Romanesque T-plan hall, narrow gable end south to Center, wide T top rear north, long sides 69.5ft, 21 courses rock-faced ashlar reddish-pink sandstone, main N-S gable + smaller cross-gables lower ridges, pedimented gable ends (south shake/Pabsco tile), wide eaves, round-arched central entrance double doors sidelights/fanlight, paired arched windows flanking, arched side windows, 'STAR HALL' letters (lettering not modelled), 3 steps, water table.
MATCH: Identity-held: nearest candidate 15.4m score 24.6, 158m2 16.6x9.5m rectangle north of NRHP point converging rear wide T-top (published GPS 38.573854,-109.547186 at its north edge); front stem trace absent/merged southward, Center Street Gym 11fa53dd (741m2 east, named) and Moab City Hall b49f58f1 rejected by name/size. Model T massing rooted in rear trace, front stem modelled south within/just beyond trace. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="93000416"; NAME='Star Hall'; GERS="68576327-ac01-48bc-892f-089e6352415f"
ANG=0; EAVE=5.2; TOTAL=8.6
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.3, 0.22, 0.18, 1]; ACCENT=[0.2, 0.14, 0.11, 1]; TEXTURE="ashlar"
ANCHOR=(-109.5472884, 38.5738044)
FOOTPRINTS=[
 {'gersId': '68576327-ac01-48bc-892f-089e6352415f', 'version': 2, 'outline': [[-109.547212, 38.57377], [-109.547212, 38.573856], [-109.547403, 38.573856], [-109.547403, 38.57377], [-109.547212, 38.57377]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a4fe7a8505635bc085b69c4b71494340a4fe7a8505635bc0834e081d74494340deae97a608635bc0834e081d74494340deae97a608635bc085b69c4b71494340a4fe7a8505635bc085b69c4b71494340",-109.5472884,38.5738044)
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

    # Rear top in trace; front stem extrapolated south (flagged README).
    # Foundations under volumes only, no bbox slab.
    s.box(U0,U1,V0,V1,0,0.70,mat="accent")
    s.box(CU-3.6,CU+3.6,V0-7,V0+1,0,0.70,mat="accent")
    s.walls(U0,U1,V0,V1,0.70,5.2)
    s.walls(CU-3.6,CU+3.6,V0-7,V0+1,0.70,5.2)
    s.roof_gable(CU-3.6,CU+3.6,V0-7,V1,5.2,8.6,axis="v",over=0.55,mat="roof",gable="accent")
    s.roof_gable(U0,U1,V0,V1,5.2,7.65,axis="u",over=0.50,mat="roof",gable="accent")
    s.band(U0,U1,V0,V1,0.70,1.02,mat="trim",off=0.10)
    s.band(CU-3.6,CU+3.6,V0-7,V0+1,0.70,1.02,mat="trim",off=0.10)
    for i in range(6):
        h=1.45+i*0.62; s.band(U0,U1,V0,V1,h,h+0.05,mat="accent",off=0.025)
    W((CU-3.6,V0-7),(CU+3.6,V0-7),[0.5],1.75,0.70,3.75,kind="arch")
    W((CU-3.6,V0-7),(CU+3.6,V0-7),[0.345,0.655],0.42,0.85,3.35,kind="arch")
    W((CU-3.6,V0-7),(CU+3.6,V0-7),[0.5],1.35,3.85,4.45,kind="arch")
    W((CU-3.6,V0-7),(CU+3.6,V0-7),[0.14,0.27,0.73,0.86],0.80,1.55,4.0,kind="arch")
    s.win(((CU-3.6,V0-7),(CU+3.6,V0-7)),0.5,0.85,6.15,6.85,"disc")
    s.box(CU-1.7,CU+1.7,V0-7.14,V0-6.96,4.62,5.02,mat="accent")
    for sd in (CU-3.6,CU+3.6):
        W((sd,V0-7),(sd,V0),[0.28,0.58,0.86],0.85,1.55,4.0,kind="arch")
    W((U0,V0),(U0,V1),[0.32,0.68],0.85,1.55,4.0,kind="arch")
    W((U1,V0),(U1,V1),[0.32,0.68],0.85,1.55,4.0,kind="arch")
    W((U0,V1),(U1,V1),[0.28,0.5,0.72],0.85,1.55,4.0,kind="arch")
    s.band(U0,U1,V0,V1,4.88,5.2,mat="accent",off=0.10)
    s.chimney(CU-3.4,CV+0.6,6.9,8.55,0.42,mat="accent")
    s.chimney(CU+3.8,CV+1.2,6.9,8.55,0.42,mat="accent")
    s.chimney(CU+0.8,V0-4.5,7.9,9.15,0.40,mat="accent")
    s.steps(((CU-3.6,V0-7),(CU+3.6,V0-7)),0.5,w=2.3,top=0.70,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5: foundations under T volumes only, stem extrapolated flagged, red ashlar, pedimented gables, water table.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
