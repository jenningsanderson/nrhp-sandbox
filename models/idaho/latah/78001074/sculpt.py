#!/usr/bin/env python3
"""Hotel Moscow (78001074), 4th and Main Sts., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1891-92 Victorian Romanesque three-story light red brick, sandstone trim, polychromatic round-arched openings, main facade two broad + two narrow bays, broad arched entry double doors transom stone voussoirs on short piers, pier motif repeated east/south, paired molded belt courses below second casements and at roofline, stone sills at round-arched third windows (two pairs left, two narrow pairs right) archivolt trim, recessed geometric brick panels, small attic sash over entrances, stepped gable cresting, curved SE corner (turret roof removed), brick rear extension. Photo from SW.
MATCH: Nearest candidate 1489m2 merged downtown L-block; historic hotel modelled dominant at SE/Main-4th corner segment, rear/west fabric demoted. Rejected smaller fragments S/E as neighbouring storefronts. Candidate 9fbf3521-f9be-4bb4-bd81-b3facb041653 v2 score 34.5 dist 5.5m area 1488.8m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-117.00207445000001, 46.7319163], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001074"; NAME="Hotel Moscow"; GERS="9fbf3521-f9be-4bb4-bd81-b3facb041653"
ANG=0; EAVE=11.6; TOTAL=13.0
WALL=[0.62, 0.3, 0.22, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.00207445000001,46.7319163)
FOOTPRINTS=[{'gersId': '9fbf3521-f9be-4bb4-bd81-b3facb041653', 'version': 2, 'outline': [[-117.0020472, 46.7318022], [-117.0015943, 46.7318087], [-117.0016011, 46.7320328], [-117.0019788, 46.7320273], [-117.0020847, 46.7320258], [-117.0020881, 46.7319838], [-117.0025887, 46.7319815], [-117.0025922, 46.7318461], [-117.0020847, 46.7318531], [-117.0020847, 46.7318017], [-117.0020472, 46.7318022]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000001943948a21405dc00712cab1ab5d47400a97fa1e1a405dc0d2b650e8ab5d4740cf08803b1a405dc0b6cc3340b35d47404352b06b20405dc0bca31012b35d47409b94dd2722405dc0046a7b05b35d47407d4d203622405dc0d51929a5b15d4740b575cb692a405dc076e3dd91b15d4740618e79782a405dc0429a0c22ad5d47409b94dd2722405dc0f5fcc45cad5d47409b94dd2722405dc01f5498adab5d47401943948a21405dc00712cab1ab5d4740",-117.00207445000001,46.7319163)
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
    s.B.c=s.T(20,0)
    s.walls(6.0,34.0,-11.0,11.0,0,11.6)
    s.box(5.8,34.2,-11.2,11.2,11.6,12.0,mat="roof")
    s.walls(-20.0,6.0,-8.0,9.0,0,7.5,mat="wall")
    s.box(-20.2,6.2,-8.2,9.2,7.5,7.9,mat="roof")
    # curved SE corner hint: chamfer seg + corner pier
    s.seg((34.0,-6.0),(29.0,-11.0),0,11.6,"wall",0.08)
    wf(s,'E',0,34.0,3.0,0.25,4.2,'arch')
    for v in (-7.5,7.5):
        wf(s,'E',v,34.0,2.6,0.7,3.9)
        wf(s,'E',v,34.0,1.7,5.2,7.6)
    for v in (-8.6,-6.4,6.4,8.6): wf(s,'E',v,34.0,1.35,8.6,11.0,'arch')
    for v in (-2.2,2.2): wf(s,'E',v,34.0,1.5,5.2,7.6)
    for u in (11.0,17.0,23.0):
        wf(s,'S',u,-11.0,2.4,0.7,3.9)
        wf(s,'S',u,-11.0,1.6,5.2,7.6)
        wf(s,'S',u,-11.0,1.35,8.6,11.0,'arch')
        wf(s,'N',u,11.0,1.5,5.2,7.6); wf(s,'N',u,11.0,1.35,8.6,11.0,'arch')
    for u in (-14.0,-6.0,1.0):
        wf(s,'S',u,-8.0,1.8,1.0,3.6); wf(s,'S',u,-8.0,1.4,4.6,6.8)
    wf(s,'E',0,34.0,1.6,11.75,12.75)
    parapet(s,6.0,34.0,-11.0,11.0,11.6,12.45)
    for h0,h1 in ((4.55,4.95),(8.05,8.45)):
        s.band(6.0,34.0,-11.0,11.0,h0,h1,mat="trim",off=0.13)
    for v in (-10.6,-4.6,4.6,10.6):
        s.box(33.85,34.35,v-0.42,v+0.42,0,11.6,mat="trim")
    for u in (8.0,14.0,20.0,26.0,32.0):
        s.box(u-0.42,u+0.42,-11.35,-10.85,0,11.6,mat="trim")
    # stepped gable cresting over entry
    for i,w in enumerate((5.2,3.8,2.4)):
        s.box(33.8,34.35,-w/2,w/2,12.45+i*0.55,13.0+i*0.55,mat="wall")
    s.chimney(12.0,6.0,11.8,13.8,w=0.9,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.6m/total 13.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
