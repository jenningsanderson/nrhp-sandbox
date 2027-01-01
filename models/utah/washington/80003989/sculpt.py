#!/usr/bin/env python3
"""Woodward School (100 West and Tabernacle Sts., St. George).
Evidence: 1897-1900 two-story rough-faced red sandstone school, truncated hipped central mass, gabled bays each elevation with patterned-shingle pent ends, wide eaves and brackets, hipped bell tower atop main entrance pavilion, round-arched east/west entrances, windows in groups of 3-4, WOODWARD sign; photo p.1 viewed west elevation: central tower with open belfry and tall spire.
MATCH: Candidate 983ae64e nearest 18.1 m, score 21.9, 706 m2 at 100 West/Tabernacle; size/form convergence, identity_held.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="80003989"; NAME='Woodward School'; GERS="983ae64e-04b2-4ff5-9a85-b6b80f9f13a8"
ANG=0; EAVE=10.8; TOTAL=22.5
WALL=[0.68, 0.42, 0.32, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.58491488, 37.10785982)
FOOTPRINTS=[
 {'gersId': '983ae64e-04b2-4ff5-9a85-b6b80f9f13a8', 'version': 2, 'outline': [[-113.5847777, 37.1079657], [-113.585128, 37.1079597], [-113.5851226, 37.1077547], [-113.5847716, 37.1077607], [-113.5847745, 37.1078583], [-113.5847777, 37.1079657]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000873b72ff6c655cc07d4befd1d18d424054feb5bc72655cc09b649a9fd18d4240a2c90fa672655cc0c23ef0e7ca8d42404b68dce56c655cc0a425451acb8d4240394206f26c655cc0138dff4cce8d4240873b72ff6c655cc07d4befd1d18d4240",-113.58491488,37.10785982)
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
    s.box(U0+1.6,U1-1.6,V0+1.6,V1-1.6,0,1.4,mat='trim')
    s.walls(U0+3.6,U1-3.6,V0+3.2,V1-3.2,1.4,10.8)
    s.roof_hip(U0+3.6,U1-3.6,V0+3.2,V1-3.2,10.8,14.2,inset=6.4,over=0.55)
    # west entrance pavilion + east bay + side gabled bays
    s.walls(U0+1.6,U0+4.0,CV-4.0,CV+4.0,1.4,10.2)
    s.roof_gable(U0+1.6,U0+4.0,CV-4.0,CV+4.0,10.2,13.4,axis='u',over=0.45)
    s.walls(U1-4.0,U1-1.6,CV-4.0,CV+4.0,1.4,10.2)
    s.roof_gable(U1-4.0,U1-1.6,CV-4.0,CV+4.0,10.2,13.4,axis='u',over=0.45)
    s.walls(CU-4.0,CU+4.0,V0+1.6,V0+3.6,1.4,10.2)
    s.roof_gable(CU-4.0,CU+4.0,V0+1.6,V0+3.6,10.2,13.4,axis='v',over=0.45)
    s.walls(CU-4.0,CU+4.0,V1-3.6,V1-1.6,1.4,10.2)
    s.roof_gable(CU-4.0,CU+4.0,V1-3.6,V1-1.6,10.2,13.4,axis='v',over=0.45)
    # bell tower over west pavilion: shaft, open belfry stage, spire
    s.walls(U0+2.0,U0+4.6,CV-1.9,CV+1.9,11.8,14.6)
    s.box(U0+1.8,U0+4.8,CV-2.1,CV+2.1,14.6,14.95,mat='trim')
    # open white belfry: corner + mid columns, arched dark openings behind
    s.box(U0+2.35,U0+4.25,CV-1.55,CV+1.55,14.95,17.0,mat='accent')
    for uu,vv in ((U0+2.25,CV-1.65),(U0+2.25,CV+1.65),(U0+4.35,CV-1.65),(U0+4.35,CV+1.65),
                  (U0+3.3,CV-1.7),(U0+3.3,CV+1.7),(U0+2.2,CV),(U0+4.4,CV)):
        s.column(uu,vv,14.95,17.15,r=0.15,mat='trim')
    s.box(U0+1.75,U0+4.85,CV-2.15,CV+2.15,17.15,17.5,mat='trim')
    # tall slender spire (trim/white), full scale, not a short flat pyramid
    s.pyramid(U0+3.3,CV,1.45,1.75,17.5,22.5,mat='trim')
    s.cyl(U0+3.3,CV,0.09,22.35,23.2,mat='trim',seg=6)
    W((U0+2.0,CV-1.9),(U0+2.0,CV+1.9),[0.5],0.9,12.4,14.1,'arch')
    # round-arched west/east entrances, sign band
    W((U0+1.6,CV-4.0),(U0+1.6,CV+4.0),[0.5],2.3,1.4,5.8,'arch')
    W((U0+1.6,CV-4.0),(U0+1.6,CV+4.0),[0.24,0.76],1.15,6.8,9.8)
    s.box(U0+1.42,U0+1.62,CV-2.4,CV+2.4,9.9,10.45,mat='trim')
    W((U1-1.6,CV-4.0),(U1-1.6,CV+4.0),[0.5],2.3,1.4,5.8,'arch')
    W((U1-1.6,CV-4.0),(U1-1.6,CV+4.0),[0.24,0.76],1.15,6.8,9.8)
    s.steps(((U0+1.5,CV-1.9),(U0+1.5,CV+1.9)),0.5,w=3.2,top=1.4,n=5)
    # grouped windows two floors all elevations
    for vv in (V0+3.2,V1-3.2):
        W((U0+4.2,vv),(CU-4.6,vv),[0.2,0.5,0.8],1.25,3.0,6.0)
        W((U0+4.2,vv),(CU-4.6,vv),[0.2,0.5,0.8],1.25,6.8,9.8)
        W((CU+4.6,vv),(U1-4.2,vv),[0.2,0.5,0.8],1.25,3.0,6.0)
        W((CU+4.6,vv),(U1-4.2,vv),[0.2,0.5,0.8],1.25,6.8,9.8)
    for vv in (V0+1.6,V1-1.6):
        W((CU-3.6,vv),(CU+3.6,vv),[0.25,0.5,0.75],1.15,3.0,6.0)
        W((CU-3.6,vv),(CU+3.6,vv),[0.25,0.5,0.75],1.15,6.8,9.8)
    s.chimney(CU+8.5,V1-5.0,11.0,14.8,w=0.75,mat='wall')
    s.band(U0+3.6,U1-3.6,V0+3.2,V1-3.2,10.35,10.8,mat='trim',off=0.1)
    s.band(U0+3.6,U1-3.6,V0+3.2,V1-3.2,6.35,6.65,mat='trim',off=0.07)
    s.brackets(((U0+4.2,V0+3.1),(U1-4.2,V0+3.1)),10.35,n=20)
    s.brackets(((U0+4.2,V1-3.1),(U1-4.2,V1-3.1)),10.35,n=20)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8/hip 14.2, bell tower spire 22.5 m from photo vs ~29 m length.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
