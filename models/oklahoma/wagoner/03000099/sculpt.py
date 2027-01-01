#!/usr/bin/env python3
"""First Presbyterian Church of Coweta (03000099), 200 S Ave. B, Coweta.
Evidence: Text+photos: 1907-14 one-story Late Gothic Revival red brick church, steeply pitched cross-gabled asphalt roof broad eaves triangular knee braces, limestone foundation, prominent NE side tower pyramidal roof metal finial triangular vents corbeling false buttresses double windows, large Gothic tracery windows south/west, round window south, brick stringcourses. Photos viewed.
MATCH: point-in-footprint score 90 (Overture name Mission Bell, historic name). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 14.4x13.9m at centre (-0.0,0.0), front S, eave 5.4m total 11.0m.
Gaps: tower entrance doors simplified; restroom/sign noncontributing excluded. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000099"; NAME='First Presbyterian Church of Coweta'; GERS="cae6df4a-63e9-47e3-90d9-9b414b63e460"
ANG=0; EAVE=5.4; TOTAL=11.0; W=14.4; D=13.9; CU=-0.0; CV=0.0
WALL=[0.45, 0.26, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.652040,35.949727)
FOOTPRINTS=[{'gersId': 'cae6df4a-63e9-47e3-90d9-9b414b63e460', 'version': 2, 'outline': [[-95.6519606, 35.9497902], [-95.6521202, 35.9497898], [-95.6521197, 35.9496642], [-95.6519602, 35.9496646], [-95.6519606, 35.9497902]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f4d1f3b8b9e957c0d987abb992f94140e7035d56bce957c0858950b692f94140f3244454bce957c04c97b4988ef94140cb5246b7b9e957c09f950f9c8ef94140f4d1f3b8b9e957c0d987abb992f94140",-95.652040,35.949727)
T,_th=uv_transform(ANG)
F=((7.2, -6.95), (-7.2, -6.95)); Bk=((-7.2, 6.95), (7.2, 6.95)); Lf=((7.2, -6.95), (7.2, 6.95)); Rt=((-7.2, 6.95), (-7.2, -6.95))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-7.20,7.20,-6.95,6.95,0,5.4)
    s.roof_gable(-7.20,7.20,-6.95,6.95,5.4,8.6,axis='u',over=0.4)
    s.roof_gable(-4.32,4.32,-6.95,6.95,5.4,8.35,axis='v',over=0.35)  # cross gable
    s.box(3.80,7.20,3.55,6.95,0,7.8,mat='wall')  # bell/corner tower
    s.pyramid(5.50,5.25,1.95,1.95,7.8,11.0)
    for t in (0.08, 0.92): s.win(F,t,1.4,0.95,3.95,'gothic')
    for t in (0.08, 0.92): s.win(Bk,t,1.4,0.95,3.95,'gothic')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.4,0.95,3.95,'gothic'); s.win(Rt,t,1.4,0.95,3.95,'gothic')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((3.80,3.55),(7.20,3.55)),0.5,1.87,6.10,7.55,'gothic')  # belfry louver
    s.column(5.50,5.25,10.80,11.70,0.05,mat='accent')  # finial
    s.win(((7.2, -6.95), (-7.2, -6.95)),0.5,1.1,5.65,6.75,'disc')  # round gable window
    s.band(-7.20,7.20,-6.95,6.95,0,0.90,mat='accent',off=0.09)  # raised stone basement
    s.box(-0.07,0.07,6.93,7.07,9.50,10.60,mat='trim')  # cross
    s.box(-0.38,0.38,6.93,7.07,10.12,10.28,mat='trim')
    s.band(-7.20,7.20,-6.95,6.95,2.20,2.52,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 11.0m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
