#!/usr/bin/env python3
"""Stanworth, Emanuel and Ursella, House (198 S. Main St., Hurricane).
Evidence: One-and-half-story central block projecting bays E/S/W nearly cruciform, reddish-brown brick, each bay gable decorative shingles + cornice returns, steep asphalt roof, gablets over wider north section, three brick chimneys, SE corner entry under 3-sided porch on Doric columns, two rectangular porches turned columns, SW enclosed porch addition, 1/1 sash, leaded transom over large fixed sash E/S bay ends. Photo p.1 viewed.
MATCH: Score 35.0, 5.0 m, 175 m2, NW corner 200 South/Main. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.28830443399994, 37.17387627800008]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="92001692"; NAME='Stanworth, Emanuel and Ursella, House'; GERS="61869b58-ee80-44c6-ae90-45c741da705a"
ANG=0.89; EAVE=4.2; TOTAL=8.6
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="brick"
ANCHOR=(-113.28842258, 37.17388246)
FOOTPRINTS=[
 {'gersId': '61869b58-ee80-44c6-ae90-45c741da705a', 'version': 3, 'outline': [[-113.2884856, 37.1738636], [-113.2884847, 37.1738179], [-113.2884565, 37.1738183], [-113.2884564, 37.1738108], [-113.2883948, 37.1738115], [-113.2883951, 37.1738228], [-113.2883831, 37.1738218], [-113.2883557, 37.1738436], [-113.2883559, 37.1738549], [-113.2883491, 37.173855], [-113.28835, 37.1739031], [-113.2883523, 37.1739031], [-113.2883532, 37.1739472], [-113.2883679, 37.173947], [-113.2883682, 37.1739612], [-113.2884579, 37.1739601], [-113.2884575, 37.1739403], [-113.2884789, 37.1739401], [-113.2884783, 37.1739106], [-113.2884854, 37.1739099], [-113.2884851, 37.173895], [-113.2884842, 37.1738947], [-113.2884836, 37.173864], [-113.2884856, 37.1738636]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000180000007c574e8c76525cc07ffb9529419642405ef9878876525cc0cefa39aa3f9642406474401276525cc021f994ad3f9642409a14d51176525cc086d8aa6e3f9642408995760f75525cc098158a743f964240e8b4b81075525cc04ba654d33f96424006ce63de74525cc07a2af1ca3f9642405f47776b74525cc0384fd08140964240f4064e6c74525cc0ebdf9ae0409642403095c84f74525cc0809f71e1409642404df38e5374525cc02596ef74429642407d8e345d74525cc02596ef74429642409becfa6074525cc08a9ddfe643964240d6eda29e74525cc0601e32e543964240350de59f74525cc0ef62505c4496424076b11f1876525cc08a271653449642404d32721676525cc06cfafdac439642408245347076525cc0437b50ab43964240c306b06d76525cc0c0b6d9b342964240e797778b76525cc0ae79faad429642408878358a76525cc00ef8fc30429642406a1a6f8676525cc04fb9782e42964240acdbea8376525cc0d3f9f02c419642407c574e8c76525cc07ffb952941964240",-113.28842258,37.17388246)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=U0+Wd*0.22; A1=U0+Wd*0.78; B0=V0+Dp*0.05; B1=V0+Dp*0.95
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')  # foundation
    s.walls(U0+Wd*0.22,U0+Wd*0.78,V0+Dp*0.05,V0+Dp*0.95,0.45,4.2)  # volume 1
    s.roof_gable(U0+Wd*0.22,U0+Wd*0.78,V0+Dp*0.05,V0+Dp*0.95,4.2,8.0,axis='v',over=0.5)
    s.walls(U0+Wd*0.02,U0+Wd*0.98,V0+Dp*0.3,V0+Dp*0.72,0.45,4.2)  # volume 2
    s.roof_gable(U0+Wd*0.02,U0+Wd*0.98,V0+Dp*0.3,V0+Dp*0.72,4.2,7.6,axis='u',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A1,B0),(A0,B0)),[0.08, 0.18, 0.92],0.95,1.0,2.9,'rect')  # S windows
    W(((A0,B1),(A1,B1)),[0.125, 0.375, 0.625, 0.875],0.95,1.0,2.9,'rect')  # N windows
    W(((A1,B0),(A1,B1)),[0.167, 0.5, 0.833],0.95,1.0,2.9,'rect')  # E windows
    W(((A0,B1),(A0,B0)),[0.167, 0.5, 0.833],0.95,1.0,2.9,'rect')  # W windows
    W(((A1,B0),(A0,B0)),[0.5],1.1,0.45,2.45,'door')  # front door(s) S
    # open porch on columns (never solid box)
    _pc=(A0+A1)/2; _pu0,_pu1=_pc-(A1-A0)*0.225,_pc+(A1-A0)*0.225; _pv=B0; _po=_pv+-2.0
    s.box(_pu0,_pu1,min(_pv,_po),max(_pv,_po),0,0.45,mat='trim')  # porch deck
    for _i in range(4): s.column(_pu0+(_pu1-_pu0)*(_i+0.5)/4,_po--1*0.25,0.45,2.85,r=0.13)
    s.roof_hip(_pu0,_pu1,min(_pv,_po),max(_pv,_po),2.85,3.75,inset=0.7,over=0.3)
    s.chimney(U0+Wd*0.35,V0+Dp*0.5,3.6,8.6,w=0.75)  # chimney seated in roof
    s.chimney(U0+Wd*0.65,V0+Dp*0.35,3.6,8.4,w=0.75)  # chimney seated in roof
    s.chimney(U0+Wd*0.65,V0+Dp*0.7,3.6,8.4,w=0.75)  # chimney seated in roof
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,3.8800000000000003,4.2,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)  # water table
    s.steps(((A1,B0),(A0,B0)),0.5,w=2.2,top=0.45,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m ridge 8.0 m from documented stories/photo proportions; Overture height 4.408362865447998.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
