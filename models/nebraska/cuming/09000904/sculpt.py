#!/usr/bin/env python3
"""West Point City Auditorium (09000904), 237 N. Main St., West Point, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. 1911 two-and-half-story Commercial/Tudor Revival auditorium, approx 120x60 ft, east Main St facade 3 bays, dark pressed brick, light-brick pilasters with white stone capitals, pediment parapet with stone diamond+corbelling, castellated side parapets, glass-block balcony infill, chrome marquee, gable main section raised-ridge metal roof, 4-bay sides arched openings, rear fly-loft tower metal-clad approx 40 ft, brick chimney. Photos 1,3,4 in Text PDF viewed (Photos PDF not digitized).
MATCH: Chosen c496c7cf score107.6 point-in dist0 area628.5 bbox32.0x20.4m name 'West Point Community Theatre'; nomination 120x60ft (36.6x18.3m), ML footprint somewhat short/wide, identity confident. Anchor = footprint ring vertex-mean, never NRHP point [-96.71244252399998, 41.841862105000075].
Frame: u east width 32.0m, v north depth 20.4m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000904"; NAME='West Point City Auditorium'; GERS="c496c7cf-194c-4503-b558-3b90c04f5bf9"
ANG=0; EAVE=9.5; TOTAL=15.2; W=32.0; D=20.4
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.62, 0.63, 0.62, 1]; ACCENT=[0.84, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-96.71247417,41.84188472)
FOOTPRINTS=[
 {'gersId': 'c496c7cf-194c-4503-b558-3b90c04f5bf9', 'version': 2, 'outline': [[-96.7122815, 41.8419714], [-96.7126622, 41.8419769], [-96.7126669, 41.8417981], [-96.7122861, 41.8417925], [-96.7122815, 41.8419714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef022505962d58c06b9505b8c5eb44401b86ea419c2d58c065be28e6c5eb4440451ca1559c2d58c0dfaa460ac0eb44404e397018962d58c050c24cdbbfeb4440ef022505962d58c06b9505b8c5eb4440",-96.71247417,41.84188472)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,9.0)
    s.walls(10.0,W2,-D2,D2,9.0,10.8,sides='NES')  # facade false-front section
    s.roof_gable(-W2,10.6,-D2,D2,9.0,11.9,axis='u',over=0.3)
    # fly-loft tower (Section 7: ~40 ft, metal-clad, west wall flush with rear
    # wall, rises well above the 11.9 m ridge in Photo 4); stage-5 raise/widen
    s.box(-W2,-8.2,-7.6,7.6,9.0,15.0,mat='roof')
    s.box(-W2-0.18,-8.02,-7.85,7.85,15.0,TOTAL,mat='trim')
    for _v in (-5.7,-3.8,-1.9,0.0,1.9,3.8,5.7):  # metal sheeting seams, west face
        s.box(-W2-0.07,-W2+0.02,_v-0.045,_v+0.045,9.2,14.9,mat='trim')

    E=((W2,D2),(W2,-D2)); N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); Wf=((-W2,-D2),(-W2,D2))
    for c in (0.17,0.83):
        for dt in (-0.055,0,0.055):
            s.win(E,c+dt,0.95,1.6,4.2); s.win(E,c+dt,0.95,5.6,8.2)
            s.win(E,c+dt,0.8,0.3,1.2)
    s.win(E,0.5,4.6,5.4,8.3)  # glass-block balcony infill
    s.win(E,0.5,3.4,0.25,3.4,'door')
    for t in (0.22,0.42,0.62,0.82):
        s.win(N,t,1.15,2.0,5.6,'arch'); s.win(S,t,1.15,2.0,5.6,'arch')
        s.win(N,t,0.85,0.35,1.35); s.win(S,t,0.85,0.35,1.35)
    s.win(N,0.93,1.0,5.4,8.0); s.win(S,0.93,1.0,5.4,8.0)
    s.win(Wf,0.5,2.2,2.2,5.4,'arch')

    for v in (-4.3,4.3):
        s.box(W2-0.05,W2+0.42,v-0.55,v+0.55,0,10.9,mat='accent')  # pilasters
        s.box(W2-0.05,W2+0.5,v-0.7,v+0.7,9.9,10.55,mat='trim')  # stone capitals
    s.box(W2-0.4,W2+0.25,-4.3,4.3,10.8,11.85,mat='wall')  # pediment parapet block
    s.box(W2-0.4,W2+0.25,-2.2,2.2,11.85,12.35,mat='wall')
    # stone diamond in the pediment parapet (true diamond, stage-5)
    s.B.poly(s.T(*E[0]),s.T(*E[1]),0.5,1.05,
             [(0,11.95),(0.5,11.38),(0,10.81),(-0.5,11.38)],'trim',0.07)
    for v in (-8.6,-6.9,6.9,8.6):
        s.box(W2-0.4,W2+0.22,v-0.65,v+0.65,10.8,11.45,mat='wall')  # castellations
    s.band(10.0,W2,-D2,D2,10.35,10.62,mat='trim',off=0.09)
    s.box(W2,W2+2.6,-3.8,3.8,3.6,4.05,mat='trim')  # chrome marquee canopy
    s.box(W2+1.85,W2+2.55,-3.2,3.2,4.05,5.0,mat='accent')  # marquee sign block, lettering not modelled
    for u in (-9.0,-2.0,5.0):
        s.box(u-0.35,u+0.35,D2-0.05,D2+0.3,0,9.0,mat='wall')
        s.box(u-0.35,u+0.35,-D2-0.3,-D2+0.05,0,9.0,mat='wall')
    s.box(-W2-0.25,-W2+0.55,4.6,5.6,0,12.9,mat='wall')  # rear chimney strip
    s.steps(E,0.5,w=4.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 15.2m incl. fly-loft tower from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
