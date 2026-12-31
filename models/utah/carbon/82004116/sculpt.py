#!/usr/bin/env python3
"""Star Theatre (20 E. Main St., Price).
Evidence: Two-story flat-roof brick Star Theatre, Classical Revival north facade: 3 bays divided by 4 fluted Corinthian pilasters, 3 round-arch windows/bay on second story with concrete moldings, cast theatre masks in panels, elaborate entablature with modillions/dentils/egg-and-dart, parapet with blind balustrade, plum brick. Photos pp.1-4 viewed: marquee/sign tower later, arched facade detail. Lettering/marquee not modelled as historic fabric.
MATCH: Nearest candidate 96d13071 (849.9 m2, 9.9 m, score 30.1, 20.2x43 m theatre-depth block) chosen over merged a42d9fe2 (1905 m2 block outline, also Bryner candidate). Identity held: footprint may include adjacent commercial depth.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="82004116"; NAME='Star Theatre'; GERS="96d13071-9e85-4c8d-a5c1-5871ec4c4c75"
ANG=0; EAVE=9.0; TOTAL=9.6
WALL=[0.42, 0.26, 0.3, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.81012993333333, 39.599922316666664)
FOOTPRINTS=[
 {'gersId': '96d13071-9e85-4c8d-a5c1-5871ec4c4c75', 'version': 3, 'outline': [[-110.810016, 39.6000744], [-110.8102474, 39.6000728], [-110.8102464, 39.5999858], [-110.8102429, 39.5996855], [-110.8100114, 39.5996871], [-110.8100155, 39.6000283], [-110.810016, 39.6000744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000274f594dd7b35bc05a95e93ccfcc4340d12ae917dbb35bc00d9c7d2fcfcc4340e96cb713dbb35bc03e88ae55cccc43403d540905dbb35bc05531957ec2cc4340c7180e3ad7b35bc0a22a018cc2cc43403370404bd7b35bc0559632bacdcc4340274f594dd7b35bc05a95e93ccfcc4340",-110.81012993333333,39.599922316666664)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,9.0)
    s.box(U0,U1,V0,V1,9.0,9.25,mat='roof')
    for b in range(3):
     for i in range(3):
      t=(b+(i+0.5)/3)/3; W((U0,V1),(U1,V1),[t],1.15,5.0,7.6,'arch')
    W((U0,V1),(U1,V1),[0.5],3.2,0.2,3.8,'door')  # theatre entrance
    W((U0,V1),(U1,V1),[0.17,0.83],3.4,0.6,3.8)  # storefront/lobby glazing
    for t in (0.2,0.45,0.7,0.9):
     W((U0,V0),(U0,V1),[t],1.0,5.0,7.2); W((U1,V0),(U1,V1),[t],1.0,5.0,7.2)
    for t in (0.3,0.7): W((U0,V0),(U1,V0),[t],1.1,1.2,3.6,'door')
    s.band(U0,U1,V0,V1,8.1,9.0,mat='trim',off=0.18)  # entablature/parapet
    s.band(U0,U1,V0,V1,4.35,4.75,mat='trim',off=0.12)
    for t in (0.02,0.34,0.66,0.98):  # 4 Corinthian pilasters, north facade
     u=U0+Wd*t; s.box(u-0.45,u+0.45,V1-0.1,V1+0.28,0,8.1,mat='trim'); s.box(u-0.6,u+0.6,V1-0.1,V1+0.35,7.5,8.1,mat='trim')
    s.brackets(((U0,V1),(U1,V1)),8.1,n=16)  # modillions
    for b in range(3): s.box(U0+Wd*(b+0.5)/3-0.5,U0+Wd*(b+0.5)/3+0.5,V1-0.05,V1+0.12,4.8,5.0,mat='trim')  # mask panels
    # stage-5 fix: enlarged arches, pilasters, masks, entablature, balustrade
    for b in range(3):
     for i in range(3):
      t=(b+(i+0.5)/3)/3; W((U0,V1+0.06),(U1,V1+0.06),[t],1.45,4.85,7.85,'arch')
     u=U0+Wd*(b+0.5)/3
     s.box(u-0.75,u+0.75,V1-0.02,V1+0.22,4.15,4.8,mat='trim')
     W((u-0.5,V1+0.24),(u+0.5,V1+0.24),[0.5],0.85,4.25,4.7,'disc')
    for t in (0.02,0.34,0.66,0.98):
     u=U0+Wd*t
     s.box(u-0.5,u+0.5,V1-0.08,V1+0.38,0,8.15,mat='trim')
     s.box(u-0.68,u+0.68,V1-0.08,V1+0.46,7.45,8.15,mat='trim')
     s.box(u-0.68,u+0.68,V1-0.08,V1+0.46,0,0.7,mat='trim')
     for du in (-0.28,0,0.28): s.box(u+du-0.05,u+du+0.05,V1+0.38,V1+0.44,0.8,7.4,mat='roof')
    s.band(U0,U1,V0,V1,8.05,8.95,mat='trim',off=0.2)
    s.brackets(((U0,V1),(U1,V1)),8.05,n=20)
    s.rail(((U0+0.4,V1+0.15),(U1-0.4,V1+0.15)),9.0,9.85,n=24)
    s.box(U0,U1,V1-0.35,V1+0.2,9.8,10.0,mat='trim')
    W((U0,V1+0.06),(U1,V1+0.06),[0.5],3.6,0.15,3.95,'door')
    W((U0,V1+0.06),(U1,V1+0.06),[0.17,0.83],3.8,0.55,3.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 9.0/total 9.6 m from facade proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
