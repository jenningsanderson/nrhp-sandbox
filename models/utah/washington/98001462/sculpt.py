#!/usr/bin/env python3
"""Hafen, Hans George, House (3003 Santa Clara Dr., Santa Clara).
Evidence: c.1862 one-and-half-story Victorian Eclectic cross-wing, stone foundation, adobe stucco painted, smaller west wing original, cross wing 2.5 ft taller, wood bay window gable end cross wing, two north entrances covered concrete porch Tuscan+engaged columns, 6/6 sash original/cross wing, rear additions + frame upper room hipped wide eaves, cedar shake roof. Photo p.1 viewed (cross wing, porch, bay).
MATCH: Named (Han George Hafen), 1.9 m, score 55.8, 105 m2. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.65366276699996, 37.13263852700004]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="98001462"; NAME='Hafen, Hans George, House'; GERS="7330d325-94c4-4e6d-ad83-b4b772d10779"
ANG=0.0; EAVE=4.0; TOTAL=8.0
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="stucco"
ANCHOR=(-113.65364720, 37.13270000)
FOOTPRINTS=[
 {'gersId': '7330d325-94c4-4e6d-ad83-b4b772d10779', 'version': 3, 'outline': [[-113.6535864, 37.132656], [-113.6535864, 37.132744], [-113.653708, 37.132744], [-113.653708, 37.132656], [-113.6535864, 37.132656]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010470d5cd4695cc020cf2edffa90424010470d5cd4695cc0c05e61c1fd9042408c48145ad6695cc0c05e61c1fd9042408c48145ad6695cc020cf2edffa90424010470d5cd4695cc020cf2edffa904240",-113.65364720,37.13270000)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=U0+Wd*0.05; A1=U0+Wd*0.6; B0=V0+Dp*0.1; B1=V0+Dp*0.9
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')  # foundation
    s.walls(U0+Wd*0.05,U0+Wd*0.6,V0+Dp*0.1,V0+Dp*0.9,0.45,3.4)  # volume 1
    s.roof_gable(U0+Wd*0.05,U0+Wd*0.6,V0+Dp*0.1,V0+Dp*0.9,3.4,6.2,axis='v',over=0.5)
    s.walls(U0+Wd*0.5,U0+Wd*0.98,V0+Dp*0.05,V0+Dp*0.95,0.45,4.2)  # volume 2
    s.roof_gable(U0+Wd*0.5,U0+Wd*0.98,V0+Dp*0.05,V0+Dp*0.95,4.2,7.4,axis='v',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A0,B1),(A1,B1)),[0.08, 0.18, 0.92],0.95,1.0,2.8,'rect')  # N windows
    W(((A1,B0),(A0,B0)),[0.167, 0.5, 0.833],0.95,1.0,2.8,'rect')  # S windows
    W(((A1,B0),(A1,B1)),[0.25, 0.75],0.95,1.0,2.8,'rect')  # E windows
    W(((A0,B1),(A0,B0)),[0.25, 0.75],0.95,1.0,2.8,'rect')  # W windows
    W(((A0,B1),(A1,B1)),[0.42, 0.58],1.0,0.45,2.45,'door')  # front door(s) N
    # open porch on columns (never solid box)
    _pc=(A0+A1)/2; _pu0,_pu1=_pc-(A1-A0)*0.275,_pc+(A1-A0)*0.275; _pv=B1; _po=_pv+1.9
    s.box(_pu0,_pu1,min(_pv,_po),max(_pv,_po),0,0.45,mat='trim')  # porch deck
    for _i in range(3): s.column(_pu0+(_pu1-_pu0)*(_i+0.5)/3,_po-1*0.25,0.45,2.85,r=0.13)
    s.roof_hip(_pu0,_pu1,min(_pv,_po),max(_pv,_po),2.85,3.75,inset=0.7,over=0.3)
    # bay window on cross-wing gable end
    s.walls(U0+Wd*0.62,U0+Wd*0.86,V0+Dp*0.90,V0+Dp*1.0,0.4,3.2)
    s.roof_hip(U0+Wd*0.62,U0+Wd*0.86,V0+Dp*0.90,V0+Dp*1.0,3.2,3.9,0.5,over=0.15)
    s.chimney(U0+Wd*0.35,V0+Dp*0.5,3.4,7.0,w=0.75)  # chimney seated in roof
    s.chimney(U0+Wd*0.75,V0+Dp*0.5,3.4,8.0,w=0.75)  # chimney seated in roof
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,3.68,4.0,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)  # water table
    s.steps(((A0,B1),(A1,B1)),0.5,w=2.2,top=0.45,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0 m ridge 7.2 m from documented stories/photo proportions; Overture height 5.396014213562012.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
