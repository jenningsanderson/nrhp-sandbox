#!/usr/bin/env python3
"""Stewart-Hewlett Ranch Dairy Barn (Off UT 35, Woodland).
Evidence: 1934-35 Stewart-Hewlett Ranch Dairy Barn: 2.5-story frame barn, gambrel roof (modelled as steep gable/hip approximation), concrete foundation, vertical board-and-batten siding, about 34x150 ft, sliding double doors at each end, evenly spaced small multi-pane first-story windows along sides, hayloft doorways at wider intervals on second story, metal roofing, shed-roof lean-to on west side. Photos p.1 viewed (northwest corner, long side with lean-to). Section 7 read.
MATCH: Top candidate score 35.5, margin 5.4 over second long barn trace 8a90d900, 505 m2, 4.5 m, length 47 m vs 150 ft = 45.7 m convergence; identity held (close second long trace, width includes lean-to).
Frame u at -10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001139"; NAME='Stewart-Hewlett Ranch Dairy Barn'; GERS="38655e90-8e49-46ea-8d5d-509f083d2db6"
ANG=-10; EAVE=5.6; TOTAL=9.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-111.13632726666667, 40.55630416666667)
FOOTPRINTS=[
 {'gersId': '38655e90-8e49-46ea-8d5d-509f083d2db6', 'version': 2, 'outline': [[-111.1361905, 40.5564591], [-111.1363676, 40.5564832], [-111.136392, 40.5563794], [-111.1363294, 40.5563709], [-111.1363993, 40.556074], [-111.1362848, 40.5560584], [-111.1361905, 40.5564591]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a8e15b58b7c85bc0e207420d3a474440fa8e2b3fbac85bc000636cd73a474440e8db82a5bac85bc08495af7037474440ee9ef29eb9c85bc019f9612937474440a02c21c4bac85bc0f513ce6e2d47444048bce1e3b8c85bc04255f1eb2c474440a8e15b58b7c85bc0e207420d3a474440",-111.13632726666667,40.55630416666667)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0+2.2,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0+2.2,U1,V0,V1,0.5,5.6)
    # stage-5 gambrel: lower steep slopes + upper gable
    s.roof_shed_u(U0+2.2,U0+4.6,V0,V1,5.6,7.9,over=0.3)
    s.roof_shed_u(U1-2.4,U1,V0,V1,7.9,5.6,over=0.3)
    s.roof_gable(U0+4.6,U1-2.4,V0,V1,7.9,9.6,axis='v',over=0.3)
    for vv in (V0,V1):
        s.box(U0+2.2,U1,vv-0.14,vv+0.14,5.6,6.7,mat='wall')
        s.box(U0+3.4,U1-1.2,vv-0.14,vv+0.14,6.7,7.9,mat='wall')
        s.box(U0+4.6,U1-2.4,vv-0.14,vv+0.14,7.9,8.9,mat='wall')
    s.walls(U0,U0+2.2,V0+3,V1-3,0.5,3.4)
    s.roof_shed_u(U0,U0+2.4,V0+3,V1-3,3.25,4.35,over=0.3)
    W((U0+2.2,V1),(U1,V1),[0.5],3.2,0.5,4.2,'door'); W((U0+2.2,V0),(U1,V0),[0.5],3.2,0.5,4.2,'door')
    W((U0+2.2,V1),(U1,V1),[0.5],1.5,6.0,8.15,'door'); W((U0+2.2,V0),(U1,V0),[0.5],1.5,6.0,8.15,'door')
    for t in (0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.93):
        W((U1,V0),(U1,V1),[t],0.85,1.5,2.7)
    for t in (0.18,0.42,0.66,0.88):
        W((U1,V0),(U1,V1),[t],1.25,3.7,5.3,'door')
    for i in range(12): s.box(U1-0.06,U1+0.12,V0+Dp*i/12,V0+Dp*i/12+0.18,0.5,5.6,mat='accent')
    s.band(U0+2.2,U1,V0,V1,5.32,5.62,mat='trim',off=0.09)

    for t in (0.08,0.24,0.4,0.56,0.72,0.88):
        W((U0,V0+3),(U0,V1-3),[t],0.85,1.35,2.6)
    for i in range(16):
        v=V0+3+(Dp-6)*i/16
        s.box(U0-0.12,U0+0.06,v,v+0.18,0.5,3.4,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 9.6 m 2.5-story gambrel barn; Overture height 2.16 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
