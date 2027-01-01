#!/usr/bin/env python3
"""East Entrance Residence (E Entrance 150 ft. N of UT 9, Springdale).
Evidence: NPS-Rustic one-story residence 49x28 ft, random ashlar red sandstone stepped lower courses, shake gable roof 2 ft overhang exposed beams/rafter ends, clapboard gable, subsidiary front gable over porch with cyma-curve braces, side gable over W porch, 4-light double casements stone sills/lintels, front/side doors, garage door flush boards, red sandstone chimney. Photo p.1 viewed (long stone facade, porch gable right).
MATCH: NRHP point offset; residence documented 150 ft N of UT-9, facade S, 49x28 ft (127 m2). 58e83e47 (145 m2) is north of road; named 'East Entrance Ranger Station' 7530bfc2 sits on road edge and is rejected as the office. Identity held.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-112.87881212599996, 37.23371326300003]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="86003712"; NAME='East Entrance Residence'; GERS="58e83e47-2a50-4445-84ea-01f0169d5098"
ANG=107.96; EAVE=3.1; TOTAL=5.8
WALL=[0.58, 0.34, 0.24, 1]; ROOF=[0.4, 0.35, 0.28, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-112.87673249, 37.23368298)
FOOTPRINTS=[
 {'gersId': '58e83e47-2a50-4445-84ea-01f0169d5098', 'version': 1, 'outline': [[-112.8767367, 37.2337453], [-112.8768271, 37.2337219], [-112.8767676, 37.2335764], [-112.8766847, 37.2335979], [-112.876718, 37.2336795], [-112.8766897, 37.2336868], [-112.8767076, 37.2337307], [-112.8767285, 37.2337253], [-112.8767367, 37.2337453]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fd6c3f741c385cc0ff8bb15deb9d4240c7af69ef1d385cc0f36d6699ea9d4240500cdaf51c385cc0078fdbd4e59d4240d4d9249a1b385cc007753689e69d42402174d0251c385cc0711fb935e99d42405d8f1daf1b385cc0e2c0f572e99d4240e68931fa1b385cc01d4938e3ea9d424027beda511c385cc0b8dfebb5ea9d4240fd6c3f741c385cc0ff8bb15deb9d4240",-112.87673249,37.23368298)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.9,0.9)
A0=CU-Wd*0.9/2; A1=CU+Wd*0.9/2; B0=CV-Dp*0.9/2; B1=CV+Dp*0.9/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Documented 49x28 ft residence inside trace; identity still held.
    s.box(A0-0.18,A1+0.18,B0-0.18,B1+0.18,0,0.65,mat='wall')  # stepped lower courses
    s.walls(A0,A1,B0,B1,0.45,3.1)
    s.roof_gable(A0,A1,B0,B1,3.1,5.0,axis='u',over=0.6)
    s.brackets(((A0,B0),(A1,B0)),3.1,n=10); s.brackets(((A1,B1),(A0,B1)),3.1,n=10)
    # Regular 4-light double casements all elevations.
    W(((A0,B0),(A1,B0)),[0.1,0.3,0.5,0.7,0.9],0.9,1.0,2.5)
    W(((A1,B1),(A0,B1)),[0.1,0.28,0.46,0.9],0.9,1.0,2.5)      # front, gap at porch door
    W(((A0,B1),(A0,B0)),[0.25,0.75],0.9,1.0,2.5)
    W(((A1,B0),(A1,B1)),[0.22,0.78],0.9,1.0,2.5)
    W(((A1,B1),(A0,B1)),[0.68],1.0,0.15,2.3,'door')           # front door under porch gable
    W(((A1,B0),(A1,B1)),[0.5],1.7,0.1,2.2,'door')             # flush-board garage door
    # Subsidiary front gable porch: open on columns, full documented scale.
    _pu0,_pu1=A0+(A1-A0)*0.56,A0+(A1-A0)*0.8
    s.box(_pu0,_pu1,B1,B1+2.0,0,0.4,mat='trim')
    for _f in (0.06,0.5,0.94): s.column(_pu0+(_pu1-_pu0)*_f,B1+1.75,0.4,2.8,r=0.15)
    s.roof_gable(_pu0,_pu1,B1,B1+2.0,2.8,4.35,axis='v',over=0.35)
    s.brackets(((_pu0,B1+1.9),(_pu1,B1+1.9)),2.8,n=5)         # cyma-curve brace row (abstracted)
    # West side porch with its own gable, open on columns (was weak).
    _pv0,_pv1=CV-(B1-B0)*0.22,CV+(B1-B0)*0.22
    s.box(A0-2.1,A0,_pv0,_pv1,0,0.4,mat='trim')
    for _f in (0.08,0.5,0.92): s.column(A0-1.85,_pv0+(_pv1-_pv0)*_f,0.4,2.8,r=0.15)
    s.roof_gable(A0-2.1,A0,_pv0,_pv1,2.8,4.3,axis='u',over=0.35)
    W(((A0,B1),(A0,B0)),[0.5],1.0,0.15,2.3,'door')            # side door
    s.chimney(U0+Wd*0.32,CV,3.4,5.5,w=0.55)
    s.band(A0,A1,B0,B1,2.82,3.1,mat='trim',off=0.09)
    s.band(A0,A1,B0,B1,0.45,0.72,mat='trim',off=0.07)
    s.steps(((A1,B1),(A0,B1)),0.68,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1 m ridge 5.0 m from documented stories/photo proportions; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
