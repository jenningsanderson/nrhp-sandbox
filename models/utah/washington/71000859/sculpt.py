#!/usr/bin/env python3
"""Pine Valley Chapel and Tithing Office (Main and Grass Valley Sts., Pine Valley).
Evidence: 1868 ship-built wood-frame chapel 32'3 x 52'4 ft excl. steps, two stories + gabled attic prayer room + basement, New England form; photo p.1 viewed looking northeast: white clapboard, steep gable, small belfry/cupola at front gable, exterior double stair with landings to upper front door, two levels of tall side windows. Small 16x27 ft red-brick tithing office east of chapel is a separate building not in this footprint; flagged, chapel modelled.
MATCH: NRHP point ~290 m NW of chapel; candidates there rejected. Reassigned to named 'Pine Valley Chapel' footprint 64fea7bc (179 m2 trace incl. steps) from same Overture release; documented 9.8x16.0 m chapel modelled within trace.
Frame: u at 43 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="71000859"; NAME='Pine Valley Chapel and Tithing Office'; GERS="64fea7bc-23e9-4b32-86a6-93e69ba2665c"
ANG=43; EAVE=7.6; TOTAL=13.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-113.51461483333333, 37.39187915)
FOOTPRINTS=[
 {'gersId': '64fea7bc-23e9-4b32-86a6-93e69ba2665c', 'version': 2, 'outline': [[-113.5145603, 37.3919424], [-113.5146392, 37.3919686], [-113.5147121, 37.3918301], [-113.5146512, 37.3918099], [-113.5145996, 37.3917927], [-113.5145266, 37.3919312], [-113.5145603, 37.3919424]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007a14538eee605cc037f5262b2bb24240564f41d9ef605cc08a07ef062cb24240c016050bf1605cc0518b1c7d27b242403836960bf0605cc0e05fa9d326b2424038222933ef605cc0e1a7604326b2424003fbf900ee605cc01a2433cd2ab242407a14538eee605cc037f5262b2bb24240",-113.51461483333333,37.39187915)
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
    # u along 52-ft length, front gable at u- (southwest)
    s.box(CU-8.0,CU+8.0,CV-4.9,CV+4.9,0,1.1,mat='trim')
    s.walls(CU-8.0,CU+8.0,CV-4.9,CV+4.9,1.1,7.6)
    s.roof_gable(CU-8.0,CU+8.0,CV-4.9,CV+4.9,7.6,11.4,axis='u',over=0.4)
    # front: upper door reached by exterior double stair, lower door, windows
    W((CU-8.0,CV-4.9),(CU-8.0,CV+4.9),[0.5],1.5,4.4,7.1,'door')
    W((CU-8.0,CV-4.9),(CU-8.0,CV+4.9),[0.5],1.3,1.1,3.6,'door')
    W((CU-8.0,CV-4.9),(CU-8.0,CV+4.9),[0.16,0.84],1.0,1.8,4.2)
    W((CU-8.0,CV-4.9),(CU-8.0,CV+4.9),[0.16,0.84],1.0,4.9,7.2)
    W((CU-8.0,CV-4.9),(CU-8.0,CV+4.9),[0.5],0.8,8.4,9.9)
    for sgn in (-1,1):
        s.box(CU-10.6,CU-8.0,CV+sgn*2.6-0.65,CV+sgn*2.6+0.65,2.0,2.25,mat='trim')
        s.steps(((CU-10.6,CV+sgn*3.3),(CU-10.6,CV+sgn*1.9)),0.5,w=1.3,top=2.0,n=5)
        s.rail(((CU-10.5,CV+sgn*3.2),(CU-8.1,CV+sgn*1.2)),2.3,4.3,n=7)
    s.box(CU-8.7,CU-7.9,CV-1.5,CV+1.5,4.15,4.4,mat='trim')
    # belfry at front ridge
    s.box(CU-7.6,CU-6.2,CV-0.7,CV+0.7,10.9,12.2,mat='wall')
    W((CU-7.6,CV-0.7),(CU-7.6,CV+0.7),[0.5],0.75,11.2,12.05,'arch')
    W((CU-7.6,CV-0.7),(CU-6.2,CV-0.7),[0.5],0.75,11.2,12.05,'arch')
    W((CU-7.6,CV+0.7),(CU-6.2,CV+0.7),[0.5],0.75,11.2,12.05,'arch')
    s.pyramid(CU-6.9,CV,0.95,0.95,12.2,13.6)
    # two levels of tall side windows, regular bays
    W((CU-7.4,CV-4.9),(CU+7.4,CV-4.9),[0.10,0.27,0.44,0.61,0.78,0.93],1.05,1.8,4.3)
    W((CU-7.4,CV-4.9),(CU+7.4,CV-4.9),[0.10,0.27,0.44,0.61,0.78,0.93],1.05,4.9,7.2)
    W((CU-7.4,CV+4.9),(CU+7.4,CV+4.9),[0.10,0.27,0.44,0.61,0.78,0.93],1.05,1.8,4.3)
    W((CU-7.4,CV+4.9),(CU+7.4,CV+4.9),[0.10,0.27,0.44,0.61,0.78,0.93],1.05,4.9,7.2)
    W((CU+8.0,CV-4.9),(CU+8.0,CV+4.9),[0.25,0.75],1.0,1.8,4.3)
    W((CU+8.0,CV-4.9),(CU+8.0,CV+4.9),[0.25,0.75],1.0,4.9,7.2)
    s.chimney(CU+5.5,CV+2.0,9.6,12.0,w=0.75)
    s.band(CU-8.0,CU+8.0,CV-4.9,CV+4.9,7.25,7.6,mat='trim',off=0.09)
    s.band(CU-8.0,CU+8.0,CV-4.9,CV+4.9,4.45,4.7,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/ridge 11.4, belfry top 13.6 m from photo vs 16.0 m length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
