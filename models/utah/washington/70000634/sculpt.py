#!/usr/bin/env python3
"""Old Washington County Courthouse (85 E. 100 North, St. George).
Evidence: 1866-76 courthouse 36'4 x 40'4 ft: basalt basement (jail cells), two salmon-red brick stories above, centered cupola with gallows tower, square-built design; photo p.1 viewed looking north: symmetrical front, two-column pedimented portico with balcony and COURT HOUSE sign, wide entrance stairs, hip roof, domed cupola with weathervane, regular sash windows.
MATCH: Candidate 6fa507f2 score 39.1, 0.9 m, margin 20.1, but 718 m2 merged trace (17x43 m) far larger than documented 11.1x12.3 m block; documented block modelled at north end of trace, identity_held for portion-within-merged-trace.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="70000634"; NAME='Old Washington County Courthouse'; GERS="6fa507f2-c243-438d-8176-1d817a45b04f"
ANG=0; EAVE=10.6; TOTAL=16.8
WALL=[0.72, 0.42, 0.34, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-113.581452525, 37.1109881)
FOOTPRINTS=[
 {'gersId': '6fa507f2-c243-438d-8176-1d817a45b04f', 'version': 2, 'outline': [[-113.5813597, 37.1111808], [-113.5815502, 37.1111793], [-113.5815453, 37.1107954], [-113.5813549, 37.1107969], [-113.5813597, 37.1111808]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000097ad50ff34655cc0b8f8252c3b8e4240dd7e541e38655cc000bf901f3b8e42401f29c70938655cc00cc62d8b2e8e4240a3b72eeb34655cc0c4ffc2972e8e424097ad50ff34655cc0b8f8252c3b8e4240",-113.581452525,37.1109881)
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
    # documented 11.1 x 12.3 m block at north end of merged trace; front south
    # basalt basement (dark accent) vs salmon brick above
    s.box(CU-5.75,CU+5.75,V1-12.75,V1-0.15,0,2.2,mat='accent')
    s.walls(CU-5.6,CU+5.6,V1-12.6,V1-0.3,2.2,10.6)
    s.roof_hip(CU-5.6,CU+5.6,V1-12.6,V1-0.3,10.6,13.2,inset=4.2,over=0.45)
    # south front: portico, balcony, sign band, stairs
    # pedimented two-column portico: balcony rail between columns, gable pediment above
    PORCH(CU-2.6,CU+2.6,V1-14.6,V1-12.6,2.2,7.5,'S',ncol=2)
    s.box(CU-2.9,CU+2.9,V1-14.85,V1-12.5,6.45,6.68,mat='trim')
    s.rail(((CU-2.45,V1-14.35),(CU+2.45,V1-14.35)),6.68,7.45,n=14)
    s.roof_gable(CU-2.9,CU+2.9,V1-14.85,V1-12.5,7.5,8.95,axis='v',over=0.18,gable='trim')
    W((CU-5.6,V1-12.6),(CU+5.6,V1-12.6),[0.5],1.8,2.2,5.2,'door')
    W((CU-5.6,V1-12.6),(CU+5.6,V1-12.6),[0.5],1.4,6.9,9.6,'door')
    W((CU-5.6,V1-12.6),(CU+5.6,V1-12.6),[0.14,0.86],1.1,3.2,5.9)
    W((CU-5.6,V1-12.6),(CU+5.6,V1-12.6),[0.14,0.32,0.68,0.86],1.1,7.2,9.9)
    for t in (0.2,0.8): s.win(((CU-5.6,V1-12.78),(CU+5.6,V1-12.78)),t,0.9,0.7,1.9,'rect',mat='trim')
    s.steps(((CU-1.8,V1-14.7),(CU+1.8,V1-14.7)),0.5,w=3.4,top=2.2,n=6)
    # side/rear regular sash, basement windows
    for vv in (V1-12.6,V1-0.3):
        pass
    W((CU-5.6,V1-12.0),(CU-5.6,V1-0.9),[0.2,0.5,0.8],1.1,3.2,5.9)
    W((CU-5.6,V1-12.0),(CU-5.6,V1-0.9),[0.2,0.5,0.8],1.1,7.2,9.9)
    W((CU+5.6,V1-12.0),(CU+5.6,V1-0.9),[0.2,0.5,0.8],1.1,3.2,5.9)
    W((CU+5.6,V1-12.0),(CU+5.6,V1-0.9),[0.2,0.5,0.8],1.1,7.2,9.9)
    W((CU-5.6,V1-0.3),(CU+5.6,V1-0.3),[0.18,0.5,0.82],1.1,3.2,5.9)
    W((CU-5.6,V1-0.3),(CU+5.6,V1-0.3),[0.18,0.5,0.82],1.1,7.2,9.9)
    W((CU-5.6,V1-0.3),(CU+5.6,V1-0.3),[0.5],1.4,2.2,5.0,'door')
    # white colonnaded cupola with railing, dome and vane (trim = white)
    s.box(CU-2.3,CU+2.3,V1-8.8,V1-4.2,12.4,13.0,mat='trim')
    for a,b in [((CU-2.2,V1-8.7),(CU+2.2,V1-8.7)),((CU-2.2,V1-4.3),(CU+2.2,V1-4.3)),
                ((CU-2.2,V1-8.7),(CU-2.2,V1-4.3)),((CU+2.2,V1-8.7),(CU+2.2,V1-4.3))]:
        s.rail((a,b),13.0,13.75,n=12)
    s.walls(CU-1.7,CU+1.7,V1-8.2,V1-4.8,13.0,15.0,mat='trim')
    for i in range(8):
        ang=i*3.14159/4; s.column(CU+1.95*math.cos(ang),V1-6.5+1.95*math.sin(ang),13.0,15.0,r=0.13,mat='trim')
    W((CU-1.7,V1-8.2),(CU+1.7,V1-8.2),[0.5],1.1,13.4,14.8,'arch')
    W((CU-1.7,V1-4.8),(CU+1.7,V1-4.8),[0.5],1.1,13.4,14.8,'arch')
    W((CU-1.7,V1-8.2),(CU-1.7,V1-4.8),[0.5],1.1,13.4,14.8,'arch')
    W((CU+1.7,V1-8.2),(CU+1.7,V1-4.8),[0.5],1.1,13.4,14.8,'arch')
    s.cyl(CU,V1-6.5,1.95,15.0,15.45,mat='trim',seg=14)
    s.cone(CU,V1-6.5,1.80,15.45,16.8,mat='trim',seg=14)
    s.cyl(CU,V1-6.5,0.07,16.7,17.6,mat='trim',seg=6)
    s.chimney(CU-4.4,V1-2.2,10.4,13.3,w=0.65,mat='wall')
    s.band(CU-5.6,CU+5.6,V1-12.6,V1-0.3,10.25,10.6,mat='trim',off=0.09)
    s.band(CU-5.6,CU+5.6,V1-12.6,V1-0.3,6.35,6.6,mat='trim',off=0.06)
    s.box(CU-1.9,CU+1.9,V1-12.78,V1-12.55,5.55,6.15,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement+2 stories eave 10.6, hip ridge 13.2, cupola dome top 16.8 m from photo vs 11.1 m width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
