#!/usr/bin/env python3
"""Nordby Farmstead (09000293), 1301 Old Highway 95, Genesee, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1904/1949 square two-story cube farmhouse, clipped pyramid/hipped roof, one-story north extension with hipped roof, east facade centered Colonial Revival projecting entry with glass-block sidelights, plate windows with metal awnings flanking, second floor single center + paired windows with green shutters, one-over-one sash, aluminum siding, center chimney. Farmstead also has red split-gable barn (4200 sq ft, separate footprint west), woodshed, tent house, pumphouse, garage. Photos 1-11.
MATCH: Nearest candidate is a 478m2 merged house/garage blob SE of NRHP point; farmhouse modelled at cube scale inset, garage demoted SE, barn/outbuildings on other footprints not modelled. Rejected 3b1101b3 (371m2, matches 4200sqft barn) as the barn, not the house. Candidate ce6b358c-2d59-4f14-96e5-a62c87dc38c2 v4 score 0.0 dist 48.5m area 477.7m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.909322325, 46.5647054], never NRHP point. Frame u at -13deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000293"; NAME="Nordby Farmstead"; GERS="ce6b358c-2d59-4f14-96e5-a62c87dc38c2"
ANG=-13; EAVE=6.2; TOTAL=8.8
WALL=[0.92, 0.92, 0.9, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.909322325,46.5647054)
FOOTPRINTS=[{'gersId': 'ce6b358c-2d59-4f14-96e5-a62c87dc38c2', 'version': 4, 'outline': [[-116.9091351, 46.5647648], [-116.9094541, 46.5648144], [-116.9095095, 46.564646], [-116.9091906, 46.5645964], [-116.9091351, 46.5647648]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000005389fc442f3a5dc04bf784364a484740a42df87e343a5dc0aa2798d64b484740af795567353a5dc09be8f351464847402935c52d303a5dc03cb8e0b1444847405389fc442f3a5dc04bf784364a484740",-116.909322325,46.5647054)
T,_th=uv_transform(ANG)

def wf(s,face,c,fix,w,h0,h1,kind="rect"):
    # plain sash/door centred at c on an axis face; fix = face plane coord
    if face in "SN": seg=((c-w/2,fix),(c+w/2,fix))
    else: seg=((fix,c-w/2),(fix,c+w/2))
    s.win(seg,0.5,w,h0,h1,kind)
def gambrel(s,u0,u1,v0,v1,eave,mid,ridge,axis="u",mat="roof",gmat="wall"):
    # true smooth two-slope profile, single quads per slope, closed gable ends
    if axis=="u":
        vm=(v0+v1)/2; inset=(v1-v0)*0.22
        prof=[(v0-0.25,eave),(v0+inset,mid),(vm,ridge),(v1-inset,mid),(v1+0.25,eave)]
        for i in range(4):
            (va,ha),(vb,hb)=prof[i],prof[i+1]
            s.B.roof_quad(mat,(s.T(u0-0.25,va),ha),(s.T(u1+0.25,va),ha),(s.T(u1+0.25,vb),hb),(s.T(u0-0.25,vb),hb))
        for u in (u0,u1):
            pts=[(v0,eave),(v0+inset,mid),(vm,ridge),(v1-inset,mid),(v1,eave)]
            for i in range(1,4):
                s.B.g.triangle(gmat,P(s.T(u,pts[0][0]),pts[0][1]),P(s.T(u,pts[i][0]),pts[i][1]),P(s.T(u,pts[i+1][0]),pts[i+1][1]))
    else:
        um=(u0+u1)/2; inset=(u1-u0)*0.22
        prof=[(u0-0.25,eave),(u0+inset,mid),(um,ridge),(u1-inset,mid),(u1+0.25,eave)]
        for i in range(4):
            (ua,ha),(ub,hb)=prof[i],prof[i+1]
            s.B.roof_quad(mat,(s.T(ua,v1+0.25),ha),(s.T(ua,v0-0.25),ha),(s.T(ub,v0-0.25),hb),(s.T(ub,v1+0.25),hb))
        for v in (v0,v1):
            pts=[(u0,eave),(u0+inset,mid),(um,ridge),(u1-inset,mid),(u1,eave)]
            for i in range(1,4):
                s.B.g.triangle(gmat,P(s.T(pts[0][0],v),pts[0][1]),P(s.T(pts[i][0],v),pts[i][1]),P(s.T(pts[i+1][0],v),pts[i+1][1]))
def parapet(s,u0,u1,v0,v1,h0,h1,mat="wall"):
    s.band(u0,u1,v0,v1,h0,h1,mat=mat,off=0.10)
    s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h1-0.12,h1,mat="trim")

def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=s.T(-2,0)
    s.walls(-7.5,3.5,-5.5,5.5,0,6.2)
    s.roof_hip(-7.5,3.5,-5.5,5.5,6.2,8.8,3.2)
    s.walls(-7.5,0.5,5.5,8.6,0,3.4)
    s.roof_hip(-7.5,0.5,5.5,8.6,3.4,5.0,2.0)
    s.walls(5.0,11.0,-8.2,-2.2,0,2.7,mat="trim")
    s.roof_hip(5.0,11.0,-8.2,-2.2,2.7,4.3,2.2)
    wf(s,'E',0,3.5,1.2,0.4,2.7,'door')
    for v in (-3.6,3.6): wf(s,'E',v,3.5,1.7,1.0,2.7)
    wf(s,'E',0,3.5,1.0,4.2,5.7)
    for v in (-4.2,-2.9,2.9,4.2): wf(s,'E',v,3.5,0.95,4.2,5.7)
    for u in (-5.5,-1.5,1.8):
        wf(s,'S',u,-5.5,1.0,1.1,2.6); wf(s,'S',u,-5.5,1.0,4.2,5.7)
    for u in (-5.5,1.8): wf(s,'N',u,5.5,1.0,4.2,5.7)
    for u in (-6.0,-3.0): wf(s,'N',u,8.6,1.0,1.1,2.5)
    wf(s,'W',0,-7.5,1.1,0.4,2.6,'door')
    for v in (-3.5,3.5): wf(s,'W',v,-7.5,1.0,4.2,5.7)
    # projecting entry porch, open columns + pediment
    s.box(3.5,5.1,-1.6,1.6,0,0.45,mat="trim")
    for v in (-1.35,1.35): s.column(4.85,v,0.45,3.1,r=0.13)
    s.roof_gable(3.4,5.2,-1.8,1.8,3.1,3.95,axis="u",over=0.12)
    for v in (-3.6,3.6): s.roof_shed_u(3.5,4.5,v-1.1,v+1.1,3.15,2.85,over=0.05)
    s.band(-7.5,3.5,-5.5,5.5,0,0.55,mat="trim",off=0.08)
    s.band(-7.5,3.5,-5.5,5.5,5.95,6.25,mat="trim",off=0.10)
    s.chimney(-2,0,7.6,9.3,w=0.8,mat="roof")
    s.chimney(-3.5,7.0,4.2,5.6,w=0.45,mat="roof")
    for v in (-4.95,-2.05,2.05,4.95): s.box(3.52,3.72,v-0.28,v+0.28,4.15,5.75,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
