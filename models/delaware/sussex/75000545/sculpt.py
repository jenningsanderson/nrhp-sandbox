#!/usr/bin/env python3
"""Maston House (3 mi. N of Seaford on Seaford-Atlanta Rd., Seaford).
Evidence: NPS Text Section 7 + Photos pp.1-12 viewed (exteriors pp.1,3,5). Built 1727, enlarged 1733; story-and-one-half brick dwelling, shed-roof dormers, one room deep, interior end chimneys, Flemish bond with glazed headers, stepped water table, gable ends with heavy belt course, narrow attic windows and diapered brickwork, plain box cornice, small contemporary frame addition on northern end, dated bricks 1727/1733. Photos: very steep shingle roof, low eaves, two shed dormers per slope, tall first-floor windows, white frame shed addition at one gable end.
MATCH: Chosen top candidate 5b6a46dc score 36.7 dist 3.3m area 86.8m2, 12.6x6.9m rectangle fitting one-room-deep brick block; isolated rural site, next candidates >220m away rejected. Frame addition not in footprint, modelled beyond NE end, flagged. Identity assumptive (no name/address in footprint data, but size/orientation/isolation converge).
Frame u at 58 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000545"; NAME="Maston House"; GERS="5b6a46dc-c3fb-45e9-8e56-0099ae8ee70c"
ANG=58; EAVE=3.1; TOTAL=6.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.648993375, 38.689049600000004)
FOOTPRINTS=[
 {'gersId': '5b6a46dc-c3fb-45e9-8e56-0099ae8ee70c', 'version': 4, 'outline': [[-75.6490657, 38.6890178], [-75.6489981, 38.6889849], [-75.648921, 38.6890814], [-75.6489887, 38.6891143], [-75.6490657, 38.6890178]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000249ddc4a8ae952c052ae3abc31584340a2aa532f89e952c00b783ea830584340022cf2eb87e952c015a4bed1335843404f7ee60789e952c05cdabae534584340249ddc4a8ae952c052ae3abc31584340",-75.648993375,38.689049600000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-6.5,6.5,-3.65,3.65,0,0.35,mat='trim')
    s.walls(-6.3,6.3,-3.45,3.45,0.35,3.1)
    s.roof_gable(-6.3,6.3,-3.45,3.45,3.1,6.6,axis='u',over=0.3)
    s.walls(6.3,8.0,-1.9,1.3,0.2,2.35)
    s.roof_shed_u(6.3,8.0,-1.9,1.3,2.9,2.35,over=0.18)

    F=((-6.3,3.45),(6.3,3.45)); Bk=((6.3,-3.45),(-6.3,-3.45))
    W(F,[0.52],1.05,0.35,2.55,'door'); W(F,[0.22,0.82],0.95,0.95,2.65)
    W(Bk,[0.25,0.75],0.95,0.95,2.65)
    for sgn in (1,-1):
        for u in (-3.4,3.4):
            v0,v1=(1.55,3.25) if sgn>0 else (-3.25,-1.55)
            s.box(u-0.58,u+0.58,v0,v1,3.55,4.85,mat='wall')
            if sgn>0: s.roof_shed_v(u-0.58,u+0.58,v0,v1,4.35,5.05,over=0.1)
            else: s.roof_shed_v(u-0.58,u+0.58,v0,v1,5.05,4.35,over=0.1)
            W(((u-0.58,sgn*3.25),(u+0.58,sgn*3.25)),[0.5],0.72,3.85,4.7)
    for ue in (-6.3,6.3):
        seg=((ue,-3.45),(ue,3.45)) if ue<0 else ((ue,3.45),(ue,-3.45))
        W(seg,[0.32,0.68],0.55,3.9,5.0)
    W(((8.0,1.3),(8.0,-1.9)),[0.5],0.8,1.0,2.0)

    s.band(-6.3,6.3,-3.45,3.45,0.35,0.62,mat='trim',off=0.1)
    s.band(-6.3,6.3,-3.45,3.45,2.88,3.1,mat='trim',off=0.09)
    s.chimney(-5.85,0,5.2,7.15,w=0.95,mat='wall'); s.chimney(5.85,0,5.2,7.15,w=0.95,mat='wall')
    for ue in (-6.42,6.42):
        for v,h in ((-1.6,4.4),(0,5.2),(1.6,4.4),(-0.8,3.7),(0.8,3.7)):
            s.box(ue-0.06,ue+0.06,v-0.28,v+0.28,h-0.28,h+0.28,mat='accent')
    s.steps(((-0.2,3.45),(1.4,3.45)),0.5,w=1.3,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1/ridge 6.6 m from story-and-a-half form + steep roof in Photos pp.1,3,5; Overture height 3.69 m is below ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
