#!/usr/bin/env python3
"""Faling, W.H., House (99001388), 606 Parker St., Cambridge.
Evidence: 1909 Neo-Classical/Classical Revival, two stories plus attic, main entrance facing east, full-height entry divided by lower full-width porch, second tier of banded Corinthian columns above lower Ionic porch columns, pedimented porch/dormer, oak door with elliptical arch+sidelights, columns flanking outside second-floor front windows, enclosed south porch with columns and Ionic pilasters, box dentils/running ornament at eaves, brick foundation, tall chimneys, hip roof with dormers. Photos 1 (east) and 2 (SE) viewed. White frame.
MATCH: identity_held: explicitly reject nearest 173.9 m2 rectangle (score 20.1, dist 19.9 m, north) - smaller than documented basement+porch areas and not on Parker/US-6&34 corner. Chosen southern candidate score 17.0, dist 23.0 m, area 346.6 m2, L-shape with south-porch protrusion on the corner lot; footprint likely merges house, porches and noncontributing rear garage, so west mass modelled lower. Assumptive match flagged.
Frame: u east / v north (footprint axes, ANG=0), bbox 22.9x16.4 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001388"; NAME="Faling, W.H., House"; GERS="c6ebe96b-1265-4664-94a7-317009920887"
ANG=0.0; EAVE=7.1; TOTAL=10.4; W=22.93; D=16.36
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.32, 0.34, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-100.16947133,40.28223000)
FOOTPRINTS=[
 {'gersId': 'c6ebe96b-1265-4664-94a7-317009920887', 'version': 4, 'outline': [[-100.169517, 40.282171], [-100.169313, 40.282174], [-100.169317, 40.282319], [-100.169583, 40.282315], [-100.16958, 40.2822], [-100.169518, 40.282201], [-100.169517, 40.282171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006dc7d45dd90a59c09770e82d1e24444069723106d60a59c008e412471e2444400a6af816d60a59c00c056c072324444049bda772da0a59c0ca15dee52224444090831266da0a59c032772d211f24444055850662d90a59c002f390291f2444406dc7d45dd90a59c09770e82d1e244440",-100.16947133,40.28223000)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge HELD, footprint too-big/merged): model ONLY the
    # historic house. The noncontributing rear garage merged into the west
    # of the footprint is omitted entirely (no west mass), and the main
    # block is shrunk from 17.0x13.1 m to 12.5x13.1 m, anchored to the
    # footprint east (front porch face u=13.4) and south edges. Excess
    # footprint west of u=-1.7 is unmodelled merged mass, not house.
    # Stage 1: massing
    s.walls(-1.7,10.8,-3.3,9.8,0,EAVE)  # main house, east front u=10.8
    s.roof_hip(-1.7,10.8,-3.3,9.8,EAVE,TOTAL,4.2,over=0.45)
    s.walls(2.0,10.8,-6.5,-3.3,0,3.4)  # small enclosed south porch only
    s.box(1.8,11.0,-6.7,-3.1,3.4,3.65,mat='roof')
    # Stage 2: openings/features
    F=((10.8,-3.3),(10.8,9.8)); Bk=((-1.7,9.8),(-1.7,-3.3))
    S=((-1.7,-3.3),(10.8,-3.3)); N=((10.8,9.8),(-1.7,9.8))
    s.win(F,0.5,1.35,0.35,3.0,'door')  # oak entry door
    s.win(F,0.5,1.9,3.0,3.55,'arch')  # elliptical arch/fanlight above
    for t in (0.415,0.585): s.win(F,t,0.45,0.6,3.0)  # sidelights
    for t in (0.14,0.86):
        s.win(F,t,1.05,0.9,3.1); s.win(F,t,1.05,4.15,6.45)
    s.win(F,0.5,1.5,4.15,6.55)
    for seg in (S,N):
        for t in (0.20,0.50,0.80):
            s.win(seg,t,1.0,0.95,3.1); s.win(seg,t,1.0,4.2,6.4)
    for t in (0.3,0.7):
        s.win(Bk,t,1.0,4.2,6.4); s.win(Bk,t,1.0,0.95,3.1)
    SP=((2.0,-6.5),(10.8,-6.5))
    for t in (0.18,0.50,0.82): s.win(SP,t,1.5,0.8,2.9)  # south porch glazing
    # Stage 3/5: full-height entry strengthened per Photo 1 -- paired
    # columns at corners and flanking entry (lower Ionic), two pairs of
    # upper Corinthian columns, larger pediment, columns flanking the
    # outside second-floor front windows.
    s.box(10.8,13.4,-3.3,9.8,3.35,3.62,mat='roof')  # full-width lower porch roof
    s.box(10.8,13.4,-3.3,9.8,0,0.35,mat='trim')
    for v in (-2.95,-2.45,2.45,2.95,3.55,4.05,8.55,9.05): s.column(13.05,v,0.35,3.35,0.13)
    for v in (1.15,1.65,4.85,5.35):  # second-tier paired Corinthian columns
        s.column(12.55,v,3.62,6.95,0.14)
    for v in (-2.35,-0.75,7.25,8.85):  # flanking outside 2nd-floor windows
        s.column(11.15,v,3.9,6.7,0.09)
    s.box(10.8,13.15,0.55,5.95,6.95,7.25,mat='trim')  # pediment entablature
    s.roof_gable(10.8,13.15,0.55,5.95,7.25,8.6,axis='u',over=0.18)  # pedimented portico/dormer
    s.band(-1.7,10.8,-3.3,9.8,6.72,7.1,mat='trim',off=0.09)  # dentil eave band
    s.chimney(0.5,7.8,8.6,11.0,0.7)  # single chimney visible in Photo 1 (paired 2nd removed)
    s.steps(((10.8,-3.3),(10.8,9.8)),0.5,w=3.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.1m/total 10.4m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
