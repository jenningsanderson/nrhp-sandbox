#!/usr/bin/env python3
"""Redd, Lemuel H., Jr., House (UT 47, Bluff).
Evidence: Redd House (1900), Bluff: large two-story rusticated native sandstone, coursed ashlar, main rectangular hip-roofed block with small hipped front/south bays and gabled north bay, three tall stone chimneys with corbelled trim, long front dormer with truncated gable roof, second-floor windows touching wide wooden cornice, round-arched first-floor windows, enclosed porches added (Section 7; Photos pp.1-4 viewed).
MATCH: Top 3830f556 score 39.7, 0.3 m, 139 m2, margin 38.4. Anchor verified.
Frame u at -6 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="83003181"; NAME='Redd, Lemuel H., Jr., House'; GERS="3830f556-6185-4b21-b073-c9e943692713"
ANG=-6; EAVE=6.6; TOTAL=8.8
WALL=[0.66, 0.5, 0.38, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE="ashlar"
ANCHOR=(-109.55513984999999, 37.2850533)
FOOTPRINTS=[
 {'gersId': '3830f556-6185-4b21-b073-c9e943692713', 'version': 1, 'outline': [[-109.5550449, 37.2850158], [-109.5550449, 37.2850908], [-109.5552348, 37.2850908], [-109.5552348, 37.2850158], [-109.5550449, 37.2850158]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f1530bdb85635bc0f0ebd1657ba44240f1530bdb85635bc0fb31f7da7da4424078e68af788635bc0fb31f7da7da4424078e68af788635bc0f0ebd1657ba44240f1530bdb85635bc0f0ebd1657ba44240",-109.55513984999999,37.2850533)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_hip(a,b,c0,d0,EAVE,TOTAL,2.4,over=0.5)
    # hipped front/south bays projecting, round-arched first-floor windows
    for bu in (CU-Wd*0.27,CU+Wd*0.27):
        s.walls(bu-1.6,bu+1.6,c0-1.1,c0,0.4,3.6,sides='SEW')
        s.roof_hip(bu-1.6,bu+1.6,c0-1.1,c0+0.6,3.6,4.5,0.9,over=0.3)
        W(((bu-1.6,c0-1.1),(bu+1.6,c0-1.1)),[0.5],1.1,1.0,2.8,'arch')
    # gabled north bay
    s.walls(CU-1.8,CU+1.8,d0,d0+1.2,0.4,4.2,sides='NEW')
    s.roof_gable(CU-1.8,CU+1.8,d0-0.6,d0+1.2,4.2,5.6,axis='v',over=0.3)
    W(((CU-1.8,d0+1.2),(CU+1.8,d0+1.2)),[0.5],1.1,1.0,2.8,'arch')
    # round-arched 1st floor, 2nd floor touching cornice, regular bays
    W(((a,c0),(b,c0)),[0.07,0.5,0.93],0.95,1.0,2.8,'arch')
    W(((a,c0),(b,c0)),[0.14,0.32,0.5,0.68,0.86],0.95,4.5,6.45,'rect')
    W(((a,d0),(b,d0)),[0.14,0.86],0.95,1.0,2.8,'arch')
    W(((a,d0),(b,d0)),[0.14,0.32,0.68,0.86],0.95,4.5,6.45,'rect')
    for seg in (((b,c0),(b,d0)),((a,c0),(a,d0))):
        W(seg,[0.25,0.5,0.75],0.95,1.0,2.8,'arch')
        W(seg,[0.25,0.5,0.75],0.95,4.5,6.45,'rect')
    W(((a,c0),(b,c0)),[0.5],1.2,0.4,2.7,'door')
    s.steps(((a,c0),(b,c0)),0.5,w=2.0,top=0.4,n=3)
    # long front dormer, truncated gable (shed cap), three tall stone chimneys
    s.dormer(CU,c0+0.9,'S',EAVE-0.9,w=6.4,h=1.5,depth=1.6)
    for cu_ in (CU-Wd*0.36,CU+Wd*0.02,CU+Wd*0.38):
        s.chimney(cu_,CV,EAVE-0.5,TOTAL+0.9,0.85,mat='wall')
    s.band(a,b,c0,d0,EAVE-0.3,EAVE-0.02,mat='trim',off=0.09)  # wide cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m, total 8.8 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
