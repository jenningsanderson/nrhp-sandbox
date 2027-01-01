#!/usr/bin/env python3
"""Covington, Robert D., House (200 N. 200 East, Washington).
Evidence: 1859 two-story + basement red sandstone central-hall I-house 21x39 ft facing south, two end chimneys, west side stuccoed after fire; one-story stuccoed north addition 12.5x39 ft flat roof; matching front/back second-level porches with railings, rebuilt front porch wrapping west/east; photo p.1 viewed west side from southwest: double porch, balcony, stone foundation.
MATCH: Candidate 11d4022f nearest 20.6 m, score 19.4, 166 m2 long trace at 200 N 200 East; documented 11.9 m house + north addition modelled within trace, identity_held.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="78002711"; NAME='Covington, Robert D., House'; GERS="11d4022f-a858-46bb-9093-cfd97d4e1d81"
ANG=0; EAVE=6.4; TOTAL=8.8
WALL=[0.72, 0.46, 0.36, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.50614197499999, 37.1347103)
FOOTPRINTS=[
 {'gersId': '11d4022f-a858-46bb-9093-cfd97d4e1d81', 'version': 2, 'outline': [[-113.506261, 37.1347475], [-113.5062629, 37.134677], [-113.5060229, 37.1346731], [-113.5060211, 37.1347436], [-113.506261, 37.1347475]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000608f899466605cc0e0dbf4673f91424066ab819c66605cc0ff428f183d914240bca1dfad62605cc05213d8f73c91424080e552a662605cc033ac3d473f914240608f899466605cc0e0dbf4673f914240",-113.50614197499999,37.1347103)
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
        # flat roof kept flat: thin panelized slab + parapet + trim coping
        n=max(1,int((u1-u0)/2.2))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.box(a-0.02,b+0.02,v0-0.12,v1+0.12,h,h+0.18,mat='roof')
        s.band(u0,u1,v0,v1,h+0.18,h+0.18+par,mat='wall',off=0.02)
        s.band(u0,u1,v0,v1,h+0.06+par,h+0.18+par,mat='trim',off=0.09)
    # main I-house shifted north so double porch sits inside the trace
    s.box(CU-6.1,CU+6.1,V0+1.7,V1-0.2,0,0.9,mat='accent')
    s.walls(CU-6.0,CU+6.0,V0+1.8,CV+2.2,0.9,6.4)
    s.roof_gable(CU-6.0,CU+6.0,V0+1.8,CV+2.2,6.4,8.8,axis='u',over=0.4)
    # west elevation stuccoed after fire (cream trim skin) vs red sandstone elsewhere
    s.box(CU-6.14,CU-5.98,V0+1.8,CV+2.2,0.9,6.4,mat='trim')
    # one-story stuccoed flat-roof north addition, distinct material + parapet
    s.walls(CU-6.0,CU+6.0,CV+2.2,V1-0.3,0.9,4.1,mat='trim')
    FLAT(CU-6.0,CU+6.0,CV+2.2,V1-0.3,4.1,par=0.38)
    # double front porch south, wrapping west end, open on columns both levels
    PORCH(CU-6.0,CU+6.0,V0+0.1,V0+1.8,0.9,3.9,'S',ncol=7)
    s.box(CU-6.15,CU+6.15,V0-0.02,V0+1.95,4.08,4.26,mat='trim')
    for i in range(7):
        u=CU-5.5+11.0*i/6; s.column(u,V0+0.35,4.26,6.15,r=0.12)
    s.rail(((CU-5.8,V0+0.35),(CU+5.8,V0+0.35)),4.32,5.2,n=30)
    s.box(CU-6.15,CU+6.15,V0-0.02,V0+1.95,6.15,6.34,mat='roof')
    PORCH(CU-7.5,CU-6.0,V0+1.8,CV+2.2,0.9,3.9,'W',ncol=4)
    s.box(CU-7.6,CU-5.95,V0+1.7,CV+2.3,4.08,4.26,mat='trim')
    s.rail(((CU-7.25,V0+2.0),(CU-7.25,CV+2.0)),4.32,5.2,n=10)
    # south facade: central door, three windows up / windows down
    W((CU-5.7,V0+1.8),(CU+5.7,V0+1.8),[0.5],1.2,0.9,3.5,'door')
    W((CU-5.7,V0+1.8),(CU+5.7,V0+1.8),[0.12,0.30,0.70,0.88],1.05,1.7,3.7)
    W((CU-5.7,V0+1.8),(CU+5.7,V0+1.8),[0.12,0.30,0.5,0.70,0.88],1.05,4.7,6.1)
    W((CU-6.14,V0+2.2),(CU-6.14,CV+1.8),[0.5],1.0,1.7,3.7)
    W((CU-6.14,V0+2.2),(CU-6.14,CV+1.8),[0.5],1.0,4.7,6.1)
    W((CU+6.0,V0+2.2),(CU+6.0,CV+1.8),[0.35,0.75],1.0,1.7,3.7)
    W((CU+6.0,V0+2.2),(CU+6.0,CV+1.8),[0.35,0.75],1.0,4.7,6.1)
    W((CU-5.7,V1-0.3),(CU+5.7,V1-0.3),[0.14,0.32,0.5,0.68,0.86],1.0,1.6,3.6)
    s.chimney(CU-5.5,CV+0.2,6.2,9.2,w=0.68,mat='wall')
    s.chimney(CU+5.5,CV+0.2,6.2,9.2,w=0.68,mat='wall')
    s.steps(((CU-1.2,V0+0.05),(CU+1.2,V0+0.05)),0.5,w=2.2,top=0.9,n=4)
    s.band(CU-6.0,CU+6.0,V0+1.8,CV+2.2,6.05,6.4,mat='trim',off=0.09)
    s.band(CU-6.0,CU+6.0,V0+1.8,CV+2.2,4.15,4.4,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 8.8 m two stories from photo vs 11.9 m documented width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
