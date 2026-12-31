#!/usr/bin/env python3
"""Troy Hospital (11000524), 604 S. Main St., Troy, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1905 two-story vernacular Queen Anne house/hospital, main body 36x25ft, cross-gabled standing-seam roof, shingled upper/gables, lower asphalt siding resembling brick, painted red white trim, rock foundation, off-center enclosed entry with front-gabled roof (1936), large leaded-upper windows flanking, front-gabled dormer south + hipped dormer north, wide side gables with diamond accent, rear lean-to woodshed/laundry, brick + block chimneys, garage/carport separate. Photos 1-6 (SHPO form).
MATCH: Nearest candidate 98m2 rotated rectangle matches documented 11x7.6m/84m2 body; rejected larger neighbouring houses SE/NW. Frame along Main St diagonal, facade SW. Candidate 6fb7f493-134a-43c2-8258-44298654adb8 v2 score 34.1 dist 5.9m area 98.2m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.76717264999999, 46.735935925], never NRHP point. Frame u at -49deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000524"; NAME="Troy Hospital"; GERS="6fb7f493-134a-43c2-8258-44298654adb8"
ANG=-49; EAVE=5.7; TOTAL=8.8
WALL=[0.52, 0.18, 0.14, 1]; ROOF=[0.6, 0.62, 0.64, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.76717264999999,46.735935925)
FOOTPRINTS=[{'gersId': '6fb7f493-134a-43c2-8258-44298654adb8', 'version': 2, 'outline': [[-116.7672643, 46.7359443], [-116.7671752, 46.7358726], [-116.767081, 46.7359276], [-116.7671701, 46.7359992], [-116.7672643, 46.7359443]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000daf8b8db1a315dc0bc163e6c335e47405893026619315dc0e182c712315e47408318e8da17315dc0a41c27e0325e4740057e9e5019315dc0ebf0c638355e4740daf8b8db1a315dc0bc163e6c335e4740",-116.76717264999999,46.735935925)
T,_th=uv_transform(ANG)


def op(s,face,c,fix,w,h0,h1,kind="rect"):
    # seated proud opening: trim surround + dark glazing box (no fan/X muntins)
    sgn=-1 if face in "SW" else 1
    def seg(half,d0,d1,hh0,hh1,mat):
        b0,b1=fix+sgn*d0,fix+sgn*d1
        if face in "SN": s.box(c-half,c+half,min(b0,b1),max(b0,b1),hh0,hh1,mat=mat)
        else: s.box(min(b0,b1),max(b0,b1),c-half,c+half,hh0,hh1,mat=mat)
    seg(w/2+0.09,-0.03,0.07,h0-0.07,h1+0.07,"trim")
    if kind=="arch":
        seg(w/2,-0.02,0.13,h0,h1-w*0.28,"accent")
        seg(w*0.36,-0.02,0.13,h1-w*0.28,h1-w*0.10,"accent")
        seg(w*0.20,-0.02,0.13,h1-w*0.10,h1,"accent")
    elif kind=="gothic":
        seg(w/2,-0.02,0.13,h0,h1-w*0.42,"accent")
        seg(w*0.34,-0.02,0.13,h1-w*0.42,h1-w*0.18,"accent")
        seg(w*0.16,-0.02,0.13,h1-w*0.18,h1,"accent")
        seg(0.035,-0.02,0.16,h0,h1-w*0.3,"trim")
    elif kind=="door":
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,h1-0.55,h1-0.48,"trim")
    else:
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim")
        if w>1.25: seg(0.035,-0.02,0.16,h0,h1,"trim")
def dorm(s,u,v,face,base,w=1.9,h=1.9,depth=1.8):
    if face in "SN":
        v1=v+depth if face=="S" else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),base+h,base+h+w*0.55,axis="v",over=0.14)
        op(s,face,u,v,w*0.58,base+0.3,base+h-0.2)
    else:
        u1=u+depth if face=="W" else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,base,base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",over=0.14)
        op(s,face,v,u,w*0.58,base+0.3,base+h-0.2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=s.T(0,0)
    # documented 36x25ft body inset in footprint; front SW (-v)
    s.walls(-5.2,5.2,-3.8,3.8,0,5.7)
    s.roof_gable(-5.2,5.2,-3.8,3.8,5.7,8.6,axis="u",over=0.45)
    # front cross-gable (front slope only, not pyramidal) with paired sash
    s.box(-4.4,-0.4,-3.98,-3.7,3.6,5.7,mat="wall")
    s.roof_gable(-4.4,-0.4,-3.85,0.6,5.7,8.35,axis="v",over=0.3)
    for u in (-3.45,-1.35): op(s,'S',u,-3.98,0.95,4.25,5.5)
    # enclosed entry vestibule (1936), front-gabled, off-centre
    s.walls(-0.2,2.2,-5.5,-3.8,0,3.3)
    s.roof_gable(-0.2,2.2,-5.5,-3.8,3.3,4.9,axis="v",over=0.25)
    op(s,'S',1.0,-5.5,1.05,0.35,2.75,'door')
    op(s,'W',-4.65,-0.2,0.8,1.2,2.5)
    for u in (-0.2,2.2): s.box(u-0.11,u+0.11,-5.61,-5.39,0,3.3,mat="trim")
    s.box(-0.1,2.1,-6.15,-5.5,0,0.35,mat="trim")
    # large leaded-upper windows flanking entry
    for u in (-3.6,3.9):
        op(s,'S',u,-3.8,1.5,1.15,3.15)
        s.box(u-0.75,u+0.75,-3.99,-3.8,2.72,2.8,mat="trim")
    op(s,'S',4.1,-3.8,1.0,4.2,5.5)
    # front-gabled dormer south (two narrow sash), hipped-look dormer north
    s.walls(2.5,4.7,-3.6,-1.8,5.45,7.15,sides="EWS")
    s.roof_gable(2.5,4.7,-3.6,-1.8,7.15,8.35,axis="v",over=0.14)
    for u in (3.05,4.15): op(s,'S',u,-3.6,0.72,5.75,6.95)
    dorm(s,-1.6,3.6,'N',5.45,w=1.8,h=1.55,depth=1.7)
    # wide side gables: paired sash, gable sash, seated diamond accent
    for face,fix in (('E',5.2),('W',-5.2)):
        for v in (-2.2,1.6):
            op(s,face,v,fix,1.1,1.2,3.0); op(s,face,v,fix,1.1,4.15,5.5)
        op(s,face,-0.3,fix,1.35,6.25,7.45)
        sgn=1 if face=='E' else -1
        for half,h0,h1 in ((0.16,7.62,7.84),(0.42,7.84,8.08),(0.16,8.08,8.3)):
            b0,b1=fix+sgn*-0.02,fix+sgn*0.14
            s.box(min(b0,b1),max(b0,b1),-0.3-half,-0.3+half,h0,h1,mat="trim")
    # rear lean-to woodshed/laundry
    s.walls(-4.6,3.4,3.8,6.0,0,2.8)
    s.roof_shed_v(-4.6,3.4,3.8,6.0,3.55,2.8,over=0.2)
    for u in (-3.2,1.8): op(s,'N',u,6.0,0.95,1.2,2.45)
    s.band(-5.2,5.2,-3.8,3.8,0,0.55,mat="trim",off=0.08)
    s.band(-5.2,5.2,-3.8,3.8,3.5,3.78,mat="trim",off=0.09)
    s.band(-5.2,5.2,-3.8,3.8,5.42,5.7,mat="trim",off=0.09)
    s.chimney(3.9,2.8,6.4,8.8,w=0.8,mat="wall")
    s.chimney(-1.5,5.0,3.0,4.55,w=0.65,mat="trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.7m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
