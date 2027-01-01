#!/usr/bin/env python3
"""Midway Social Hall (71 E. Main St., Midway).
Evidence: 1898 Midway Social Hall: one-story pot-rock coursed rubble, Greek Revival suggestions, one-part block, symmetrical principal south facade, tall wood double-hung windows with pedimented lintels, stucco-moulded triple-light entry doors with large transom, west facade four small double-hung windows, east two windows, north loading docks/basement entry, eave height 18 ft, modest wood cornice, hip roof asphalt shingles, connected stepped-gable pot-rock building east separately owned NOT modelled. Photos p.1 viewed (south front). Section 7 read.
MATCH: Named point-in-footprint top candidate 'Midway Social Hall' score 115.0, 421 m2. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="95000981"; NAME='Midway Social Hall'; GERS="25c84a6b-8263-463c-9820-513725cb5f2c"
ANG=0; EAVE=5.5; TOTAL=8.4
WALL=[0.74, 0.68, 0.58, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.3, 0.34, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-111.471092925, 40.512454)
FOOTPRINTS=[
 {'gersId': '25c84a6b-8263-463c-9820-513725cb5f2c', 'version': 2, 'outline': [[-111.4709935, 40.5125687], [-111.4711873, 40.5125712], [-111.4711924, 40.5123393], [-111.4709985, 40.5123368], [-111.4709935, 40.5125687]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003bc8ebc124de5bc004bae5d99b41444098f2c6ee27de5bc08c6fdeee9b414440ec072b0428de5bc04ffa8c5594414440c37de4d624de5bc0c6449440944144403bc8ebc124de5bc004bae5d99b414440",-111.471092925,40.512454)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(U0,U1,V0,V1,0.55,5.5)
    s.roof_hip(U0,U1,V0,V1,5.5,8.4,4.2,over=0.45)
    W((U0,V0),(U1,V0),[0.5],2.2,0.55,3.6,'door'); W((U0,V0),(U1,V0),[0.5],2.2,3.75,4.45)
    W((U0,V0),(U1,V0),[0.14,0.3,0.7,0.86],1.05,1.3,4.2)
    for t in (0.16,0.38,0.62,0.84): W((U0,V0),(U0,V1),[t],0.9,1.8,3.9)
    for t in (0.3,0.7): W((U1,V0),(U1,V1),[t],0.9,1.8,3.9)
    W((U0,V1),(U1,V1),[0.3,0.7],2.0,0.55,3.4,'door')
    s.band(U0,U1,V0,V1,5.18,5.55,mat='trim',off=0.12)
    s.band(U0,U1,V0,V1,0.55,1.0,mat='trim',off=0.08)
    s.box(CU-1.5,CU+1.5,V0-0.25,V0+0.05,3.55,4.6,mat='trim')
    s.steps(((U0,V0),(U1,V0)),0.5,w=3.4,top=0.55,n=4)
    s.chimney(CU,CV+3,7.2,9.0,0.8,mat='trim')

    # stage-5: lintels, triple-light entry, cornice, rubble coursing
    for t in (0.14,0.3,0.7,0.86):
        u=U0+Wd*t
        s.box(u-0.72,u+0.72,V0-0.2,V0+0.02,4.22,4.52,mat='trim')
        s.pyramid(u,V0-0.09,0.72,0.14,4.52,4.8)
    for t in (0.16,0.38,0.62,0.84):
        v=V0+Dp*t; s.box(U0-0.2,U0+0.02,v-0.62,v+0.62,3.92,4.2,mat='trim')
    for t in (0.3,0.7):
        v=V0+Dp*t; s.box(U1-0.02,U1+0.2,v-0.62,v+0.62,3.92,4.2,mat='trim')
    W((U0,V0),(U1,V0),[0.425,0.575],0.55,0.85,3.55)
    s.box(CU-1.62,CU+1.62,V0-0.28,V0+0.04,3.62,4.62,mat='trim')
    W((U0,V0),(U1,V0),[0.5],2.5,3.78,4.45)
    s.brackets(((U0,V0-0.32),(U1,V0-0.32)),5.2,n=14)
    s.brackets(((U0-0.32,V0),(U0-0.32,V1)),5.2,n=12)
    s.brackets(((U1+0.32,V0),(U1+0.32,V1)),5.2,n=12)
    for i in range(7):
        h=1.15+i*0.58
        s.band(U0,U1,V0,V1,h,h+0.14,mat='trim',off=0.035)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.5 m (18 ft per Section 7), hip ridge 8.4 m; Overture height 6.09 m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
