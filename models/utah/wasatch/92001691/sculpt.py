#!/usr/bin/env python3
"""Schneitter Hotel (700 N. Homestead Dr., Midway).
Evidence: c.1886 Schneitter Hotel: two-story central-passage Federal style, brick walls, stone foundation, low-pitched truncated hip roof capped with wooden widows walk, virtually square plan symmetrical on all elevations, north facade five bays with central doors both stories, classically inspired two-story porch with tapered square columns, full-width open main-floor extensions, gabled roof over second story, rectangular balusters, pot-rock foundation with sandstone water table, replacement chimneys at corners/rear, 1/1 windows with flat moulded lintels, 1,152 sq ft per floor. Photos pp.1-2 viewed (north front and rear sunroom). Section 7 read.
MATCH: Point-in-footprint top candidate score 90.0, 85 m2 vs 1,152 sq ft/floor = 107 m2 (porch/sunroom excluded from trace), square-plan convergence; identity held (area shortfall).
Frame u at 26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="92001691"; NAME='Schneitter Hotel'; GERS="cc22e66d-f40f-4bd5-9bfd-587c6f7d219c"
ANG=26; EAVE=6.6; TOTAL=9.0
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.484880625, 40.52261275)
FOOTPRINTS=[
 {'gersId': 'cc22e66d-f40f-4bd5-9bfd-587c6f7d219c', 'version': 1, 'outline': [[-111.4848076, 40.522594], [-111.4848547, 40.522668], [-111.4849536, 40.522632], [-111.4849066, 40.522557], [-111.4848076, 40.522594]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008bb6741607df5bc0fc8a355ce4424440f6f301dc07df5bc03755f7c8e6424440f504d37a09df5bc0eaebf99ae54244405527b1b508df5bc0dfa5d425e34244408bb6741607df5bc0fc8a355ce4424440",-111.484880625,40.52261275)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.65,mat='trim')
    s.walls(U0,U1,V0,V1,0.65,6.6)
    s.roof_hip(U0,U1,V0,V1,6.6,8.4,2.8,over=0.45)
    W((U0,V1),(U1,V1),[0.5],1.2,0.65,3.15,'door'); W((U0,V1),(U1,V1),[0.5],1.1,3.9,6.2,'door')
    W((U0,V1),(U1,V1),[0.12,0.3,0.7,0.88],0.95,1.25,3.2); W((U0,V1),(U1,V1),[0.12,0.3,0.7,0.88],0.95,4.1,6.2)
    for seg in [((U0,V0),(U1,V0)),((U0,V0),(U0,V1)),((U1,V0),(U1,V1))]:
        W(seg[0],seg[1],[0.2,0.5,0.8],0.95,1.25,3.2); W(seg[0],seg[1],[0.2,0.5,0.8],0.95,4.1,6.2)
    s.box(CU-2.4,CU+2.4,CV-2.4,CV+2.4,8.15,8.45,mat='trim')
    s.rail(((CU-2.4,CV+2.4),(CU+2.4,CV+2.4)),8.45,9.25,n=10); s.rail(((CU-2.4,CV-2.4),(CU+2.4,CV-2.4)),8.45,9.25,n=10)
    s.rail(((CU-2.4,CV-2.4),(CU-2.4,CV+2.4)),8.45,9.25,n=10); s.rail(((CU+2.4,CV-2.4),(CU+2.4,CV+2.4)),8.45,9.25,n=10)
    # stage-5: open full-width two-storey porch
    s.box(U0,U1,V1,V1+2.1,0.32,0.67,mat='trim')
    s.box(U0,U1,V1,V1+2.1,3.42,3.66,mat='trim')
    s.roof_gable(U0,U1,V1,V1+2.1,6.15,7.3,axis='v',over=0.2)
    for t in (0.05,0.27,0.5,0.73,0.95):
        u=U0+Wd*t
        s.cyl(u,V1+1.85,0.2,0.67,1.35,mat='trim',seg=10)
        s.column(u,V1+1.85,1.35,3.45,0.13)
        s.cyl(u,V1+1.85,0.16,3.66,4.25,mat='trim',seg=10)
        s.column(u,V1+1.85,4.25,6.18,0.11)
        s.box(u-0.19,u+0.19,V1+1.66,V1+2.04,5.95,6.18,mat='trim')
    s.rail(((U0+0.3,V1+1.85),(U1-0.3,V1+1.85)),0.67,1.52,n=16)
    s.rail(((U0+0.3,V1+1.85),(U1-0.3,V1+1.85)),3.66,4.52,n=16)
    for u in (U0+0.25,U1-0.25):
        s.rail(((u,V1+0.25),(u,V1+1.85)),0.67,1.52,n=4)
        s.rail(((u,V1+0.25),(u,V1+1.85)),3.66,4.52,n=4)
    for u in (U0+0.8,U1-0.8):
        for v in (V0+0.8,V1-0.8): s.chimney(u,v,6.9,8.7,0.72,mat='wall')
    s.band(U0,U1,V0,V1,6.3,6.65,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m (9\'8" + 10\'3" ceilings), widows-walk total 9.0 m per Section 7 ceiling heights.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
