#!/usr/bin/env python3
"""Main Building of Dixie College (86 S. Main St., St. George).
Evidence: 1911 Richardsonian Romanesque school, rough-faced red sandstone on grey volcanic foundation, raised basement + two full stories, hipped central mass, projecting gabled bays on each elevation with pent ends/patterned shingle, wide eaves, coupled brackets, round-arched entrance pavilion, tripartite window above, tall chimney; photo p.1 viewed from southeast. Now St. George Children's Museum.
MATCH: Candidate 8ffa3e27 named 'St. George Childrens Museum' (current use of this building), 16.1 m, score 23.9, 868 m2; name identity strong, accepted without held flag.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="80003988"; NAME='Main Building of Dixie College'; GERS="8ffa3e27-9176-47f2-a3d8-3d1ef28fc9d7"
ANG=0; EAVE=11.4; TOTAL=15.6
WALL=[0.68, 0.42, 0.32, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.58381150000001, 37.10683665714286)
FOOTPRINTS=[
 {'gersId': '8ffa3e27-9176-47f2-a3d8-3d1ef28fc9d7', 'version': 2, 'outline': [[-113.5838706, 37.1069396], [-113.5839824, 37.10694], [-113.5839827, 37.1068873], [-113.5841122, 37.1068878], [-113.5841128, 37.1067905], [-113.5839856, 37.10679], [-113.583986, 37.106736], [-113.5838732, 37.1067356], [-113.5838733, 37.1067201], [-113.5837543, 37.1067196], [-113.5837542, 37.1067345], [-113.5836414, 37.106734], [-113.583641, 37.1067994], [-113.5835975, 37.1067992], [-113.5835972, 37.1068385], [-113.583597, 37.1068684], [-113.5836467, 37.1068686], [-113.5836462, 37.106939], [-113.5837584, 37.1069394], [-113.5837583, 37.1069509], [-113.5838705, 37.1069514], [-113.5838706, 37.1069396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000002306cb225e655cc0db526232b08d4240225cb7f75f655cc02f51bd35b08d4240827bf9f85f655cc0caeda87bae8d4240750c231862655cc0b3abda7fae8d4240334ba71a62655cc00283a44fab8d42407055230560655cc019c5724bab8d424099d4d00660655cc026a77686a98d4240b2c0b22d5e655cc0d3a81b83a98d42407c201e2e5e655cc0b5a91501a98d42408fd9fe3a5c655cc0cdebe3fca88d4240c579933a5c655cc06e6de179a98d4240de6575615a655cc086afaf75a98d4240b4e6c75f5a655cc0c01d4d9aab8d4240c02154a959655cc0969e9f98ab8d4240610212a859655cc013ba4be2ac8d4240cc423ba759655cc0e97c1dddad8d4240c63ab0775a655cc012fccadead8d4240d25b97755a655cc05ed5592db08d4240fa30314c5c655cc0b2d3b430b08d424030d1c54b5c655cc08ee32c91b08d424059a65f225e655cc076a15e95b08d42402306cb225e655cc0db526232b08d4240",-113.58381150000001,37.10683665714286)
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
    s.box(U0+2.0,U1-2.0,V0+1.6,V1-1.6,0,1.6,mat='trim')
    # central hipped mass
    s.walls(U0+4.0,U1-4.0,V0+3.4,V1-3.4,1.6,11.4)
    s.roof_hip(U0+4.0,U1-4.0,V0+3.4,V1-3.4,11.4,15.6,inset=7.0,over=0.6)
    # projecting gabled bays: south entrance bay, north bay, end bays
    s.walls(CU-4.2,CU+4.2,V0+1.6,V0+3.8,1.6,10.6)
    s.roof_gable(CU-4.2,CU+4.2,V0+1.6,V0+3.8,10.6,14.2,axis='v',over=0.45)
    s.walls(CU-4.2,CU+4.2,V1-3.8,V1-1.6,1.6,10.6)
    s.roof_gable(CU-4.2,CU+4.2,V1-3.8,V1-1.6,10.6,14.2,axis='v',over=0.45)
    s.walls(U0+2.0,U0+4.4,CV-4.2,CV+4.2,1.6,10.6)
    s.roof_gable(U0+2.0,U0+4.4,CV-4.2,CV+4.2,10.6,14.2,axis='u',over=0.45)
    s.walls(U1-4.4,U1-2.0,CV-4.2,CV+4.2,1.6,10.6)
    s.roof_gable(U1-4.4,U1-2.0,CV-4.2,CV+4.2,10.6,14.2,axis='u',over=0.45)
    # south entrance pavilion: round arch, tripartite window, gable window
    W((CU-4.2,V0+1.6),(CU+4.2,V0+1.6),[0.5],2.4,1.6,6.0,'arch')
    W((CU-4.2,V0+1.6),(CU+4.2,V0+1.6),[0.32,0.5,0.68],1.05,7.2,10.2)
    W((CU-4.2,V0+1.6),(CU+4.2,V0+1.6),[0.5],0.9,11.2,13.0)
    s.steps(((CU-2.0,V0+1.4),(CU+2.0,V0+1.4)),0.5,w=3.4,top=1.6,n=6)
    W((CU-4.2,V1-1.6),(CU+4.2,V1-1.6),[0.32,0.5,0.68],1.05,3.2,6.4)
    W((CU-4.2,V1-1.6),(CU+4.2,V1-1.6),[0.32,0.5,0.68],1.05,7.2,10.2)
    # dense grouped windows, two floors + basement, all elevations
    for vv,sgn in ((V0+3.4,-1),(V1-3.4,1)):
        W((U0+4.8,vv),(CU-4.8,vv),[0.18,0.5,0.82],1.25,3.2,6.4)
        W((U0+4.8,vv),(CU-4.8,vv),[0.18,0.5,0.82],1.25,7.2,10.2)
        W((CU+4.8,vv),(U1-4.8,vv),[0.18,0.5,0.82],1.25,3.2,6.4)
        W((CU+4.8,vv),(U1-4.8,vv),[0.18,0.5,0.82],1.25,7.2,10.2)
        W((U0+4.8,vv),(U1-4.8,vv),[0.1,0.3,0.5,0.7,0.9],0.9,0.4,1.5)
    W((U0+2.0,CV-3.8),(U0+2.0,CV+3.8),[0.28,0.5,0.72],1.1,3.2,6.4)
    W((U0+2.0,CV-3.8),(U0+2.0,CV+3.8),[0.28,0.5,0.72],1.1,7.2,10.2)
    W((U1-2.0,CV-3.8),(U1-2.0,CV+3.8),[0.28,0.5,0.72],1.1,3.2,6.4)
    W((U1-2.0,CV-3.8),(U1-2.0,CV+3.8),[0.28,0.5,0.72],1.1,7.2,10.2)
    s.chimney(CU+9.5,V1-5.2,12.6,16.4,w=1.1)
    s.band(U0+4.0,U1-4.0,V0+3.4,V1-3.4,10.9,11.4,mat='trim',off=0.1)
    s.band(U0+4.0,U1-4.0,V0+3.4,V1-3.4,6.7,7.0,mat='trim',off=0.07)
    s.brackets(((U0+4.6,V0+3.3),(U1-4.6,V0+3.3)),10.9,n=22)
    s.brackets(((U0+4.6,V1-3.3),(U1-4.6,V1-3.3)),10.9,n=22)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4/hip ridge 15.6 m: basement+2 stories from photo vs ~42 m length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
