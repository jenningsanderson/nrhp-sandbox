#!/usr/bin/env python3
"""Butler, William F., House (168 S. 300 West, St. George).
Evidence: Pre-1890 adobe T-plan house built in stages, exposed adobe brick on cut red sandstone foundation, tall flat-arched 6/6 sash, steep 12/12 gables with cornice returns, original porch + newer south/west porch on columns, 1983 frame addition NW corner low hip; granary/cellar separate. Photo p.1 viewed east facade: cross-gable front, porch right, tall narrow windows.
MATCH: Candidate 0627a730 nearest 8.1 m, score 31.9, 248 m2 complex trace at 168 S 300 West; identity_held (below 34, staged additions).
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="84002433"; NAME='Butler, William F., House'; GERS="0627a730-91b4-4aac-a5d2-5a9e081f3725"
ANG=0; EAVE=5.2; TOTAL=8.4
WALL=[0.8, 0.64, 0.48, 1]; ROOF=[0.38, 0.32, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-113.5901225125, 37.1051014875)
FOOTPRINTS=[
 {'gersId': '0627a730-91b4-4aac-a5d2-5a9e081f3725', 'version': 2, 'outline': [[-113.5901558, 37.1051141], [-113.5902211, 37.1051139], [-113.5902209, 37.1050704], [-113.590126, 37.1050707], [-113.5901259, 37.1050415], [-113.5899868, 37.105042], [-113.5899875, 37.1051799], [-113.5901561, 37.1051794], [-113.5901558, 37.1051141]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dd22d51cc5655cc09becfa60748d42402f7ab82ec6655cc0716d4d5f748d42409bbae12dc6655cc08ae365f2728d42403ca1d79fc4655cc04822eaf4728d424072416c9fc4655cc0849cf7ff718d424097c4fe57c2655cc06c5a2904728d42402063ee5ac2655cc02959f388768d42403c42171ec5655cc0409bc184768d4240dd22d51cc5655cc09becfa60748d4240",-113.5901225125,37.1051014875)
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
    s.box(U0+0.6,U1-0.6,V0+0.6,V1-0.6,0,0.7,mat='trim')
    # main block (east-west) + cross-gable front bay east + north trunk of T
    s.walls(U0+1.0,CU+3.4,V0+2.4,CV+2.8,0.7,5.2)
    s.roof_gable(U0+1.0,CU+3.4,V0+2.4,CV+2.8,5.2,8.4,axis='u',over=0.4)
    s.walls(CU+2.2,U1-0.8,CV-3.4,CV+3.4,0.7,5.0)
    s.roof_gable(CU+2.2,U1-0.8,CV-3.4,CV+3.4,5.0,8.2,axis='u',over=0.4)
    s.walls(CU-3.2,CU+1.6,CV+2.8,V1-1.2,0.7,4.6)
    s.roof_gable(CU-3.2,CU+1.6,CV+2.8,V1-1.2,4.6,7.2,axis='v',over=0.35)
    # cut red sandstone foundation band vs exposed adobe above
    s.band(U0+1.0,CU+3.4,V0+2.4,CV+2.8,0.0,0.75,mat='accent',off=0.10)
    s.band(CU+2.2,U1-0.8,CV-3.4,CV+3.4,0.0,0.75,mat='accent',off=0.10)
    # cornice returns on cross gable (trim eave slabs)
    s.box(U1-1.05,U1-0.55,CV-3.75,CV+3.75,4.95,5.18,mat='trim')
    # 1983 frame addition NW (cream trim siding), low hip, stepped lower than adobe
    s.walls(U0+0.8,CU-3.4,CV+2.4,V1-0.8,0.7,3.35,mat='trim')
    s.roof_hip(U0+0.8,CU-3.4,CV+2.4,V1-0.8,3.35,5.0,inset=2.2,over=0.35)
    for hh in (1.25,1.8,2.35,2.9):
        s.box(U0+1.0,CU-3.6,V1-0.88,V1-0.76,hh,hh+0.06,mat='roof')
    # east cross-gable front: tall flat-arched sash, door, attic window
    W((U1-0.8,CV-3.4),(U1-0.8,CV+3.4),[0.5],1.2,0.7,3.6,'arch')
    W((U1-0.8,CV-3.4),(U1-0.8,CV+3.4),[0.18,0.82],1.0,1.4,4.2,'arch')
    W((U1-0.8,CV-3.4),(U1-0.8,CV+3.4),[0.5],0.8,5.6,7.0)
    # south/west porch on columns
    PORCH(U0+1.0,CU+3.4,V0+0.5,V0+2.4,0.7,3.9,'S',ncol=7)
    PORCH(U0+0.05,U0+1.0,V0+2.4,CV+2.8,0.7,3.9,'W',ncol=4)
    # tall sash rhythm south/north/west
    W((U0+1.6,V0+2.4),(CU+2.8,V0+2.4),[0.14,0.38,0.62,0.86],1.0,1.4,4.2,'arch')
    W((CU-2.8,V1-1.2),(CU+1.2,V1-1.2),[0.3,0.7],1.0,1.4,3.9,'arch')
    W((CU+2.8,CV-3.4),(U1-1.4,CV-3.4),[0.35,0.75],1.0,1.4,4.2,'arch')
    W((CU+2.8,CV+3.4),(U1-1.4,CV+3.4),[0.35,0.75],1.0,1.4,4.2,'arch')
    W((U0+1.2,V1-0.8),(CU-3.8,V1-0.8),[0.22,0.5,0.78],0.9,1.3,3.0)
    W((CU-2.8,CV+2.8),(CU+1.2,CV+2.8),[0.3,0.7],0.95,1.4,3.9,'arch')
    s.chimney(CU-0.8,CV+0.2,6.7,9.0,w=0.62,mat='wall')
    s.chimney(CU+5.6,CV,6.5,8.8,w=0.62,mat='wall')
    s.band(U0+1.0,CU+3.4,V0+2.4,CV+2.8,4.85,5.2,mat='trim',off=0.09)
    s.brackets(((U0+1.4,V0+2.35),(CU+3.0,V0+2.35)),4.85,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2/steep ridge 8.4 m from photo vs ~15 m depth.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
