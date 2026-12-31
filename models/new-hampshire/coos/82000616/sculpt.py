#!/usr/bin/env python3
"""Garland Mill (82000616), Garland Rd., Lancaster, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). Garland Mill: rectangular wooden mill, nomination 84x51ft, effectively 1 story on long posts below enclosed portion for machinery/water outflow, vertical pine/spruce sheathing, low-pitched asphalt roll roof, north principal access 3 wide doors+random windows, east/west wide slip doors, south windows to Garland Brook, 18ft shed-roof west addition, high posts from fieldstone/concrete retaining wall north, south/west open below on concrete footings. South/spillway photo viewed (dam east).
MATCH: Top ac876c60 score62.8 dist27.2m area697.3 name-sim 1.00 'Garland Mill'; footprint 34.1x20.2m larger than 84x51ft nomination (roof/addition/ML extent) but identity exact-name. REJECT 1c466142 small 55.9m2 shed 19.1m. Confident identity, footprint oversize flagged. Anchor = footprint ring vertex-mean, never NRHP point [-71.48013972499996, 44.473404394000056].
Frame: u width 34.1m at 34deg, v depth 20.2m. Heights eave 5.4m/total 7.4m from nomination form/photo proportion (Overture height 4.4561309814453125 not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000616"; NAME="Garland Mill"; GERS="ac876c60-48a5-43ce-b6c0-9bdfb424758f"
ANG=34; EAVE=5.4; TOTAL=7.4; W=34.1; D=20.2
WALL=[0.56, 0.5, 0.42, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.25, 0.22, 0.18, 1]; TEXTURE="board"
ANCHOR=(-71.479716825,44.473205350)
FOOTPRINTS=[
 {'gersId': 'ac876c60-48a5-43ce-b6c0-9bdfb424758f', 'version': 2, 'outline': [[-71.4796114, 44.4733679], [-71.4799657, 44.4731933], [-71.4798223, 44.4730428], [-71.4794679, 44.4732174], [-71.4796114, 44.4733679]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007b7203f4b1de51c0f4bcc051973c4640e92c0ec2b7de51c0d9171a99913c46400e999768b5de51c0dccd9daa8c3c4640d67e219aafde51c0f7724463923c46407b7203f4b1de51c0f4bcc051973c4640",-71.479716825,44.473205350)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: shrunk from the oversize 34.1x20.2m footprint to
    # nomination size inside it: mill 84x51ft = 25.6x15.5m plus the
    # 18ft (5.5m) west shed addition as its own lower volume.
    # Main mill u -7.5..18.1, v -7.75..7.75; shed u -13..-7.5.
    s.walls(-7.5,18.1,-7.75,7.75,2.4,5.4)  # enclosed mill floor on posts
    s.roof_gable(-7.5,18.1,-7.75,7.75,5.4,7.4,axis='u',over=0.4)
    s.walls(-13.0,-7.5,-7.0,7.0,2.2,4.4)  # 18ft west shed addition
    s.roof_shed_u(-13.0,-7.5,-7.0,7.0,4.4,5.3,over=0.3)  # shed roof rising to mill
    for u in (-11,-6,-1,4,9,14,17.5):  # high posts, open below south
        s.column(u,-7.3,0,2.4,0.16,mat='accent'); s.column(u,7.3,0,2.4,0.16,mat='accent')
        s.box(u-0.5,u+0.5,-7.9,-7.0,0,0.35,mat='trim')  # concrete footings, south
    for u in (0,8,16):  # north principal access: 3 wide doors
        s.win(((-7.5,7.75),(18.1,7.75)),(u+7.5)/25.6,3.2,2.4,5.0,'door')
    for u in (-4,4,12):  # north windows between doors
        s.win(((-7.5,7.75),(18.1,7.75)),(u+7.5)/25.6,1.1,3.6,4.9,'rect')
    # Stage-6: south elevation was near-blank (4 small high windows).
    # Documented south windows to Garland Brook enlarged to a regular
    # five-bay row of tall multi-pane sash filling the enclosed floor,
    # with vertical board battens over the whole south face (skipping
    # the window openings) so the vertical pine/spruce sheathing reads.
    SOUTH_WIN=(-4.5,0.5,5.5,10.5,15.5)
    for u in SOUTH_WIN:
        s.win(((18.1,-7.75),(-7.5,-7.75)),(18.1-u)/25.6,1.6,2.9,5.0,'rect')
    for i in range(26):  # vertical battens, ~1m board rhythm, south
        u=-7.0+i*1.0
        if any(abs(u-w)<1.0 for w in SOUTH_WIN): continue
        s.box(u-0.07,u+0.07,-7.88,-7.74,2.4,5.4,mat='accent')
    for i in range(6):  # battens continue across the shed south face
        u=-12.5+i*1.0
        s.box(u-0.07,u+0.07,-7.13,-6.99,2.2,4.4,mat='accent')
    # machinery openness below: longitudinal girder + diagonal braces
    # between the south posts, dark recessed shaft housing behind them
    s.box(-7.5,18.1,-7.55,-7.15,2.05,2.4,mat='accent')  # south girder
    s.box(-6.0,16.0,-4.6,-3.4,0.7,2.1,mat='accent')     # machinery housing
    def P3(p,h):
        x,y=s.T(*p); return [x,h,-y]
    for u0,u1 in ((-6,-1),(-1,4),(4,9),(9,14),(14,17.5)):
        # diagonal brace strip in the u/z plane at the south post line
        s.B.g.quad('accent',P3((u0,-7.45),0.35),P3((u0+0.22,-7.45),0.35),
                   P3((u1,-7.45),2.3),P3((u1-0.22,-7.45),2.3))
    s.win(((18.1,-3.5),(18.1,3.5)),0.5,4.5,2.4,5.1,'door')  # east log slip door
    s.win(((-13.0,3.5),(-13.0,-3.5)),0.5,4.0,2.2,4.4,'door')  # west lumber door, shed end
    for t in (0.3,0.7):  # shed south windows, enlarged to match
        s.win(((-7.5,-7.0),(-13.0,-7.0)),t,1.2,2.8,4.15,'rect')
    s.box(-13.0,18.1,7.5,8.2,0,2.4,mat='accent')  # north retaining wall
    s.band(-7.5,18.1,-7.75,7.75,2.2,2.5,mat='accent',off=0.06)  # floor girder band
    s.band(-13.0,-7.5,-7.0,7.0,2.0,2.3,mat='accent',off=0.06)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.4m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
