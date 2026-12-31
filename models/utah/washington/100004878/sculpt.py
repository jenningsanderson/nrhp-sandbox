#!/usr/bin/env python3
"""Toquerville Hall (212 North Toquerville Blvd., Toquerville).
Evidence: One-story Greek Revival temple-form meetinghouse facing west: taller/wider 1879 west addition with cornice returns and paired Italianate brackets, smaller 1867 section behind (east), belfry on west gable (bell from Silver Reef), stuccoed adobe on stone foundation with stone water table, tall side windows; 2005 L-shaped Neo-Traditional city-office ell at rear (east), gable ridge N-S, reads as distinct building. Nomination photo/elevations/floor plan viewed.
MATCH: Candidate e1468b57 point-in-footprint, score 90.0, 394 m2 incl. 2005 ell; accepted.
Frame: u at 8 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="100004878"; NAME='Toquerville Hall'; GERS="e1468b57-4e72-4b07-bd0d-f1591b789ec3"
ANG=8; EAVE=5.2; TOTAL=10.4
WALL=[0.86, 0.78, 0.66, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-113.2846576, 37.254941083333335)
FOOTPRINTS=[
 {'gersId': 'e1468b57-4e72-4b07-bd0d-f1591b789ec3', 'version': 2, 'outline': [[-113.284638, 37.2549195], [-113.2848168, 37.2548993], [-113.2848047, 37.2548313], [-113.2844934, 37.2548663], [-113.2845301, 37.2550725], [-113.2846626, 37.2550576], [-113.284638, 37.2549195]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ba4c4d8237525cc06ccec133a1a042407d563e703a525cc0fba24e8aa0a04240d00f7e3d3a525cc0a3bfe14f9ea04240623bce2335525cc020ad7b759fa04240918ebcbd35525cc0f2cd3637a6a042403d597be937525cc0524c39baa5a04240ba4c4d8237525cc06ccec133a1a04240",-113.2846576,37.254941083333335)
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
    # west 1879 hall, 1867 section, 2005 rear ell (within merged trace)
    s.box(U0,U1,V0,V1,0,0.45,mat='trim')
    s.walls(U0+1.0,CU-1.5,CV-5.6,CV+5.6,0.45,5.2)
    s.roof_gable(U0+1.0,CU-1.5,CV-5.6,CV+5.6,5.2,8.2,axis='u',over=0.4)
    s.walls(CU-1.5,CU+5.5,CV-4.6,CV+4.6,0.45,4.5)
    s.roof_gable(CU-1.5,CU+5.5,CV-4.6,CV+4.6,4.5,7.0,axis='u',over=0.35)
    s.walls(CU+5.5,U1-0.6,CV-8.2,CV+8.2,0.45,4.0)
    s.roof_gable(CU+5.5,U1-0.6,CV-8.2,CV+8.2,4.0,6.4,axis='v',over=0.35)
    # west front: central door, flanking tall windows, belfry
    W((U0+1.0,CV-5.6),(U0+1.0,CV+5.6),[0.5],1.5,0.45,3.2,'door')
    W((U0+1.0,CV-5.6),(U0+1.0,CV+5.6),[0.18,0.82],1.0,1.4,4.2)
    W((U0+1.0,CV-5.6),(U0+1.0,CV+5.6),[0.5],0.8,5.6,7.0)
    s.box(U0+1.5,U0+3.1,CV-0.8,CV+0.8,7.6,9.3,mat='wall')
    W((U0+1.5,CV-0.8),(U0+1.5,CV+0.8),[0.5],0.85,8.0,9.1,'arch')
    W((U0+1.5,CV-0.8),(U0+3.1,CV-0.8),[0.5],0.85,8.0,9.1,'arch')
    W((U0+1.5,CV+0.8),(U0+3.1,CV+0.8),[0.5],0.85,8.0,9.1,'arch')
    s.pyramid(U0+2.3,CV,1.05,1.05,9.3,10.4)
    s.cyl(U0+2.3,CV,0.09,10.3,10.9,mat='trim',seg=6)
    s.steps(((U0+0.2,CV-1.6),(U0+0.2,CV+1.6)),0.5,w=2.6,top=0.9,n=4)
    # tall side windows, regular bays both halls
    W((U0+1.6,CV-5.6),(CU-2.0,CV-5.6),[0.14,0.38,0.62,0.86],1.05,1.4,4.3)
    W((U0+1.6,CV+5.6),(CU-2.0,CV+5.6),[0.14,0.38,0.62,0.86],1.05,1.4,4.3)
    W((CU-1.0,CV-4.6),(CU+5.0,CV-4.6),[0.2,0.5,0.8],0.95,1.3,3.8)
    W((CU-1.0,CV+4.6),(CU+5.0,CV+4.6),[0.2,0.5,0.8],0.95,1.3,3.8)
    # 2005 ell windows/door (plainer rhythm)
    W((CU+6.0,CV-8.2),(U1-1.2,CV-8.2),[0.2,0.5,0.8],1.0,1.2,3.2)
    W((CU+6.0,CV+8.2),(U1-1.2,CV+8.2),[0.2,0.5,0.8],1.0,1.2,3.2)
    W((U1-0.6,CV-8.2),(U1-0.6,CV+8.2),[0.3,0.7],1.0,1.2,3.2)
    W((U1-0.6,CV-8.2),(U1-0.6,CV+8.2),[0.5],1.2,0.45,2.7,'door')
    s.chimney(U0+4.5,CV-3.5,6.8,8.9,w=0.7)
    s.band(U0+1.0,CU-1.5,CV-5.6,CV+5.6,4.85,5.2,mat='trim',off=0.09)
    s.band(U0+1.0,CU+5.5,CV-5.6,CV+5.6,0.45,0.85,mat='trim',off=0.07)
    s.brackets(((U0+1.4,CV-5.65),(CU-1.9,CV-5.65)),4.85,n=14)
    s.brackets(((U0+1.4,CV+5.65),(CU-1.9,CV+5.65)),4.85,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1879 eave 5.2/ridge 8.2, belfry to 10.4 m from elevation drawings vs ~12 m hall width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
