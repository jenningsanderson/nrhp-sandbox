#!/usr/bin/env python3
"""La Verkin Hydroelectric Power Plant (Off South State St., La Verkin).
Evidence: 1929 two-story square brick power plant facing west, concrete foundation, medium gable roof ridge E-W with terra-cotta tiles and exposed rafters, soldier-bond brick bands at lintel levels; west elevation symmetrical 3 bays, central entrance, large multi-pane steel windows flanking below, three steel casements above, gable-apex window; half-story north entrance into hillside. Nomination photos viewed.
MATCH: Candidate e68b3618 point-in-footprint, score 90.0, 113 m2; accepted.
Frame: u at -17 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="100007777"; NAME='La Verkin Hydroelectric Power Plant'; GERS="e68b3618-85bf-4aa9-b124-002772620c14"
ANG=-17; EAVE=7.0; TOTAL=9.4
WALL=[0.62, 0.36, 0.26, 1]; ROOF=[0.55, 0.32, 0.22, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-113.279516925, 37.19589605)
FOOTPRINTS=[
 {'gersId': 'e68b3618-85bf-4aa9-b124-002772620c14', 'version': 2, 'outline': [[-113.279476, 37.1958367], [-113.2794417, 37.1959276], [-113.2795579, 37.1959554], [-113.2795921, 37.1958645], [-113.279476, 37.1958367]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000015014eefe2515cc0a4ed4e2d11994240e0a8705fe2515cc01f31d52714994240a975d146e4515cc0c03c091115994240146e43d6e4515cc044f982161299424015014eefe2515cc0a4ed4e2d11994240",-113.279516925,37.19589605)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def PORCH(u0,u1,v0,v1,deck,roofh,edge,ncol=4):
        s.box(u0,u1,v0,v1,0,deck,mat='trim')
        s.box(u0-0.15,u1+0.15,v0-0.15,v1+0.15,roofh,roofh+0.18,mat='roof')
        if edge in 'SN':
            v=v0+0.25 if edge=='S' else v1-0.25
            for i in range(ncol):
                u=u0+0.3+(u1-u0-0.6)*i/max(1,ncol-1); s.column(u,v,deck,roofh,r=0.11)
            s.rail(((u0+0.2,v),(u1-0.2,v)),deck+0.05,deck+0.85,n=max(5,int((u1-u0)*2)))
        else:
            u=u0+0.25 if edge=='W' else u1-0.25
            for i in range(ncol):
                v=v0+0.3+(v1-v0-0.6)*i/max(1,ncol-1); s.column(u,v,deck,roofh,r=0.11)
            s.rail(((u,v0+0.2),(u,v1-0.2)),deck+0.05,deck+0.85,n=max(5,int((v1-v0)*2)))
    def FLAT(u0,u1,v0,v1,h,par=0.45):
        s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h,h+0.22,mat='roof')
        s.band(u0,u1,v0,v1,h+0.22,h+0.22+par,mat='wall',off=0.02)
    s.box(U0+0.3,U1-0.3,V0+0.3,V1-0.3,0,0.6,mat='trim')
    s.walls(U0+0.3,U1-0.3,V0+0.3,V1-0.3,0.6,7.0)
    s.roof_gable(U0+0.3,U1-0.3,V0+0.3,V1-0.3,7.0,9.4,axis='u',over=0.4)
    # west front (u-): central door, large steel windows, 3 casements, apex window
    W((U0+0.3,V0+0.3),(U0+0.3,V1-0.3),[0.5],1.6,0.6,3.4,'door')
    W((U0+0.3,V0+0.3),(U0+0.3,V1-0.3),[0.16,0.84],1.9,1.3,3.6)
    W((U0+0.3,V0+0.3),(U0+0.3,V1-0.3),[0.18,0.5,0.82],1.5,4.6,6.5)
    W((U0+0.3,V0+0.3),(U0+0.3,V1-0.3),[0.5],0.8,7.5,8.5)
    # side/east steel windows, regular
    W((U0+0.8,V0+0.3),(U1-0.8,V0+0.3),[0.2,0.5,0.8],1.6,1.3,3.6)
    W((U0+0.8,V0+0.3),(U1-0.8,V0+0.3),[0.2,0.5,0.8],1.4,4.6,6.5)
    W((U0+0.8,V1-0.3),(U1-0.8,V1-0.3),[0.25,0.75],1.6,1.3,3.6)
    W((U0+0.8,V1-0.3),(U1-0.8,V1-0.3),[0.25,0.75],1.4,4.6,6.5)
    W((U0+0.8,V1-0.3),(U1-0.8,V1-0.3),[0.5],1.2,2.6,4.8,'door')
    W((U1-0.3,V0+0.3),(U1-0.3,V1-0.3),[0.25,0.75],1.6,1.3,3.6)
    W((U1-0.3,V0+0.3),(U1-0.3,V1-0.3),[0.25,0.5,0.75],1.4,4.6,6.5)
    W((U1-0.3,V0+0.3),(U1-0.3,V1-0.3),[0.5],0.8,7.5,8.5)
    s.band(U0+0.3,U1-0.3,V0+0.3,V1-0.3,3.6,3.9,mat='trim',off=0.06)
    s.band(U0+0.3,U1-0.3,V0+0.3,V1-0.3,6.5,6.8,mat='trim',off=0.06)
    s.brackets(((U0+0.5,V0+0.25),(U1-0.5,V0+0.25)),7.0,n=10)
    s.brackets(((U0+0.5,V1-0.25),(U1-0.5,V1-0.25)),7.0,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/ridge 9.4 m: two industrial stories vs ~10.5 m square plan.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
