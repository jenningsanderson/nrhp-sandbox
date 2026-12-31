#!/usr/bin/env python3
"""Judd, Thomas, House (269 S. 200 East, St. George).
Evidence: 1875-76 1.5-story T-plan adobe house plastered/scored as stone, broadside facing street (west), symmetrical front with central door (transom/sidelights), Dixie dormers flush with cornice (three), full-width front porch with molded columns, dentiled entablature, fancy railings and upper balcony rail, three plastered chimneys with sandstone caps, 6/6 upper sash. Photo p.1 viewed front from northwest.
MATCH: Candidate b12e413c nearest 14.4 m, score 25.6, 266 m2 T-ish trace at 269 S 200 East; identity_held (below 34).
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="78002710"; NAME='Judd, Thomas, House'; GERS="b12e413c-c1ea-48c5-b90d-7c29a4f0700b"
ANG=0; EAVE=4.4; TOTAL=7.6
WALL=[0.88, 0.8, 0.68, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-113.57872486000001, 37.10215948)
FOOTPRINTS=[
 {'gersId': 'b12e413c-c1ea-48c5-b90d-7c29a4f0700b', 'version': 2, 'outline': [[-113.5786352, 37.1022136], [-113.5788607, 37.1022129], [-113.5788581, 37.1020924], [-113.5786351, 37.1020925], [-113.5786352, 37.102186], [-113.5786352, 37.1022136]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000001f14ef5b08655cc06c9ad255158d424024dcbf0d0c655cc05a5df34f158d42409521d8020c655cc0c7951f5d118d424055b4835b08655cc05c55f65d118d42401f14ef5b08655cc0f60d4c6e148d42401f14ef5b08655cc06c9ad255158d4240",-113.57872486000001,37.10215948)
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
    s.box(U0-0.1,U1-0.2,V0+0.3,V1-0.3,0,0.55,mat='trim')
    # top of T: broadside block at west, ridge N-S
    s.walls(U0+1.9,CU-1.0,V0+0.5,V1-0.5,0.55,4.4)
    s.roof_gable(U0+1.9,CU-1.0,V0+0.5,V1-0.5,4.4,7.6,axis='v',over=0.4)
    # trunk of T east (kitchen/family)
    s.walls(CU-1.0,U1-0.4,CV-3.4,CV+3.4,0.55,4.0)
    s.roof_gable(CU-1.0,U1-0.4,CV-3.4,CV+3.4,4.0,6.6,axis='u',over=0.35)
    # full-width west porch + balcony rail above
    PORCH(U0+0.1,U0+1.9,V0+0.5,V1-0.5,0.55,3.5,'W',ncol=7)
    s.box(U0-0.05,U0+2.05,V0+0.35,V1-0.35,3.68,3.86,mat='trim')
    s.brackets(((U0+0.2,V0+0.7),(U0+0.2,V1-0.7)),3.68,n=18)
    # prominent upper balcony rail + end rails
    s.rail(((U0+0.35,V0+0.7),(U0+0.35,V1-0.7)),3.9,4.85,n=30)
    s.rail(((U0+0.35,V0+0.7),(U0+1.85,V0+0.7)),3.9,4.85,n=6)
    s.rail(((U0+0.35,V1-0.7),(U0+1.85,V1-0.7)),3.9,4.85,n=6)
    # three ornate Dixie dormers flush with cornice: wide, tall, trim cheeks/pediment
    for vv in (CV-4.2,CV,CV+4.2):
        s.dormer(U0+2.15,vv,'W',4.0,w=1.65,h=2.25,depth=2.3)
        s.box(U0+1.95,U0+2.25,vv-0.95,vv+0.95,6.15,6.38,mat='trim')
        s.pyramid(U0+2.1,vv,0.22,1.02,6.38,7.05,mat='trim')
        for dv in (-0.88,0.88):
            s.column(U0+2.05,vv+dv,4.1,6.15,r=0.09,mat='trim')
    # symmetrical west facade
    W((U0+1.9,V0+0.8),(U0+1.9,V1-0.8),[0.5],1.35,0.55,3.2,'door')
    W((U0+1.9,V0+0.8),(U0+1.9,V1-0.8),[0.14,0.32,0.68,0.86],1.05,1.2,3.2)
    # side windows regular
    W((U0+2.4,V0+0.5),(CU-1.4,V0+0.5),[0.18,0.45,0.72,0.93],1.0,1.2,3.2)
    W((U0+2.4,V1-0.5),(CU-1.4,V1-0.5),[0.18,0.45,0.72,0.93],1.0,1.2,3.2)
    W((CU-0.6,CV-3.4),(U1-0.8,CV-3.4),[0.2,0.5,0.8],1.0,1.2,3.1)
    W((CU-0.6,CV+3.4),(U1-0.8,CV+3.4),[0.2,0.5,0.8],1.0,1.2,3.1)
    W((U1-0.4,CV-3.0),(U1-0.4,CV+3.0),[0.3,0.7],1.0,1.2,3.1)
    # plastered chimneys (trim) with caps, seated into ridges, to scale
    s.chimney(CU-3.6,CV,5.9,8.2,w=0.62,mat='trim')
    s.chimney(CU+2.6,CV,5.2,7.3,w=0.6,mat='trim')
    s.chimney(U1-2.2,CV,5.2,7.3,w=0.6,mat='trim')
    s.steps(((U0+0.1,CV-1.2),(U0+0.1,CV+1.2)),0.5,w=2.0,top=0.55,n=3)
    s.band(U0+1.9,CU-1.0,V0+0.5,V1-0.5,4.05,4.4,mat='trim',off=0.09)
    s.brackets(((U0+1.85,V0+0.8),(U0+1.85,V1-0.8)),4.05,n=16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.6 m 1.5 stories + dormers from photo vs ~13 m frontage.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
