#!/usr/bin/env python3
"""Burford House (85001309), NH 10, Goshen. Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF p.1. 1843 1.5-story plank, clapboard, brick foundation/central ridge chimney; main 38x24ft 5x3 bays, 6/6 sash louvered blinds, Federal frontispiece 4-pane sidelights/7-panel door/diamond lintel; ell 47x19ft 7x2 bays recessed ~9ft, 2/2 sash, 2 doors; barn S separate. Photo: dark clapboard main right, lower ell centre, white trim/shutters, steep shingle gables.
MATCH: Chosen fa0d8e7e 192.9m2 dist18.1 score21.9 nearest <=25m assumptive identity_held: complex outline length ~25.2m = main+ell along road, ell front recess modelled 2.7m=9ft; area vs nomination main+ell ~168m2 enlarged/merged. Rejected 99167855 52.6m2 25.0m as barn/fragment (too small for main+ell), 79089cad 163m2 31.8m farther/wrong cluster. Anchor=footprint ring vertex-mean, never NRHP point [-72.14803000299997, 43.299950883000065].
Frame: u at 32.1deg, explicit blocks in build(); front/openings per evidence. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001309"; NAME="Burford House"; GERS="fa0d8e7e-011e-4e04-ab4a-c715777494ea"
ANG=32.1; EAVE=3.2; TOTAL=6.4
WALL=[0.42, 0.26, 0.2, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="clapboard"  # brick (chimneys/foundation); sash+blinds use trim
ANCHOR=(-72.1478142625, 43.300090175)
FOOTPRINTS=[{"gersId": "fa0d8e7e-011e-4e04-ab4a-c715777494ea", "version": 2, "outline": [[-72.1477489, 43.3001126], [-72.1478401, 43.3002102], [-72.147942, 43.3001634], [-72.1478749, 43.3000697], [-72.1478481, 43.3000794], [-72.147765, 43.2999838], [-72.1477006, 43.3000053], [-72.1477945, 43.300097], [-72.1477489, 43.3001126]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004761cdb7740952c00b0ff5166aa6454064a25236760952c07b76af496da645401cedb8e1770952c0643a19c16ba645408ed948c8760952c0a10216af68a64540a691e057760952c0069a740069a64540959f54fb740952c0372a81de65a645405fa637ed730952c03710dc9266a64540d6011077750952c05950189469a645404761cdb7740952c00b0ff5166aa64540",-72.1478142625,43.300090175)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Nominated sizes inside enlarged footprint: main 38x24ft (11.6x7.3m),
    # ell 47x19ft (14.3x5.8m) recessed 2.7m (9ft), overlapping at junction.
    s.walls(-2.1,5.2,1.0,12.6,0,3.2)
    s.roof_gable(-2.1,5.2,1.0,12.6,3.2,6.4,axis="v",over=0.32)
    s.walls(-3.3,2.5,-12.6,1.7,0,2.9)
    s.roof_gable(-3.3,2.5,-12.6,1.7,2.9,5.4,axis="v",over=0.32)
    MF=((5.2,1.0),(5.2,12.6)); EF=((2.5,-12.6),(2.5,1.7))
    # Main 5-bay front, central door; louvered blinds (trim) at sash
    for t in (0.12,0.31,0.69,0.88):
        s.win(MF,t,0.85,0.95,2.55,'rect','trim')
        v=1.0+11.6*t
        for dv in (-0.66,0.66): s.box(5.16,5.3,v+dv-0.16,v+dv+0.16,0.95,2.55,mat='trim')
    # Federal frontispiece: pilasters, 4-pane sidelights, entablature, diamond lintel
    s.win(MF,0.5,1.05,0.2,2.55,'door','trim')
    for dv in (-0.82,0.82):
        s.win(MF,(6.8+dv-1.0)/11.6,0.38,0.45,2.45,'rect','trim')  # sidelight
        s.box(5.18,5.34,6.8+dv*1.45-0.11,6.8+dv*1.45+0.11,0.2,2.95,mat='trim')  # pilaster
    s.box(5.15,5.42,5.45,8.15,2.72,3.02,mat='trim')  # entablature
    s.win(((5.45,6.15),(5.45,7.45)),0.5,0.62,3.08,3.62,'disc','trim')  # diamond-lintel roundel approx.
    # Ell 7 bays: 5 sash + 2 doors, regular rhythm
    for i,t in enumerate((0.08,0.22,0.5,0.64,0.92)):
        s.win(EF,t,0.8,0.9,2.4,'rect','trim')
    for t in (0.36,0.78):
        s.win(EF,t,0.95,0.2,2.4,'door','trim')
    # Ends and back (2-bay ends)
    for seg in (((-2.1,12.6),(5.2,12.6)),):
        for t in (0.3,0.7): s.win(seg,t,0.85,0.95,2.55,'rect','trim')
        s.win(seg,0.5,0.7,3.7,4.9,'rect','trim')
    s.win(((2.5,-12.6),(-3.3,-12.6)),0.5,0.8,0.9,2.4,'rect','trim')
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-2.1,12.6),(-2.1,1.0)),t,0.8,0.95,2.45,'rect','trim')
    for t in (0.25,0.55,0.85):
        s.win(((-3.3,1.7),(-3.3,-12.6)),t,0.8,0.9,2.4,'rect','trim')
    s.chimney(1.55,6.8,3.0,7.1,w=0.8,mat='accent')  # central ridge brick chimney
    s.chimney(-0.4,-5.4,2.7,6.0,w=0.65,mat='accent')
    s.band(-2.1,5.2,1.0,12.6,0,0.5,mat='accent',off=0.07)  # brick foundation
    s.band(-3.3,2.5,-12.6,1.7,0,0.45,mat='accent',off=0.07)
    s.band(-2.1,5.2,1.0,12.6,2.95,3.2,mat='trim',off=0.08)
    s.steps(MF,0.5,w=1.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 6.4m from 1.5-story (Giffin 1-story) form, nomination dimensions and photo roof pitch; Overture height not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
