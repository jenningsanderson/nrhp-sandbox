#!/usr/bin/env python3
"""Goffstown High School (97001524), 12 Reed St., Goffstown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1925+1948 Collegiate Gothic 3-story flat-roof brick school, roughly U-plan narrow courtyard north, west 1925 section, wider east 1948 auditorium/gym/classrooms, stone foundation/water table/cornice/string courses/sills/lintels, brick parapet, paired 6/2 sash original, 6/6 lower, 12/12+15/15 addition; west elevation central stepped parapet panel 'Goffstown High School', windowless end decorative brick panels, central 6 paired openings/floor, basement 6x 6/6; entrances N/S ends west section Tudor-arch stone surrounds; south 1948 triple portal, 12/12 center above, 15/15 gym windows east.
MATCH: confident: point-in-footprint, score 90, U-plan outline matches nomination. GERS 8f38e2f8-0a21-4513-8c76-11944a33f0c5 v1 score 90.0 dist 0.0m area 1385.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="97001524"; NAME="Goffstown High School"; GERS="8f38e2f8-0a21-4513-8c76-11944a33f0c5"
ANG=0; EAVE=11.6; TOTAL=12.7
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-71.597886663,43.019453267)
FOOTPRINTS=[
 {'gersId': '8f38e2f8-0a21-4513-8c76-11944a33f0c5', 'version': 1, 'outline': [[-71.5976094, 43.0196901], [-71.5978511, 43.0196905], [-71.5978459, 43.0194645], [-71.5979429, 43.0194648], [-71.5979496, 43.0196479], [-71.5979942, 43.0196478], [-71.5979942, 43.0196443], [-71.5981058, 43.0196448], [-71.5981045, 43.019577], [-71.5980869, 43.0195769], [-71.5980838, 43.0194061], [-71.5981002, 43.0194064], [-71.5980982, 43.0193335], [-71.5979863, 43.0193343], [-71.5979861, 43.0193312], [-71.5979422, 43.0193324], [-71.5979424, 43.0193101], [-71.5977903, 43.0193145], [-71.5977899, 43.0193022], [-71.5976604, 43.0193051], [-71.5976596, 43.0193172], [-71.5975759, 43.0193184], [-71.5975765, 43.0194093], [-71.5976036, 43.0194091], [-71.5976094, 43.0196901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000000f327f3b3fe651c009c78734858245402b98423143e651c05dc5e237858245400d23731b43e651c06c770fd07d82454007184cb244e651c02bb693d27d824540012a66ce44e651c0b1f787d283824540a70c778945e651c01c38b1d183824540a70c778945e651c0c30655b48382454011a38c5d47e651c0abc486b883824540cac5185847e651c07c60c77f81824540a0ea460e47e651c0e7a0f07e818245401d51460147e651c0e46b2ae67b824540caae0f4647e651c0a3aaaee87b824540f932ac3d47e651c0ce1b278579824540307d546845e651c07418dd8b798245409bbd7d6745e651c06fe5db71798245407e795caf44e651c069e0ec7b79824540123933b044e651c0c2fddbc0788245406d173f3242e651c057ebc4e5788245404398913042e651c0d4de967e788245405007681140e651c0b092ea9678824540fd080d0e40e651c00a206bfc788245402dd8fcae3ee651c0041b7c0679824540ec1681b13ee651c07f5e02017c824540337e2b233fe651c055df54ff7b8245400f327f3b3fe651c009c7873485824540",-71.597886663,43.019453267)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: sections re-cut to the stepped footprint outline (union
    # ~1,390 m2 vs 1,385 m2 footprint, was ~9% over) -- west 1925 block,
    # south connecting base, east 1948 block stepped at the SE, courtyard
    # notch left open to the north between u=-5.4 and u=3.4.
    s.walls(-17.4,-5.4,-13.0,21.2,0,11.6)   # 1925 west section
    s.walls(-5.4,8.0,-15.5,1.1,0,11.6)      # south connecting base
    s.walls(3.4,22.8,-4.9,26.0,0,11.6)      # 1948 east section, north part
    s.walls(8.0,18.5,-16.4,-4.9,0,11.6)     # 1948 east, south part (deepest face)
    s.walls(18.5,25.2,-14.9,-4.9,0,11.6)    # SE gym step (shallower south face)
    for r in ((-17.65,-5.15,-13.25,21.45),(-5.65,8.25,-15.75,1.35),
              (3.15,23.05,-5.15,26.25),(7.75,18.75,-16.65,-4.65),
              (18.25,25.45,-15.15,-4.65)):
        s.box(r[0],r[1],r[2],r[3],11.6,12.05,mat='wall')  # flat roof/parapet caps

    # West elevation: central 6 PAIRED openings per floor (stage 5: pairs,
    # not singles), basement 6x 6/6, windowless decorative end panels
    Wf=((-17.4,-13.0),(-17.4,21.2))
    for vc in (-3.5,-0.5,2.5,5.5,8.5,11.5):
        for dv in (-0.62,0.62):
            t=(vc+dv+13.0)/34.2
            s.win(Wf,t,0.85,3.4,6.2); s.win(Wf,t,0.85,7.4,10.6)
        s.win(Wf,(vc+13.0)/34.2,1.0,0.7,2.5)
    # South windows re-placed on each actual stepped wall plane (stage 5)
    WS=((-17.4,-13.0),(-5.4,-13.0))       # west block south face
    for u in (-15.5,-13.0,-9.5,-7.0):
        t=(u+17.4)/12.0; s.win(WS,t,1.3,3.4,6.2); s.win(WS,t,1.3,7.4,10.6)
    CS=((-5.4,-15.5),(8.0,-15.5))         # connecting base south face
    for u in (-3.0,0.5,4.0,6.8):
        t=(u+5.4)/13.4; s.win(CS,t,1.4,3.4,6.2); s.win(CS,t,1.4,7.4,10.6)
    ES=((8.0,-16.4),(18.5,-16.4))         # east block deepest south face
    for u in (9.8,16.7):
        t=(u-8.0)/10.5; s.win(ES,t,1.45,3.4,6.2); s.win(ES,t,1.45,7.4,10.6)
    s.win(ES,(13.2-8.0)/10.5,1.9,6.9,10.7)  # 12/12 centre above portal
    s.win(ES,(13.2-8.0)/10.5,3.6,0.1,3.15,'door')  # 1948 triple portal
    for u in (11.0,15.4): s.column(u,-16.75,0,3.15,0.16)  # portal colonnettes
    GS=((18.5,-14.9),(25.2,-14.9))        # SE gym south face (stepped back)
    for u in (20.2,23.6):
        t=(u-18.5)/6.7; s.win(GS,t,1.9,6.8,10.8); s.win(GS,t,1.5,2.2,5.4)
    # East faces: gym tall windows on both stepped east planes
    GE=((25.2,-14.9),(25.2,-4.9))
    for t in (0.3,0.7): s.win(GE,t,1.9,6.8,10.8); s.win(GE,t,1.5,2.2,5.4)
    EE=((22.8,-4.9),(22.8,26.0))
    for t in (0.18,0.38,0.58,0.78,0.93):
        s.win(EE,t,1.7,6.8,10.8); s.win(EE,t,1.4,2.6,5.6)
    Nf=((3.4,26.0),(22.8,26.0))
    for t in (0.22,0.42,0.62,0.82):
        s.win(Nf,t,1.4,3.6,6.2); s.win(Nf,t,1.4,7.6,10.4)
    # Courtyard faces (inner U walls)
    for seg in (((-5.4,1.1),(-5.4,21.2)),((3.4,26.0),(3.4,1.1))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.25,3.6,6.2); s.win(seg,t,1.25,7.6,10.4)
    # Tudor-arch entrances at N/S ends of the west section
    s.win(WS,0.5,1.7,0.1,3.1,'gothic')
    s.win(((-5.4,21.2),(-17.4,21.2)),0.5,1.7,0.1,3.1,'gothic')

    for r in ((-17.4,-5.4,-13.0,21.2),(-5.4,8.0,-15.5,1.1),
              (3.4,22.8,-4.9,26.0),(8.0,18.5,-16.4,-4.9),(18.5,25.2,-14.9,-4.9)):
        s.band(r[0],r[1],r[2],r[3],10.9,11.6,mat='trim',off=0.13)  # cornice
        s.band(r[0],r[1],r[2],r[3],2.75,3.05,mat='trim',off=0.09)  # water table/string course
        s.band(r[0],r[1],r[2],r[3],0,0.75,mat='accent',off=0.06)
    s.box(-17.85,-17.35,-3,11,11.6,12.7,mat='wall')  # stepped parapet, west elevation
    s.box(-17.92,-17.4,1.2,6.8,9.7,10.9,mat='trim')  # name panel (lettering not modeled)
    for v in (-10.0,18.0):
        s.box(-17.65,-17.3,v-2.2,v+2.2,3.2,10.7,mat='accent')  # decorative end panels
    s.steps(ES,(13.2-8.0)/10.5,w=4.2,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.6/total 12.7m stepped parapet: 3-story school photo proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
