#!/usr/bin/env python3
"""Hurricane Library--City Hall (35 W. State St., Hurricane).
Evidence: 1938-40 one-story sandstone, raised basement, concrete foundation, hipped roof, large multi-pane metal sash, symmetrical facade central door flanked by pair large windows, basement door under concrete porch, stairs. Photo p.1 viewed.
MATCH: 6.7 m, score 33.3, named Hurricane Valley Pioneer Heritage Museum (reuse of Library/City Hall), 241 m2 at 35 W State. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.28871547399996, 37.17630167100003]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="91001444"; NAME='Hurricane Library--City Hall'; GERS="d86de6bc-6f82-4b3d-9028-eca929f3fa55"
ANG=1.34; EAVE=4.6; TOTAL=7.4
WALL=[0.64, 0.46, 0.34, 1]; ROOF=[0.44, 0.41, 0.38, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-113.28887882, 37.17633375)
FOOTPRINTS=[
 {'gersId': 'd86de6bc-6f82-4b3d-9028-eca929f3fa55', 'version': 2, 'outline': [[-113.2889804, 37.1762714], [-113.2887749, 37.1762752], [-113.2887796, 37.1763942], [-113.2889804, 37.1763942], [-113.2889804, 37.1762714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d7cba5a77e525cc02d1cad0f90964240f7d9b7497b525cc0458c8d2f9096424020706e5d7b525cc01f1acc1594964240d7cba5a77e525cc01f1acc1594964240d7cba5a77e525cc02d1cad0f90964240",-113.28887882,37.17633375)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=CU-Wd*0.96/2; A1=CU+Wd*0.96/2; B0=CV-Dp*0.96/2; B1=CV+Dp*0.96/2
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,1.2,mat='trim')  # foundation
    s.walls(A0,A1,B0,B1,1.2,4.6)
    s.roof_hip(A0,A1,B0,B1,4.6,6.8,inset=min(abs((A1)-(A0)),abs((B1)-(B0)))*0.32,over=0.45)
    # Stage 2: identity - openings, porch, signature features
    W(((A1,B0),(A0,B0)),[0.113, 0.887],1.5,1.6,3.9,'rect')  # S windows
    W(((A0,B1),(A1,B1)),[0.125, 0.375, 0.625, 0.875],1.5,1.6,3.9,'rect')  # N windows
    W(((A1,B0),(A1,B1)),[0.167, 0.5, 0.833],1.5,1.6,3.9,'rect')  # E windows
    W(((A0,B1),(A0,B0)),[0.167, 0.5, 0.833],1.5,1.6,3.9,'rect')  # W windows
    W(((A1,B0),(A0,B0)),[0.5],1.1,1.2,2.45,'door')  # front door(s) S
    # open porch on columns (never solid box)
    _pc=(A0+A1)/2; _pu0,_pu1=_pc-(A1-A0)*0.15,_pc+(A1-A0)*0.15; _pv=B0; _po=_pv+-1.8
    s.box(_pu0,_pu1,min(_pv,_po),max(_pv,_po),0,1.2,mat='trim')  # porch deck
    for _i in range(2): s.column(_pu0+(_pu1-_pu0)*(_i+0.5)/2,_po--1*0.25,1.2,2.85,r=0.13)
    s.box(_pu0-0.25,_pu1+0.25,min(_pv,_po)-0.25,max(_pv,_po)+0.25,2.85,3.12,mat='roof')  # flat porch roof/balcony
    s.chimney(U0+Wd*0.6,V0+Dp*0.5,3.9999999999999996,7.4,w=0.75)  # chimney seated in roof
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,4.279999999999999,4.6,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,1.2,1.48,mat='trim',off=0.07)  # water table
    s.steps(((A1,B0),(A0,B0)),0.5,w=2.2,top=1.2,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m ridge 6.8 m from documented stories/photo proportions; Overture height 5.965377330780029.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
