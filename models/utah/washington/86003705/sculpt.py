#!/usr/bin/env python3
"""Grotto Camping Ground North Comfort Station (Grotto Picnic Area near Grotto Residence E of Scenic Dr., Springdale).
Evidence: NPS-Rustic one-story 13x26 ft, large red sandstone blocks stepped lower courses, asphalt gable roof exposed purlins/rafter tails 2 ft eaves, flushboard gable faces, 5 casements in row each long elevation near eaves, panelled doors with projecting wood screens at 2 entrances. Photo p.1 viewed.
MATCH: NRHP point offset; 96d67335 (39.6 m2) is north of Grotto Residence (north comfort station position), documented 13x26 ft (31 m2). Identity held.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-112.94326750399995, 37.25926043000004]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="86003705"; NAME='Grotto Camping Ground North Comfort Station'; GERS="96d67335-c257-491a-9494-cf000e216f8d"
ANG=57.15; EAVE=2.7; TOTAL=4.2
WALL=[0.58, 0.34, 0.24, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-112.94950832, 37.25901165)
FOOTPRINTS=[
 {'gersId': '96d67335-c257-491a-9494-cf000e216f8d', 'version': 1, 'outline': [[-112.9495573, 37.2590017], [-112.9494997, 37.258972], [-112.9494593, 37.2590216], [-112.949517, 37.2590513], [-112.9495573, 37.2590017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000654bfb8bc53c5cc0e08dbbf726a14240f5c3639ac43c5cc0344a97fe25a142408498f0f0c33c5cc0927aaa9e27a14240bf7ff3e2c43c5cc03fbece9728a14240654bfb8bc53c5cc0e08dbbf726a14240",-112.94950832,37.25901165)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.85,0.75)
A0=CU-Wd*0.85/2; A1=CU+Wd*0.85/2; B0=CV-Dp*0.75/2; B1=CV+Dp*0.75/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Documented 13x26 ft block inside trace (long axis = u); stepped stone base.
    a0,a1,b0,b1=CU-3.4,CU+3.4,CV-1.85,CV+1.85
    s.box(a0-0.2,a1+0.2,b0-0.2,b1+0.2,0,0.65,mat='wall')
    s.walls(a0,a1,b0,b1,0.45,2.7)
    s.roof_gable(a0,a1,b0,b1,2.7,4.0,axis='u',over=0.6)     # 2 ft eaves, rafter tails
    s.brackets(((a0,b0),(a1,b0)),2.7,n=9); s.brackets(((a1,b1),(a0,b1)),2.7,n=9)
    # Signature: five casements in a row on EACH long elevation near eaves (was blank walls).
    for _seg in [((a0,b0),(a1,b0)),((a1,b1),(a0,b1))]:
        W(_seg,[0.1,0.3,0.5,0.7,0.9],0.65,1.95,2.55)
    # Panelled doors at gable ends with projecting wood screens in front of each.
    W(((a0,b1),(a0,b0)),[0.5],1.0,0.1,1.9,'door')
    W(((a1,b0),(a1,b1)),[0.5],1.0,0.1,1.9,'door')
    s.box(a0-0.8,a0-0.65,CV-0.95,CV+0.95,0,2.1,mat='trim')  # entrance screen
    s.box(a1+0.65,a1+0.8,CV-0.95,CV+0.95,0,2.1,mat='trim')
    for _u0,_u1 in [(a0-0.8,a0),(a1,a1+0.8)]:               # screen side returns to wall
        s.box(_u0,_u1,CV-0.95,CV-0.82,0,2.1,mat='trim')
        s.box(_u0,_u1,CV+0.82,CV+0.95,0,2.1,mat='trim')
    for _u in (a0,a1):                                      # flushboard gable battens
        for _f in (0.3,0.5,0.7):
            _v=b0+(b1-b0)*_f; s.box(_u-0.05,_u+0.05,_v-0.06,_v+0.06,2.7,3.3,mat='trim')
    s.band(a0,a1,b0,b1,2.42,2.7,mat='trim',off=0.08)
    s.band(a0,a1,b0,b1,0.45,0.7,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.7 m ridge 4.2 m from documented stories/photo proportions; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
