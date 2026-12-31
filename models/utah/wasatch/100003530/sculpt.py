#!/usr/bin/env python3
"""Hancock, Levi and Ellen O'Neil, House (304 East 100 North, Midway).
Evidence: 1882 two-story Late Victorian Italianate cross-wing, regularly coursed pot-rock walls, hipped cross-wing roof, three bays, two-story bay window on west side, T-plan original house (top of T north) plus incorporated root cellar and modern connector; modern garage/studio and shed south NOT modelled. Photos PDF not digitized; Section 7, sketch plans and ca.1890 photo in Text PDF viewed.
MATCH: REASSIGNED: top 428557f1 (108.6 m2 plain 13x8 m rectangle, score 39.5) rejected as modern garage/studio south of house (Section 7/aerial); chosen 5b1d5145 (154.3 m2 T/L outline, 14.2 m, score 25.8) shape-convergent with T-plan + root cellar/connector, <=25 m rule. Identity held (reassignment).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="100003530"; NAME="Hancock, Levi and Ellen O'Neil, House"; GERS="5b1d5145-e228-4746-9291-63f3e457d9ff"
ANG=0; EAVE=6.4; TOTAL=9.2
WALL=[0.66, 0.56, 0.44, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-111.465659075, 40.5134465625)
FOOTPRINTS=[
 {'gersId': '5b1d5145-e228-4746-9291-63f3e457d9ff', 'version': 1, 'outline': [[-111.4655732, 40.5135086], [-111.4657375, 40.5135076], [-111.4657369, 40.5134535], [-111.465709, 40.5134537], [-111.465708, 40.5133699], [-111.4656172, 40.5133705], [-111.4656182, 40.5134542], [-111.4655726, 40.5134545], [-111.4655732, 40.5135086]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000038f988f3cbdd5bc07d9b59a6ba41444055c1a8a4cedd5bc0ac1ff69dba414440968224a2cedd5bc0244223d8b8414440fc1c1f2dcedd5bc04ec1d0d9b8414440145fed28cedd5bc01aa0d91ab6414440209d15acccdd5bc0971de21fb6414440085b47b0ccdd5bc0367f02deb84144407aba04f1cbdd5bc0f5bd86e0b841444038f988f3cbdd5bc07d9b59a6ba414440",-111.465659075,40.5134465625)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V1-6.2,V1,0,0.6,mat='trim')
    s.walls(U0,U1,V1-6.2,V1,0.6,6.4)
    s.walls(U0+2.4,U0+7.6,V0,V1-6.2,0.6,5.2)
    s.roof_hip(U0,U1,V1-6.2,V1,6.4,9.2,2.6,over=0.5)
    s.roof_hip(U0+2.4,U0+7.6,V0,V1-5.4,5.2,7.4,1.8,over=0.4)
    W((U0,V1-6.2),(U0,V1),[0.5],1.15,0.6,3.0,'door')
    W((U0,V1-6.2),(U0,V1),[0.2,0.8],1.0,1.2,3.2); W((U0,V1-6.2),(U0,V1),[0.2,0.5,0.8],1.0,3.9,5.9)
    W((U0,V1),(U1,V1),[0.2,0.5,0.8],1.0,1.2,3.2); W((U0,V1),(U1,V1),[0.2,0.5,0.8],1.0,3.9,5.9)
    W((U1,V1-6.2),(U1,V1),[0.35,0.7],1.0,1.2,3.2); W((U1,V1-6.2),(U1,V1),[0.35,0.7],1.0,3.9,5.9)
    W((U0+2.4,V0),(U0+7.6,V0),[0.5],1.0,1.1,2.8)
    s.cyl(U0-0.2,CV+3.5,1.7,0.6,6.4,seg=8)
    s.cone(U0-0.2,CV+3.5,2.0,6.4,7.6,seg=8)
    s.band(U0,U1,V1-6.2,V1,6.05,6.45,mat='trim',off=0.12)
    s.band(U0,U1,V1-6.2,V1,3.45,3.7,mat='trim',off=0.08)
    s.chimney(CU+2,V1-3,7.6,9.6,0.75,mat='wall')
    s.steps(((U0,V1-6.2),(U0,V1)),0.5,w=2.0,top=0.6,n=3)

    # stage-5: bay glazing, two tiers, three faces of the half-octagon
    for h0,h1 in ((1.15,3.15),(3.95,5.95)):
        W((U0-1.92,CV+2.55),(U0-1.92,CV+4.45),[0.5],1.15,h0,h1,'arch')
        W((U0-1.55,CV+1.95),(U0-0.55,CV+2.75),[0.5],0.8,h0,h1)
        W((U0-0.55,CV+4.25),(U0-1.55,CV+5.05),[0.5],0.8,h0,h1)
    s.band(U0,U1,V1-6.2,V1,6.18,6.48,mat='trim',off=0.2)
    s.brackets(((U0-0.3,V1-6.2),(U0-0.3,V1)),6.05,n=8)
    s.brackets(((U0,V1+0.3),(U1,V1+0.3)),6.05,n=10)
    # connector / root-cellar wing differentiated
    s.band(U0+2.4,U0+7.6,V0,V1-6.2,0.6,1.25,mat='trim',off=0.09)
    s.band(U0+2.4,U0+7.6,V0,V1-6.2,4.85,5.22,mat='trim',off=0.1)
    W((U0+2.4,V0),(U0+7.6,V0),[0.22],1.05,0.6,2.7,'door')
    W((U0+2.4,V0),(U0+2.4,V1-6.2),[0.3,0.65],0.9,1.2,2.9)
    W((U0+7.6,V0),(U0+7.6,V1-6.2),[0.3,0.65],0.9,1.2,2.9)
    W((U0+2.4,V0),(U0+7.6,V0),[0.78],0.9,1.2,2.9)
    s.steps(((U0+2.4,V0),(U0+7.6,V0)),0.22,w=1.8,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.2 m two-story Italianate proportion from ca.1890 photo; no Overture height on chosen trace.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
