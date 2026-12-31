#!/usr/bin/env python3
"""Moscow Post Office and Courthouse (73000686), Washington and 3rd Sts., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). Beaux Arts three-story red brick, ivory terra cotta trim, ground story tall round-arched Palladian windows (eight-over-eight center, four-pane sidelights, fanlight), second six-over-six rectangular with terra cotta keystones, short attic story small windows between brick/terra-cotta panels under wide dentilled classical cornice, hipped roof, main entry central bay five-bay front up ten steps to granite porch, west three-bay doorway, raised basement grille openings. Photos from NW show five arched bays on long west face, three-bay north entry face, small rooftop structure.
MATCH: Point-in-footprint score90, named Moscow City Hall (current use), 510m2 rectangle 17.3x29.5m matches three-story block. Candidate 16bd9219-b6f4-4ef3-9041-1ab4b2e19e1e v3 score 90.0 dist 0.0m area 510.5m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.999690975, 46.7326648], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000686"; NAME="Moscow Post Office and Courthouse"; GERS="16bd9219-b6f4-4ef3-9041-1ab4b2e19e1e"
ANG=0; EAVE=11.2; TOTAL=13.6
WALL=[0.58, 0.26, 0.19, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.999690975,46.7326648)
FOOTPRINTS=[{'gersId': '16bd9219-b6f4-4ef3-9041-1ab4b2e19e1e', 'version': 3, 'outline': [[-116.9995799, 46.7327992], [-116.9998066, 46.7327974], [-116.999802, 46.7325304], [-116.9995754, 46.7325322], [-116.9995799, 46.7327992]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000004b0ff91df93f5dc07a443b5dcc5d4740cc54d2d4fc3f5dc003cc214ecc5d47406d1e87c1fc3f5dc0b4a95f8ec35d4740b638190bf93f5dc02b22799dc35d47404b0ff91df93f5dc07a443b5dcc5d4740",-116.999690975,46.7326648)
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
    s.B.c=s.T(0,0)
    s.walls(-8.65,8.65,-14.75,14.75,0,11.2)
    s.roof_hip(-8.65,8.65,-14.75,14.75,11.2,13.6,6.0,over=0.45)
    for v in (-11.0,-5.5,0,5.5,11.0):
        wf(s,'W',v,-8.65,2.3,1.7,5.1,'arch')
        wf(s,'W',v,-8.65,1.5,6.3,8.9)
        wf(s,'W',v,-8.65,1.05,9.75,10.75)
        wf(s,'E',v,8.65,2.3,1.7,5.1,'arch')
        wf(s,'E',v,8.65,1.5,6.3,8.9)
        wf(s,'E',v,8.65,1.05,9.75,10.75)
    for u in (-5.2,5.2):
        wf(s,'N',u,14.75,2.3,1.7,5.1,'arch')
        wf(s,'N',u,14.75,1.5,6.3,8.9)
        wf(s,'S',u,-14.75,2.3,1.7,5.1,'arch')
        wf(s,'S',u,-14.75,1.5,6.3,8.9)
    wf(s,'N',0,14.75,2.0,1.55,4.9,'arch')
    wf(s,'S',0,-14.75,2.0,1.55,4.9,'arch')
    for u in (-5.2,0,5.2):
        wf(s,'N',u,14.75,1.05,9.75,10.75); wf(s,'S',u,-14.75,1.05,9.75,10.75)
    s.steps(((-2.2,14.75),(2.2,14.75)),0.5,w=3.4,top=1.55,n=6)
    s.steps(((-2.2,-14.75),(2.2,-14.75)),0.5,w=3.4,top=1.55,n=6)
    s.band(-8.65,8.65,-14.75,14.75,0,1.45,mat="trim",off=0.10)
    s.band(-8.65,8.65,-14.75,14.75,5.55,5.95,mat="trim",off=0.12)
    s.band(-8.65,8.65,-14.75,14.75,9.35,9.7,mat="trim",off=0.12)
    s.band(-8.65,8.65,-14.75,14.75,10.85,11.35,mat="trim",off=0.20)
    s.brackets(((-8.9,-14.75),(-8.9,14.75)),10.9,n=16)
    s.brackets(((8.9,-14.75),(8.9,14.75)),10.9,n=16)
    s.box(-1.6,1.6,-3.2,0.4,12.9,14.15,mat="wall")
    s.pyramid(0,-1.4,1.9,2.1,14.15,15.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 13.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,wall_color=WALL))
if __name__=="__main__":
    main()
