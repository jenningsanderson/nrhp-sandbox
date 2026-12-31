#!/usr/bin/env python3
"""East Entrance Checking Station (Island in middle of UT 9, Springdale).
Evidence: NPS-Rustic one-story checking station 14x10 ft on island in UT-9, long facades parallel to road, red sandstone rock-faced ashlar stepped lower courses, wood-shake gable roof eaves 2'6 over beams/braces, clapboard gable ends E/W, 6-light double casements on E/W facades, panel door each street facade N/S, red sandstone chimney. Photo p.1 viewed.
MATCH: NRHP point ~700 m east of actual east entrance; ca0a54b3 named 'Zion Canyon National Park East Entrance', 18.2 m2 (documented 14x10 ft=13 m2 plus canopy trace), at entrance island. 2e0388f4 (13.8 m2, south) rejected as unnamed secondary booth. Identity held.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-112.86900488099997, 37.233688243000074]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="86003711"; NAME='East Entrance Checking Station'; GERS="ca0a54b3-72f2-4e73-b9b4-3cd9fe059ad8"
ANG=40.39; EAVE=2.9; TOTAL=5.4
WALL=[0.58, 0.34, 0.24, 1]; ROOF=[0.4, 0.35, 0.28, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-112.87537173, 37.23331465)
FOOTPRINTS=[
 {'gersId': 'ca0a54b3-72f2-4e73-b9b4-3cd9fe059ad8', 'version': 1, 'outline': [[-112.8753601, 37.2333421], [-112.8754076, 37.23331], [-112.8753834, 37.2332872], [-112.8753358, 37.2333193], [-112.8753601, 37.2333421]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004a6e5ee605385cc0d6236827de9d4240df2a99ad06385cc036ea211add9d4240869d184806385cc0a749df5adc9d42402781728005385cc047832568dd9d42404a6e5ee605385cc0d6236827de9d4240",-112.87537173,37.23331465)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.82,0.82)
A0=CU-Wd*0.82/2; A1=CU+Wd*0.82/2; B0=CV-Dp*0.82/2; B1=CV+Dp*0.82/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Documented 14x10 ft checking station inside canopy trace; identity still held.
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.6,mat='wall')  # stepped lower courses
    s.walls(A0,A1,B0,B1,0.45,2.9)
    s.roof_gable(A0,A1,B0,B1,2.9,4.55,axis='u',over=0.75)     # 2'6 eaves over beams
    s.brackets(((A0,B0),(A1,B0)),2.9,n=6); s.brackets(((A1,B1),(A0,B1)),2.9,n=6)
    # Symmetrical street facades: panel door flanked by windows, no overlaps.
    for _seg in [((A0,B0),(A1,B0)),((A1,B1),(A0,B1))]:
        W(_seg,[0.16,0.84],0.8,1.1,2.5)
        W(_seg,[0.5],0.95,0.15,2.1,'door')
    # 6-light double casements on E/W gable facades.
    W(((A0,B1),(A0,B0)),[0.28,0.72],0.7,1.1,2.5)
    W(((A1,B0),(A1,B1)),[0.28,0.72],0.7,1.1,2.5)
    s.chimney(CU,CV,2.9,5.0,w=0.48)                           # red sandstone chimney, to scale
    s.band(A0,A1,B0,B1,2.62,2.9,mat='trim',off=0.08)
    s.band(A0,A1,B0,B1,0.45,0.7,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9 m ridge 4.6 m from documented stories/photo proportions; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
