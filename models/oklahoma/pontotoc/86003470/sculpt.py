#!/usr/bin/env python3
"""East Central State Normal School (86003470), East Central University campus, Ada.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). 1910 East Central State Normal School, now Science Hall: three-story T-shaped yellow pressed-brick Greek Revival, Carthage stone trim, 108x236ft, white stone pediment + two-tier portico with 6 unfluted Ionic columns, balcony/balustrade, 16 entry steps, arched keystone windows flanking balcony, diamond brickwork under third-story sills, grouped classroom windows. Photos 1-2 viewed (west front).
MATCH: Chosen 0fa06ec2 score38.9 dist1.1m area2225.9m2 named 'Science Hall' - nomination itself says Science Hall was originally East Central State Normal School; T footprint west bar + east stem modelled, extents 60.8x66.3m vs 108x236ft T-plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -23.7..-8.0m at 0deg, v -32.7..33.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003470"; NAME="East Central State Normal School"; GERS="0fa06ec2-d744-48d3-92d8-78d92d1964b5"
ANG=0; EAVE=12.5; TOTAL=15.5; U0=-23.7; U1=-8.0; V0=-32.7; V1=33.6
WALL=[0.78, 0.64, 0.42, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-96.66421772,34.77453958)
FOOTPRINTS=[
 {'gersId': '0fa06ec2-d744-48d3-92d8-78d92d1964b5', 'version': 2, 'outline': [[-96.664322, 34.7748337], [-96.6644064, 34.7748327], [-96.6644025, 34.7746172], [-96.6644289, 34.7746169], [-96.6644282, 34.774582], [-96.6644765, 34.7745814], [-96.6644749, 34.7744966], [-96.6644277, 34.7744971], [-96.664427, 34.7744584], [-96.6644016, 34.7744587], [-96.6643978, 34.7742458], [-96.664315, 34.7742468], [-96.6642998, 34.7742439], [-96.6642297, 34.7742439], [-96.664217, 34.7742515], [-96.6641498, 34.7742506], [-96.6641457, 34.7744482], [-96.6638664, 34.7744443], [-96.6638666, 34.7744335], [-96.6638161, 34.7744328], [-96.6638118, 34.7746431], [-96.6638652, 34.7746438], [-96.6638656, 34.7746245], [-96.6641487, 34.7746284], [-96.6641445, 34.7748327], [-96.6642169, 34.7748337], [-96.6642216, 34.7748436], [-96.6643222, 34.7748424], [-96.664322, 34.7748337]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000da006c40842a58c05aab2cc02d63414033d06ba2852a58c0892fc9b72d6341405c381092852a58c0a5750aa8266341401b01cb00862a58c0e63686a5266341409262dbfd852a58c0ff08c380256341407a1d71c8862a58c0828bba7b25634140d320bbc1862a58c07dee5fb4226341409e83c2fb852a58c065ac91b82263414015e5d2f8852a58c0660eee73216341403fda498e852a58c0244d72762163414033a2597e852a58c05e08837c1a63414081cf0f23842a58c02e84e6841a63414051ef4ee3832a58c052d0926c1a6341400ba249bd822a58c052d0926c1a6341409f1c0588822a58c081b053ac1a63414047a9296e812a58c046f4c6a41a634140dc51f75c812a58c019b95d1e21634140733a7fc97c2a58c06c89a6fd2063414008fa55ca7c2a58c0a2b60da320634140bb0386f67b2a58c090792e9d20634140bbec7ce47b2a58c039494e8127634140f6bc76c47c2a58c04b862d87276341401f3c24c67c2a58c0161747e526634140948b8c69812a58c0c246fe05276341405fd4ee57812a58c0892fc9b72d634140d5bc9987822a58c05aab2cc02d634140ff52509b822a58c0e8c138132e6341406fc04241842a58c0eec627092e634140da006c40842a58c05aab2cc02d634140",-96.66421772,34.77453958)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-8,37.1,-11,11,0,EAVE); s.box(U0,37.1,-11,11,EAVE,13.1,mat='roof'); s.box(U0,U1,V0,V1,EAVE,13.1,mat='roof')
    # Stage 2: openings/features
    F=((U0,V1),(U0,V0))
    for h0,h1 in ((1.4,3.8),(5.2,8.2),(9.4,11.8)):
        for t in (0.06,0.16,0.26,0.74,0.84,0.94): s.win(F,t,3.2,h0,h1,mat='roof')
    s.win(F,0.5,3.0,0.4,4.6,'door'); s.win(F,0.5,3.4,5.4,8.4)
    for seg in (((-8,11),(37.1,11)),((37.1,-11),(-8,-11))):
        for t in (0.12,0.3,0.5,0.7,0.88):
            for h0,h1 in ((1.4,3.8),(5.2,8.2),(9.4,11.8)): s.win(seg,t,2.6,h0,h1,mat='roof')
    # Stage 3: materials/refinement
    for v in (-6,-3.6,-1.2,1.2,3.6,6): s.column(U0-2.75,v,4.4,11.6,0.45,mat='trim')  # six Ionic columns
    s.box(U0-3.6,U0,-8.1,8.1,11.55,12.28,mat='trim'); s.pyramid(U0-2.05,0,2.45,8.35,12.28,15.05,mat='trim')  # entablature+pediment
    s.box(U0-2.6,U0,-7.6,7.6,4.0,4.4,mat='trim'); s.rail(((U0-2.5,-7.4),(U0-2.5,7.4)),4.4,5.2,n=13)
    s.band(U0,U1,V0,V1,11.9,12.5,mat='trim',off=0.14); s.steps(((U0,7),(U0,-7)),0.5,w=6.0,top=1.6,n=6)

    # Stage 5 fix (judge: two-tier portico/6 Ionic columns/pediment/balcony/
    # steps barely read; T wings blank): lower portico tier with piers,
    # enlarged columns/entablature/pediment, arched keystone windows
    # flanking the balcony, diamond brickwork under third-story sills,
    # denser grouped wing windows in dark glass, wing cornices, step cheeks.
    for v in (-6,-3.6,-1.2,1.2,3.6,6):
        s.column(U0-2.75,v,0.45,4.0,0.42,mat='trim')
        s.box(U0-3.2,U0-2.3,v-.45,v+.45,0,0.45,mat='trim')
    s.box(U0-3.55,U0,-8.0,8.0,3.95,4.45,mat='trim')
    for t in (0.38,0.62): s.win(F,t,2.05,5.0,8.65,'arch',mat='roof')
    for v in range(-28,29,4): s.box(U0-.16,U0,v-.3,v+.3,8.92,9.38,mat='trim')
    for seg in (((-8,11),(37.1,11)),((37.1,-11),(-8,-11))):
        for t in (0.21,0.4,0.6,0.79):
            for h0,h1 in ((1.4,3.8),(5.2,8.2),(9.4,11.8)): s.win(seg,t,2.15,h0,h1,mat='roof')
    s.box(-8,37.1,10.82,11.18,11.9,12.52,mat='trim'); s.box(-8,37.1,-11.18,-10.82,11.9,12.52,mat='trim')
    s.box(36.92,37.28,-11,11,11.9,12.52,mat='trim')
    for v in (-3.55,3.55): s.box(U0-3.3,U0,v-.28,v+.28,0,1.85,mat='trim')
    s.rail(((U0-3.35,-7.6),(U0-3.35,7.6)),4.45,5.3,n=17)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 15.5m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
