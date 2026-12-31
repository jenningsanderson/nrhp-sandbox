#!/usr/bin/env python3
"""Snowflake Stake Academy Building (80000770), Ballard and Hulet Aves., Snowflake.
Evidence: 3.5-story random-ashlar rusticated sandstone academy 45x60ft, low hip roof bellcast eaves, central gabled dormer east slope, east front entry at 2nd level via portico (stone piers+Ionic columns, entablature, steps), round-arch windows flanking entry, 3-bay rectangular 3rd-level windows, N/S 3 windows/level, rear chimney + 1-story shed addition. Photo east viewed.
MATCH: Nearest candidate rejected: 186m2 h3.5 one-story. Chosen 2nd score24.8 dist15.2m area438.2 h10.1, depth19.7m fits 60ft, height fits 3.5 stories; width22.3m oversize/merged west, main 45ft block modelled as subset, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.3m at 0deg, v depth 19.7m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="80000770"; NAME="Snowflake Stake Academy Building"; GERS="c0d9ca49-8750-47ac-a08c-b7bd75da1318"
ANG=0; EAVE=10.2; TOTAL=12.6; W=22.3; D=19.7
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-110.0828085,34.5072628)
FOOTPRINTS=[{'gersId': 'c0d9ca49-8750-47ac-a08c-b7bd75da1318', 'version': 2, 'outline': [[-110.0826871, 34.5073518], [-110.0829299, 34.5073518], [-110.0829299, 34.5071738], [-110.0826871, 34.5071738], [-110.0826871, 34.5073518]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004593d5be4a855bc08b485ee7f0404140131736b94e855bc08b485ee7f0404140131736b94e855bc0ab313212eb4041404593d5be4a855bc0ab313212eb4041404593d5be4a855bc08b485ee7f0404140",-110.0828085,34.5072628)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: portico and central dormer scaled up to photo proportions,
    # fenestration completed (ground level + 3 windows/level on N/S).
    s.walls(-7.5,10.8,-6.85,6.85,0,EAVE)
    s.roof_hip(-7.5,10.8,-6.85,6.85,EAVE,TOTAL,5.0,over=0.55)
    s.walls(-11,-7.5,-6,6,0,3.4)
    s.roof_shed_u(-11,-7.5,-6,6,3.8,3.3)
    east=((10.8,-6.85),(10.8,6.85))
    s.win(east,0.5,1.7,3.2,6.0,'door')
    for t in (0.2,0.8):
        s.win(east,t,1.2,0.8,2.7,'arch'); s.win(east,t,1.2,3.6,6.2,'arch')
    for t in (0.2,0.5,0.8): s.win(east,t,1.3,7.4,9.8)
    for seg in (((-7.5,6.85),(10.8,6.85)),((10.8,-6.85),(-7.5,-6.85))):
     for t in (0.2,0.5,0.8):
        s.win(seg,t,1.15,0.8,2.7); s.win(seg,t,1.15,3.8,6.4); s.win(seg,t,1.15,7.4,9.8)
    for t in (0.2,0.8): s.win(((-7.5,6.85),(-7.5,-6.85)),t,1.1,3.8,6.4)
    # Ionic portico at photo scale: stone piers, 4 columns, deep entablature
    s.box(10.8,13.9,-3.3,3.3,6.35,6.95,mat='trim')
    s.box(10.8,13.9,-3.3,3.3,2.75,3.05,mat='trim')
    for v in (-2.85,-0.95,0.95,2.85):
        s.column(13.5,v,3.05,6.35,0.3)
        s.box(13.05,13.95,v-0.45,v+0.45,0,2.75,mat='wall')  # stone pier
    s.steps(east,0.5,w=4.4,top=2.75,n=6)
    s.dormer(10.35,0,'E',9.95,w=2.6,h=2.0,depth=2.0)  # central gabled dormer
    s.chimney(-7.2,0,9.8,12.4,1.0)
    s.band(-7.5,10.8,-6.85,6.85,9.8,10.2,mat='trim',off=0.22)  # bellcast eave
    s.band(-7.5,10.8,-6.85,6.85,6.7,6.95,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 12.6m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
