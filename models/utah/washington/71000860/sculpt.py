#!/usr/bin/env python3
"""Hamblin, Jacob, House (US 91, Santa Clara).
Evidence: 1863 two-story red sandrock house built into hillside (second story entered at grade at rear), regular gabled roof with shed extension in rear, two porches running full length of house (upper porch floor sloped for fruit drying), main entrance south into hall, matched east/west rooms with fireplaces on outside walls. Photos PDF not digitized; Section 7 read, form from text.
MATCH: Nearer candidates 0864ace8/a1d1cb03 (270/243 m2, score 32/29.5) rejected as larger neighbouring buildings; reassigned to named 'Jacob Hamblin House' candidate e4fe1bcf, 132 m2, 74.8 m from offset NRHP point, size converges with two-story stone house.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="71000860"; NAME='Hamblin, Jacob, House'; GERS="e4fe1bcf-fa53-4b5a-b28b-d0cd2f5ec7b5"
ANG=0; EAVE=6.2; TOTAL=8.6
WALL=[0.66, 0.4, 0.3, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.66142435, 37.13373495)
FOOTPRINTS=[
 {'gersId': 'e4fe1bcf-fa53-4b5a-b28b-d0cd2f5ec7b5', 'version': 3, 'outline': [[-113.6613628, 37.1337899], [-113.661483, 37.1337919], [-113.6614859, 37.13368], [-113.6613657, 37.133678], [-113.6613628, 37.1337899]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a032a3c4536a5cc07e840607209142400af7cabc556a5cc01f7ccd1720914240f8d0f4c8556a5cc08c101e6d1c9142408e0ccdd0536a5cc0ec18575c1c914240a032a3c4536a5cc07e84060720914240",-113.66142435,37.13373495)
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
    s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,0,0.5,mat='trim')
    s.walls(U0+0.4,U1-0.4,V0+2.0,CV+2.6,0.5,6.2)
    s.roof_gable(U0+0.4,U1-0.4,V0+2.0,CV+2.6,6.2,8.6,axis='u',over=0.35)
    # rear shed extension (north, into hillside)
    s.walls(U0+0.6,U1-0.6,CV+2.6,V1-0.3,0.5,4.4)
    s.roof_shed_v(U0+0.6,U1-0.6,CV+2.6,V1-0.3,5.6,4.4,over=0.25)
    # two full-length south porches on columns
    PORCH(U0+0.4,U1-0.4,V0+0.2,V0+2.0,0.5,3.2,'S',ncol=6)
    s.box(U0+0.25,U1-0.25,V0+0.05,V0+2.1,3.38,3.52,mat='trim')
    for i in range(6):
        u=U0+0.8+(Wd-1.6)*i/5; s.column(u,V0+0.45,3.52,5.95,r=0.11)
    s.rail(((U0+0.6,V0+0.45),(U1-0.6,V0+0.45)),3.6,4.4,n=20)
    s.box(U0+0.25,U1-0.25,V0+0.05,V0+2.1,5.95,6.12,mat='roof')
    # south facade: central hall door, matched rooms either side, both levels
    W((U0+0.4,V0+2.0),(U1-0.4,V0+2.0),[0.5],1.2,0.5,2.9,'door')
    W((U0+0.4,V0+2.0),(U1-0.4,V0+2.0),[0.14,0.32,0.68,0.86],1.0,1.2,2.9)
    W((U0+0.4,V0+2.0),(U1-0.4,V0+2.0),[0.14,0.32,0.5,0.68,0.86],1.0,4.1,5.8)
    W((U0+0.4,V0+2.0),(U0+0.4,CV+2.6),[0.35,0.7],0.95,1.2,2.9)
    W((U0+0.4,V0+2.0),(U0+0.4,CV+2.6),[0.35,0.7],0.95,4.1,5.8)
    W((U1-0.4,V0+2.0),(U1-0.4,CV+2.6),[0.35,0.7],0.95,1.2,2.9)
    W((U1-0.4,V0+2.0),(U1-0.4,CV+2.6),[0.35,0.7],0.95,4.1,5.8)
    W((U0+0.6,V1-0.3),(U1-0.6,V1-0.3),[0.25,0.75],0.9,1.4,3.2)
    W((U0+0.6,V1-0.3),(U1-0.6,V1-0.3),[0.5],1.1,0.5,2.9,'door')
    s.chimney(U0+0.9,CV+0.3,6.2,9.1,w=0.85)
    s.chimney(U1-0.9,CV+0.3,6.2,9.1,w=0.85)
    s.steps(((CU-1.1,V0-0.1),(CU+1.1,V0-0.1)),0.5,w=2.0,top=0.5,n=3)
    s.band(U0+0.4,U1-0.4,V0+2.0,CV+2.6,5.9,6.2,mat='trim',off=0.08)
    s.band(U0+0.4,U1-0.4,V0+2.0,CV+2.6,0.5,0.85,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/ridge 8.6 m: two stories vs ~11 m width; Overture height 4.0 m ML below eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
