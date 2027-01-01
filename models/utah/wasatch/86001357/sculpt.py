#!/usr/bin/env python3
"""Bonner, George, Jr., House (90 E. Main, Midway).
Evidence: 1877 George Bonner Jr. House, John Watkins: 1.5-story brick cross-wing L-plan, forward projecting gable intersected by side wing, central hall, rear kitchen ell, scroll-cut bargeboards on gables and small dormer on north front of side wing, decorative bracketed bay windows on north and east gables, pedimented wooden heads, classical front porch (early 20th c. replacement), brick painted red, white cut-sandstone quoins. Photos p.1 viewed (northeast corner, bay window). Section 7 read. Front modelled south to Main St; facade orientation inference labelled.
MATCH: Top candidate score 37.1, margin 10.3, 118 m2, 2.9 m. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86001357"; NAME='Bonner, George, Jr., House'; GERS="711bf84f-90ac-4877-9355-f86493a673dd"
ANG=0; EAVE=4.6; TOTAL=8.2
WALL=[0.6, 0.26, 0.2, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-111.47042311999999, 40.51188877)
FOOTPRINTS=[
 {'gersId': '711bf84f-90ac-4877-9355-f86493a673dd', 'version': 3, 'outline': [[-111.4704366, 40.5119493], [-111.4704927, 40.5119491], [-111.470492, 40.5118264], [-111.4704348, 40.5118266], [-111.4704349, 40.5118431], [-111.4703905, 40.5118432], [-111.4703908, 40.5118879], [-111.470361, 40.511888], [-111.4703613, 40.5119372], [-111.4704366, 40.5119369], [-111.4704366, 40.5119493]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000daf51ca21bde5bc0e45afe8d874144406ee0698d1cde5bc0bbdb508c87414440e5417a8a1cde5bc05d9d0887834144409f39909a1bde5bc0871cb688834144406999fb9a1bde5bc075971f13844144405776c1e01ade5bc00a57f61384414440b79503e21ade5bc0ebdbee8a85414440161406651ade5bc0809bc58b85414440753348661ade5bc08bcd7d2887414440daf51ca21bde5bc0cd8ef92587414440daf51ca21bde5bc0e45afe8d87414440",-111.47042311999999,40.51188877)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(CU-2.6,CU+2.6,V0,CV+1.5,0.55,4.6)
    s.walls(U0,U1,CV+1.5,V1,0.55,4.6)
    s.roof_gable(CU-2.6,CU+2.6,V0,CV+2.5,4.6,8.2,axis='v',over=0.5)
    s.roof_gable(U0,U1,CV+1.5,V1,4.6,7.8,axis='u',over=0.5)
    W((CU-2.6,V0),(CU+2.6,V0),[0.5],1.1,0.55,2.9,'door')
    W((CU-2.6,V0),(CU+2.6,V0),[0.18,0.82],0.95,1.05,2.95,'arch'); W((CU-2.6,V0),(CU+2.6,V0),[0.5],0.9,3.8,5.6,'arch')
    W((U0,CV+1.5),(U1,CV+1.5),[0.14,0.86],1.0,1.05,2.95,'arch'); W((U0,CV+1.5),(U1,CV+1.5),[0.14,0.86],0.9,3.6,4.9)
    W((U0,CV+1.5),(U0,V1),[0.5],0.95,1.05,2.95); W((U1,CV+1.5),(U1,V1),[0.5],0.95,1.05,2.95)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.05,2.95)
    s.dormer(CU-4.2,CV+3.2,'S',4.3,w=1.4,h=1.7,depth=1.5)
    for u,v in [(CU-2.35,V0+0.3),(CU+2.35,V0+0.3),(U0+0.3,V1-0.3),(U1-0.3,V1-0.3)]:
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.55,4.6,mat='trim')
    s.roof_shed_v(CU-2.9,CU+2.9,V0-1.9,V0,2.95,3.45,over=0.2)
    for t in (0.08,0.5,0.92): s.column(CU-2.9+5.8*t,V0-1.65,0.55,3.0,0.1)
    s.chimney(CU+3.4,CV+3,6.4,8.6,0.72,mat='wall'); s.chimney(CU-3.4,CV+3,6.4,8.6,0.72,mat='wall')
    s.brackets(((CU-2.6,V0-0.25),(CU+2.6,V0-0.25)),4.45,n=7)
    # stage-5: bay in east gable face, clear of porch
    s.box(U1,U1+1.15,CV+2.3,V1-0.8,0.9,3.45,mat='wall')
    W((U1+1.15,CV+2.3),(U1+1.15,V1-0.8),[0.22,0.5,0.78],0.8,1.15,3.05,'arch')
    s.roof_hip(U1-0.15,U1+1.45,CV+2.05,V1-0.55,3.45,4.25,0.75,over=0.2)
    s.brackets(((U1+1.0,CV+2.3),(U1+1.0,V1-0.8)),0.95,n=5)

    for i in range(9):
        t=i/8
        s.box(CU-2.85+2.85*t-0.11,CU-2.85+2.85*t+0.11,V0-0.62,V0-0.42,4.55+3.65*t,4.8+3.65*t,mat='trim')
        s.box(CU+2.85-2.85*t-0.11,CU+2.85-2.85*t+0.11,V0-0.62,V0-0.42,4.55+3.65*t,4.8+3.65*t,mat='trim')
    s.cone(CU,V0-0.52,0.16,8.15,8.85,mat='trim',seg=8)
    s.box(CU-0.07,CU+0.07,V0-0.59,V0-0.45,7.55,8.2,mat='trim')

    for t in (0.18,0.82):
        u=CU-2.6+5.2*t; s.box(u-0.66,u+0.66,V0-0.16,V0+0.02,2.97,3.24,mat='trim')
        s.pyramid(u,V0-0.07,0.66,0.12,3.24,3.48)
    s.rail(((CU-2.7,V0-1.65),(CU+2.7,V0-1.65)),0.55,1.42,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 8.2 m 1.5-story cross-wing Gothic Revival photo proportion.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
