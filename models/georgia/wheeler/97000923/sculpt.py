#!/usr/bin/env python3
"""Glenwood High School (97000923), 505 3rd Ave., Glenwood.
Evidence: Glenwood High School: 1920 one-story brick Colonial Revival, hipped roof, three-part central block+wings, slightly projecting entrance Spanish Colonial Revival parapet, triangular wood pediment/brick pilasters over arched entrance double doors decorative transom, paired 12/6 windows either side, wings ribbon five 12/6 each, projecting gable ends, side/rear ribbon five 9/9, exposed rafter tails; 1930/33 two-story rear addition (T plan) three bays ribbon five 9/6 sides, rear recessed arched entrance wood pediment/central gable paired 9/6. Photo 1 viewed. 1951 auditorium separate, not modelled.
MATCH: score58.8 dist11.2m polygon-overlap1.00 margin28.8 area1591.7m2 T-plan footprint matches main+addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -8deg, footprint u -33.1..16.3m v -39.1..27.5m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97000923"; NAME='Glenwood High School'; GERS="eb7daeff-d7da-4e2f-ac0f-9fc28388fd87"
ANG=-8; EAVE=4.4; TOTAL=9.9; W=49.4; D=66.6
U0=-33.09; U1=16.30; V0=-39.09; V1=27.49
WALL=[0.5, 0.29, 0.21, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-82.67600683,32.17855973)
FOOTPRINTS=[
 {'gersId': 'eb7daeff-d7da-4e2f-ac0f-9fc28388fd87', 'version': 4, 'outline': [[-82.6761472, 32.178569], [-82.6760859, 32.1782121], [-82.6759035, 32.1782345], [-82.6759499, 32.1785047], [-82.6759761, 32.1785015], [-82.6759923, 32.1785959], [-82.6758227, 32.1786167], [-82.6758371, 32.1787002], [-82.6758595, 32.1786974], [-82.6758763, 32.1787952], [-82.6763319, 32.1787393], [-82.6762995, 32.1785503], [-82.6761472, 32.178569]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000cd2e7fe45ab54c02b8a5759db1640405a72cbfd44ab54c031a072a7cf16404020f0c00042ab54c06c425a63d0164040028f5ec342ab54c05557f43dd91640402b98423143ab54c0bb641c23d91640404336357543ab54c08fd9fe3adc1640403e99daad40ab54c07d827ae9dc1640401a7b40ea40ab54c0f364eda5df164040384c344841ab54c0ab70708edf1640400e29ab8e41ab54c04557d8c2e216404075ef970549ab54c04501ecede016404046b3b27d48ab54c0729879bcda1640400cd2e7fe45ab54c02b8a5759db164040",-82.67600683,32.17855973)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: 1920 main+wings, entrance projection, two-story rear addition
    s.walls(-27,15,-4,16,0,4.4); s.roof_hip(-27,15,-4,16,4.4,7.0,7.5,over=0.55)
    s.walls(-27,-18,-4,16,0,4.6); s.roof_gable(-27,-18,-4,16,4.6,6.8,axis='v',over=0.4)
    s.walls(6,15,-4,16,0,4.6); s.roof_gable(6,15,-4,16,4.6,6.8,axis='v',over=0.4)
    s.walls(6,13,16,24,0,5.0); s.box(5.7,13.3,16,24.4,5.0,5.9,mat='wall'); s.box(7.5,11.5,23.8,24.7,5.9,6.7,mat='wall')
    s.walls(-1,13,-38,-4,0,7.8); s.roof_hip(-1,13,-38,-4,7.8,9.9,4.5,over=0.5)
    s.walls(2,9,-9,-2,0,4.2); s.roof_gable(2,9,-9,-2,4.2,5.8,axis='v',over=0.35)
    # Stage 2: ribbons of windows
    F=((-27,16),(15,16))
    for t in (0.06,0.11,0.16,0.21,0.26,0.58,0.63,0.68,0.73,0.78): s.win(F,t,1.15,1.1,3.7)
    Ef=((6,24),(13,24)); s.win(Ef,0.5,1.9,0.3,3.6,'arch')
    for seg in (((-27,16),(-27,-4)),((15,-4),(15,16))):
        for t in (0.15,0.3,0.45,0.6,0.75): s.win(seg,t,1.15,1.1,3.7)
    for seg in (((-1,-4),(-1,-38)),((13,-38),(13,-4))):
        for t in (0.14,0.24,0.34,0.52,0.62,0.72,0.86):
            s.win(seg,t,1.1,1.0,3.3); s.win(seg,t,1.1,4.2,6.5)
    Rb=((13,-38),(-1,-38)); s.win(Rb,0.5,1.7,0.3,3.4,'arch')
    for t in (0.18,0.82): s.win(Rb,t,1.5,1.1,3.4); s.win(Rb,t,1.5,4.3,6.5)
    # Stage 3: parapet/pilasters/rafter tails
    s.band(-27,15,-4,16,4.05,4.4,mat='trim',off=0.09); s.brackets(F,4.35,n=24)
    for u in (6.4,12.6): s.box(u-0.35,u+0.35,23.8,24.5,0,5.9,mat='wall')
    s.roof_gable(7,12,22.5,24.8,4.9,5.9,axis='v',over=0.15)
    s.steps(Ef,0.5,w=3.2,top=0.35,n=2); s.steps(Rb,0.5,w=3.0,top=0.35,n=2)
    # Stage 5 fix: ribbon windows as continuous glazed bands + Spanish Colonial entrance parapet/pediment
    for (a,b) in ((-26.5,-17.5),(5.5,14.5)):  # wing ribbons, five 12/6 each
        s.box(a,b,15.96,16.04,0.8,4.0,mat='trim')
        for i in range(5): s.win(F,(a+1.1+i*1.95+27)/42,1.45,0.95,3.85)
    for seg in (((-27,16),(-27,-4)),((15,-4),(15,16))):  # side ribbons five 9/9
        for t in (0.15,0.3,0.45,0.6,0.75): s.win(seg,t,1.45,0.95,3.85)
    for (u,vv) in ((-1.02,-21),(13.02,-21)): s.box(u-0.04,u+0.04,-37,-5,0.75,3.6,mat='trim'); s.box(u-0.12,u+0.12,-37,-5,3.95,6.8,mat='trim')
    for seg in (((-1,-4),(-1,-38)),((13,-38),(13,-4))):  # addition ribbons five 9/6 per bay row
        for t in (0.14,0.24,0.34,0.52,0.62,0.72,0.86):
            s.win(seg,t,1.4,0.9,3.45); s.win(seg,t,1.4,4.1,6.7)
    s.box(5.6,13.4,16,24.5,5.9,6.55,mat='wall')  # raised entrance parapet
    s.roof_gable(6.6,12.4,23.4,25.0,6.4,7.7,axis='v',over=0.12,mat='trim',gable='trim')  # triangular pediment
    for u in (6.4,12.6): s.box(u-0.45,u+0.45,23.7,24.6,0,6.55,mat='wall')  # brick pilasters
    s.win(Ef,0.5,2.5,0.25,3.9,'arch'); s.win(Ef,0.5,2.0,0.25,3.4,'door')  # arched double doors + transom arch
    for t in (0.14,0.86): s.win(Ef,t,1.5,0.95,3.85)  # paired windows flanking entrance
    s.brackets(F,4.4,n=30)  # exposed rafter tails
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 9.2m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
