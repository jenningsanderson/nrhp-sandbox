#!/usr/bin/env python3
"""Congregation B'rith Sholem Synagogue (2750 Grant, Ogden).
Evidence: 1921 synagogue: single-story brick, gable ends east/west, broad overhang all sides, east wall projecting semicircular apse (ark), north/south walls four bays industrial steel sash 6/6 divided by pilasters, west door flanked by Byzantine columns supporting wide frieze + projecting semicircular pediment with carved Star in tympanum, engraved frieze, ornate Star-of-David grilles over front windows, three steps, recessed doors. Photo p.1: west gable front, arched pediment, columns.
MATCH: Nearest 13.6 m score 26.4 (<34, assumptive): 160 m2/20x10 m E-W long axis and h=7.31 converge with gable-ends-E/W single-story synagogue vs neighbouring houses h<4.7; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="85001394"; NAME="Congregation B'rith Sholem Synagogue"; GERS="d488a3ff-bc7a-4728-ad0b-b3bcb6a54307"
ANG=0; EAVE=4.6; TOTAL=6.15
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.9730973,41.2152476)
FOOTPRINTS=[
 {'gersId': 'd488a3ff-bc7a-4728-ad0b-b3bcb6a54307', 'version': 2, 'outline': [[-111.9729879, 41.2152857], [-111.9732042, 41.2152894], [-111.9732067, 41.2152095], [-111.9729904, 41.2152058], [-111.9729879, 41.2152857]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d7790a6f45fe5bc0f365587b8e9b44401cd544fa48fe5bc07616629a8e9b4440e12fc10449fe5bc0ee2422fc8b9b44409bd4867945fe5bc06b7418dd8b9b4440d7790a6f45fe5bc0f365587b8e9b4440",-111.9730973,41.2152476)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     s.walls(U0+1.2,U1-2.2,V0+0.7,V1-0.7,0,4.6)
     s.roof_gable(U0+1.2,U1-2.2,V0+0.7,V1-0.7,4.6,6.15,axis='u',over=0.9)  # shallow gable to photo (stage 5)
     s.cyl(U1-2.2,CV,3.4,0,4.2,mat='wall',seg=16)  # semicircular east apse
     s.cone(U1-2.2,CV,3.7,4.2,5.35,seg=16)

def openings(s):
     for b in (1.4,):
      rows(s,((U0+3,V0+0.7),(U1-4,V0+0.7)),4,1.6,b,b+2.4)
      rows(s,((U0+3,V1-0.7),(U1-4,V1-0.7)),4,1.6,b,b+2.4)
     s.win(((U0+1.2,CV-1.6),(U0+1.2,CV+1.6)),0.5,1.9,0.35,3.3,'door')
     for v in (CV-3.1,CV+3.1): s.win(((U0+1.2,v-0.7),(U0+1.2,v+0.7)),0.5,1.1,1.5,3.7)
     for v in (CV-1.7,CV+1.7): s.cyl(U0+0.55,v,0.34,0.35,4.3,mat='trim',seg=10)  # Byzantine columns
     s.box(U0+0.25,U0+1.1,CV-2.5,CV+2.5,4.3,4.95,mat='trim')  # frieze
     s.cyl(U0+0.65,CV,2.45,4.95,5.25,mat='trim',seg=18)  # semicircular pediment disc
     s.win(((U0+0.3,CV-0.8),(U0+0.3,CV+0.8)),0.5,1.0,5.0,6.1,'disc')  # Star tympanum (disc motif, lettering not modelled)
     s.steps(((U0+0.4,CV-1.8),(U0+0.4,CV+1.8)),0.5,w=2.6,top=0.4,n=3)

def refine(s):
     for u in [U0+4.5+i*3.6 for i in range(4)]:
      s.box(u-0.3,u+0.3,V0+0.35,V0+0.75,0,4.6,mat='wall'); s.box(u-0.3,u+0.3,V1-0.75,V1-0.35,0,4.6,mat='wall')  # bay pilasters
     s.band(U0+1.1,U1-2.1,V0+0.6,V1-0.6,4.35,4.65,mat='trim',off=0.1)

def stage5(s):
    # B'rith Sholem: shallow roof (above), Star grilles, pilasters, steps
    for v in (CV-3.1,CV+3.1):
        s.win(((U0+1.05,v-0.62),(U0+1.05,v+0.62)),0.5,0.95,2.55,3.75,'disc')  # Star-of-David grille motif
        s.box(U0+0.95,U0+1.35,v-0.85,v+0.85,1.35,1.62,mat='trim')
    for u in [U0+4.5+i*3.6 for i in range(4)]:
        s.box(u-0.42,u+0.42,V0+0.28,V0+0.82,0,4.6,mat='wall'); s.box(u-0.42,u+0.42,V1-0.82,V1-0.28,0,4.6,mat='wall')
        s.box(u-0.52,u+0.52,V0+0.24,V0+0.86,4.15,4.6,mat='trim'); s.box(u-0.52,u+0.52,V1-0.86,V1-0.24,4.15,4.6,mat='trim')
    s.steps(((U0+0.25,CV-2.1),(U0+0.25,CV+2.1)),0.5,w=3.4,top=0.5,n=4)
    s.band(U0+1.05,U1-2.05,V0+0.55,V1-0.55,4.28,4.68,mat='trim',off=0.13)  # frieze/cornice emphasis

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6, shallow ridge 6.15 (stage 5; Overture h 7.31 not followed); apse cone 5.35.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
