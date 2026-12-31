#!/usr/bin/env python3
"""Jepson, James, Jr., House (15 East Jepson, Virgin).
Evidence: 1877 two-story double-cell coursed-ashlar limestone house facing south on Jepson St; full-width porches both levels with square wood columns on plinths and unturned balustrade; six-bay facade, two central entry bays both levels; rear (north-east) 1.5-story ell with covered porch and two dormers, raised roof; chimneys on gable ends. Photo p.1 viewed (south front).
MATCH: Candidate 8012c691 score 35.5, 4.5 m, 141 m2, margin 26.5 over next; accepted.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="00000732"; NAME='Jepson, James, Jr., House'; GERS="8012c691-49a2-499f-b57e-251a326f36d2"
ANG=0; EAVE=6.4; TOTAL=8.8
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.18645409999999, 37.199582)
FOOTPRINTS=[
 {'gersId': '8012c691-49a2-499f-b57e-251a326f36d2', 'version': 1, 'outline': [[-113.1865141, 37.199642], [-113.1865141, 37.199522], [-113.1863941, 37.199522], [-113.1863941, 37.199642], [-113.1865141, 37.199642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008befd5d8ef4b5cc03a747ade8d9942408befd5d8ef4b5cc0906ad8ef89994240b6ea84e1ed4b5cc0906ad8ef89994240b6ea84e1ed4b5cc03a747ade8d9942408befd5d8ef4b5cc03a747ade8d994240",-113.18645409999999,37.199582)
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
    # main double-cell block (south) + rear ell (north-east), within trace
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0+0.2,U1-0.2,V0+1.9,CV+1.2,0.5,6.4)
    s.roof_gable(U0+0.2,U1-0.2,V0+1.9,CV+1.2,6.4,8.8,axis='u',over=0.35)
    s.walls(CU+0.4,U1-0.2,CV+1.2,V1-0.2,0.5,4.6)
    s.roof_gable(CU+0.4,U1-0.2,CV+1.2,V1-0.2,4.6,6.6,axis='v',over=0.3)
    # double porches, full width, both levels (open, on columns)
    PORCH(U0+0.2,U1-0.2,V0+0.1,V0+1.9,0.5,3.3,'S',ncol=5)
    s.box(U0+0.05,U1-0.05,V0-0.05,V0+2.0,3.48,3.62,mat='trim')
    for i in range(5):
        u=U0+0.5+(Wd-1.0)*i/4; s.column(u,V0+0.35,3.62,6.15,r=0.11)
    s.rail(((U0+0.4,V0+0.35),(U1-0.4,V0+0.35)),3.7,4.5,n=18)
    s.box(U0+0.05,U1-0.05,V0-0.05,V0+2.0,6.15,6.32,mat='roof')
    # six-bay facade behind porch: central pair of doors both levels
    W((U0+0.2,V0+1.9),(U1-0.2,V0+1.9),[0.42,0.58],1.0,0.5,2.7,'door')
    W((U0+0.2,V0+1.9),(U1-0.2,V0+1.9),[0.42,0.58],1.0,3.62,5.8,'door')
    W((U0+0.2,V0+1.9),(U1-0.2,V0+1.9),[0.12,0.27,0.73,0.88],0.95,1.1,2.9)
    W((U0+0.2,V0+1.9),(U1-0.2,V0+1.9),[0.12,0.27,0.73,0.88],0.95,4.2,5.9)
    W((U0+0.2,V0+1.9),(U0+0.2,CV+1.2),[0.35,0.7],0.9,1.1,2.9)
    W((U0+0.2,V0+1.9),(U0+0.2,CV+1.2),[0.35,0.7],0.9,4.2,5.9)
    W((U1-0.2,V0+1.9),(U1-0.2,CV+1.2),[0.4],0.9,4.2,5.9)
    # ell: east porch, dormers, windows
    PORCH(U1-1.7,U1-0.2,CV+1.6,V1-0.4,0.5,3.0,'E',ncol=4)
    s.dormer(CU+2.6,CV+3.4,'E',4.2,w=1.0,h=1.3,depth=1.4)
    s.dormer(CU+2.6,V1-2.2,'E',4.2,w=1.0,h=1.3,depth=1.4)
    W((CU+0.4,V1-0.2),(U1-0.2,V1-0.2),[0.3,0.7],0.9,1.1,2.8)
    W((CU+0.4,CV+1.2),(CU+0.4,V1-0.2),[0.5],0.9,1.1,2.8)
    s.chimney(U0+0.7,CV-1.2,6.4,9.3,w=0.8)
    s.chimney(U1-0.7,CV-1.2,6.4,9.3,w=0.8)
    s.steps(((CU-1.2,V0-0.1),(CU+1.2,V0-0.1)),0.5,w=2.2,top=0.5,n=3)
    s.band(U0+0.2,U1-0.2,V0+1.9,CV+1.2,6.05,6.4,mat='trim',off=0.08)
    s.band(U0+0.2,U1-0.2,V0+1.9,CV+1.2,3.35,3.55,mat='trim',off=0.06)
    s.brackets(((U0+0.3,V0+1.85),(U1-0.3,V0+1.85)),6.05,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 8.8 m: two full stories + gable from photo proportion vs 10.6 m facade width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
