#!/usr/bin/env python3
"""Bristol Town Hall (15000668), 45 Summer St., Bristol.
Evidence: 1849 Greek Revival 1.5-story timber town hall: main block 45x74 ft, 3x5 bays, pedimented front gable, recessed entrance porch 14x5 ft with double doors, paired narrow 1/1 flanking, two 2/2 gable windows, east five 6/6, steep standing-seam metal roof, boxed cornices, paneled corner/porch pilasters, entablature, 3 slender brick chimneys, 2 ridge ventilators; west shed-roof wing 12 ft wide, six 6/6 on west, front door, brick vault at rear with flat concrete roof. Text + floor plan viewed; Photos PDF placeholder only.
MATCH: Confident: 54bbeebf score 110.0, point-in-footprint, 476.9 m2, OSM name 'Old Town Hall'; outline = main+wing+vault.
Anchor = footprint ring vertex-mean (-71.7355532, 43.592385449999995), never NRHP point [-71.73548160999997, 43.592361450000055].
Frame: u at 31 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000668"; NAME="Bristol Town Hall"; GERS="54bbeebf-3623-4f07-a812-8f5088704dea"
ANG=31; EAVE=5.6; TOTAL=10.2
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7355532, 43.592385449999995)
FOOTPRINTS=[
 {'gersId': '54bbeebf-3623-4f07-a812-8f5088704dea', 'version': 2, 'outline': [[-71.7355759, 43.5923324], [-71.7355394, 43.5922884], [-71.7353537, 43.5923693], [-71.7355055, 43.5925523], [-71.73573, 43.5924547], [-71.7356147, 43.5923156], [-71.7355759, 43.5923324]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000738ef0ac13ef51c03b2e4f8cd1cb4540d8fad81313ef51c06ce6351bd0cb4540871ff70810ef51c0c453d9c1d2cb4540cd21a98512ef51c0b5d5f6c0d8cb4540e92b483316ef51c0456e3c8ed5cb45403dbdad4f14ef51c08f7461ffd0cb4540738ef0ac13ef51c03b2e4f8cd1cb4540",-71.7355532,43.592385449999995)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-0.8,12.9,-9.8,13.9,0,5.6)  # main block 13.7 m wide, front -v (Summer St)
    s.roof_gable(-0.8,12.9,-9.8,13.9,5.6,10.2,axis='v',over=0.35)
    s.walls(-4.6,-0.8,-9.8,9.0,0,3.6)  # west shed-roof wing
    s.roof_shed_u(-4.6,-0.8,-9.8,9.0,3.1,4.9,over=0.25)
    s.walls(-8.3,-0.8,9.0,13.9,0,4.0,mat='accent')  # brick vault, rear of wing
    s.box(-8.45,-0.65,8.85,14.05,4.0,4.25,mat='trim')  # flat concrete vault roof
    s.chimney(0.2,-6.0,7.0,10.0,w=0.65); s.chimney(3.0,13.6,5.6,9.2,w=0.65); s.chimney(9.0,13.6,5.6,9.2,w=0.65)

    F=((-0.8,-9.8),(12.9,-9.8)); E=((12.9,-9.8),(12.9,13.9)); Bk=((12.9,13.9),(-0.8,13.9))
    s.win(F,(6.05+0.8)/13.7,1.9,0.35,3.4,'door')  # recessed porch double doors (porch modelled stage 3)
    for u in (1.6,10.5):
        s.win(F,(u-0.55+0.8)/13.7,0.75,1.2,3.6); s.win(F,(u+0.55+0.8)/13.7,0.75,1.2,3.6)
    for u in (4.6,7.5): s.win(F,(u+0.8)/13.7,1.0,6.2,8.0)  # gable 2/2
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(E,t,1.15,1.2,3.7)  # east five 6/6
    W=((-4.6,9.0),(-4.6,-9.8))
    for t in (0.12,0.28,0.44,0.6,0.76,0.92): s.win(W,t,1.1,1.1,3.0)  # wing west six 6/6
    s.win(((-4.6,-9.8),(-0.8,-9.8)),0.5,1.1,0.5,2.9,'door')  # wing front door, no stairs
    for t in (0.3,0.7): s.win(Bk,t,1.0,5.9,7.2)

    s.band(-0.8,12.9,-9.8,13.9,5.15,5.6,mat='trim',off=0.13)  # entablature
    s.band(-0.8,12.9,-9.8,13.9,0,0.55,mat='trim',off=0.07)  # granite underpinning
    for u in (-0.8,3.9,8.2,12.9): s.box(u-0.3,u+0.3,-10.08,-9.52,0,5.6,mat='trim')  # paneled pilasters
    s.box(3.9,8.2,-10.35,-9.8,3.55,3.95,mat='trim')  # recessed-porch entablature lip
    s.box(3.9,8.2,-10.5,-9.8,0,0.35,mat='trim')  # porch deck / granite steps base
    s.steps(((-0.8,-10.5),(12.9,-10.5)),(6.05+0.8)/13.7,w=4.2,top=0.35,n=2)
    for v in (-2.0,6.0): s.cyl(6.05,v,0.32,9.9,10.75,mat='trim',seg=8)  # ridge ventilators
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 10.2m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
