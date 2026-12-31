#!/usr/bin/env python3
"""Wootton, Attewall, Jr., House (270 E. Main St., Midway).
Evidence: c.1888 Attewall Wootton Jr. House: 1.5-story T-shaped vernacular brick cottage, Eastlake wood trim, porch across full width of front facade matched by side porch, dentilled cornice with partial return on gable facades, segmental-arched openings with 6/6 sash. Photos p.1 viewed (looking northwest, house faced south on north side of Main). Section 7 read.
MATCH: Point-in-footprint top candidate score 90.0, 105 m2, margin 81.8. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003987"; NAME='Wootton, Attewall, Jr., House'; GERS="2223045e-5416-443e-bc41-237d021d8d10"
ANG=0; EAVE=4.4; TOTAL=7.4
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.46614844999999, 40.512363)
FOOTPRINTS=[
 {'gersId': '2223045e-5416-443e-bc41-237d021d8d10', 'version': 2, 'outline': [[-111.4661748, 40.512312], [-111.4660782, 40.5123106], [-111.4660754, 40.5124146], [-111.4661937, 40.5124164], [-111.4661951, 40.5123624], [-111.4661735, 40.512362], [-111.4661748, 40.512312]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000a0ed4ced5dd5bc097ac8a70934144403a98a839d4dd5bc07332cc6493414440161eea2dd4dd5bc0187f36cd964144407bc6191ed6dd5bc08ff74fdc964144408c03f923d6dd5bc09cd9531795414440c23060c9d5dd5bc049dbf813954144400a0ed4ced5dd5bc097ac8a7093414440",-111.46614844999999,40.512363)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0,U1,V0,V1,0.5,4.4)
    s.roof_gable(U0,U1,V0,V1,4.4,7.4,axis='v',over=0.5)
    s.roof_gable(U0,U1,V0,CV+1,4.4,6.9,axis='u',over=0.45)
    W((U0,V0),(U1,V0),[0.5],1.1,0.5,2.85,'door')
    W((U0,V0),(U1,V0),[0.18,0.82],0.95,1.05,2.95,'arch'); W((U0,V0),(U1,V0),[0.5],0.85,3.7,5.1,'arch')
    W((U0,V0),(U0,V1),[0.3,0.7],0.95,1.05,2.95,'arch'); W((U1,V0),(U1,V1),[0.3,0.7],0.95,1.05,2.95,'arch')
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.95)
    s.roof_shed_v(U0+0.3,U1-0.3,V0-2.0,V0,2.85,3.35,over=0.2)
    for t in (0.08,0.3,0.5,0.7,0.92): s.column(U0+0.5+(Wd-1.0)*t,V0-1.75,0.5,2.9,0.1)
    s.box(U0,U1,V0-2.0,V0,0.22,0.52,mat='trim')
    s.rail(((U0+0.4,V0-1.75),(U1-0.4,V0-1.75)),0.52,1.4,n=10)
    s.band(U0,U1,V0,V1,4.15,4.45,mat='trim',off=0.09)
    s.brackets(((U0,V0-0.25),(U1,V0-0.25)),4.15,n=8)
    s.chimney(CU,CV+1.5,6.0,8.0,0.7,mat='wall')

    # stage-5: side porch, dentilled returns, Eastlake trim
    s.roof_shed_u(U1,U1+2.0,V0,CV+1.2,3.35,2.85,over=0.2)
    for t in (0.08,0.35,0.62,0.92):
        v=V0+(CV+1.2-V0)*t; s.column(U1+1.75,v,0.5,2.9,0.11)
        s.box(U1+1.57,U1+1.93,v-0.18,v+0.18,2.68,2.92,mat='trim')
    s.box(U1,U1+2.0,V0,CV+1.2,0.22,0.52,mat='trim')
    s.rail(((U1+1.75,V0+0.3),(U1+1.75,CV+0.9)),0.52,1.4,n=10)
    s.rail(((U1+1.75,V0+0.3),(U1+1.75,CV+0.9)),2.42,2.84,n=10)
    s.brackets(((U0-0.25,V0),(U0-0.25,V1)),4.15,n=8)
    s.brackets(((U1+0.25,V0),(U1+0.25,V1)),4.15,n=8)
    s.brackets(((U0,V1+0.25),(U1,V1+0.25)),4.15,n=8)
    for t in (0.3,0.7):
        v=V0+Dp*t
        s.box(U0-0.18,U0+0.02,v-0.65,v+0.65,2.97,3.22,mat='trim')
        s.box(U1-0.02,U1+0.18,v-0.65,v+0.65,2.97,3.22,mat='trim')
    s.rail(((U0+0.4,V0-1.75),(U1-0.4,V0-1.75)),2.42,2.84,n=12)
    for t in (0.08,0.3,0.5,0.7,0.92):
        u=U0+0.5+(Wd-1.0)*t; s.box(u-0.18,u+0.18,V0-1.93,V0-1.57,2.66,2.9,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.4 m 1.5-story cottage; Overture height 4.73 m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
