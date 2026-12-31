#!/usr/bin/env python3
"""Rollinsford Town Hall (99000268), 667 Main St., Rollinsford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1893 two-story wood-frame town hall 80ft2in x 46ft3in E-W, vinyl/clapboard, hipped asphalt roof, high brick foundation; tall square NE-corner tower projecting 18in, steep pyramidal roof/metal finial, belfry louvered shutters+reeded Ionic pilasters, round clock-dial panels (never installed), paired brackets/deep cornice, paired 8/1 windows at auditorium+balcony levels with 1893 tablet between; gable porch on brick plinths, Ionic columns/antae, lunette with spindles, six granite steps+ramp, recessed entry; broad gable dormers N/E/S (E three windows, N/S two), chimneys at N dormer ridge + NW; N facade doubled windows NW corner, singles+inserted triple group, 1st 8/1, 2nd 1/1+transoms; E stepped stair triple, doubled S corner, basement garage/wagon door + segmental-arch basement door; S six 2nd/seven 1st windows; W two+two windows, centre exit door. Photos 1 (N+E tower/porch/dormers) and 3 (E tower/garage) viewed.
MATCH: confident: score 115.0, point-in-footprint, name-sim 1.00 'Rollinsford Town Hall', area 363.8m2, footprint 25.5x14.4m vs nomination 24.4x14.1m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 16.6deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000268"; NAME="Rollinsford Town Hall"; GERS="141b7069-ae71-42e9-b34f-e99cfaf1318a"
ANG=16.6; EAVE=9.0; TOTAL=19.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.42, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-70.82107765,43.235617325)
FOOTPRINTS=[
 {'gersId': '141b7069-ae71-42e9-b34f-e99cfaf1318a', 'version': 2, 'outline': [[-70.8209526, 43.2357125], [-70.8212539, 43.2356467], [-70.8212027, 43.2355222], [-70.8209014, 43.2355879], [-70.8209526, 43.2357125]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003c24c67c8ab451c01361c3d32b9e4540998d846c8fb451c085f4caab299e4540c3f8c4958eb451c0b13d6997259e4540668f06a689b451c0aaea8abe279e45403c24c67c8ab451c01361c3d32b9e4540",-70.82107765,43.235617325)
T,_th=uv_transform(ANG)
N=((-12.8,7.2),(12.8,7.2)); S=((12.8,-7.2),(-12.8,-7.2)); E=((12.8,7.2),(12.8,-7.2)); W=((-12.8,-7.2),(-12.8,7.2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.8,12.8,-7.2,7.2,0,9.0)  # main block, front north +v, tower NE +u/+v
    s.roof_hip(-12.8,12.8,-7.2,7.2,9.0,12.0,6.5,over=0.4)
    s.walls(6.8,12.8,1.2,7.2,0,15.5)  # NE tower
    s.pyramid(9.8,4.2,3.3,3.3,15.5,19.5)
    s.box(7.6,12.0,7.2,8.6,3.6,4.0,mat='roof')  # entry porch roof (feature overhang)
    for u in (-11,-9.8,-6,-2.5,0,1.2,3.5):  # north singles/doubles/triple group
        s.win(N,(u+12.8)/25.6,1.05,2.6,5.2); s.win(N,(u+12.8)/25.6,1.05,5.9,8.5)
    for u in (-10,-6,-2,2,6,10):  # south six upper / lower rhythm
        s.win(S,(12.8-u)/25.6,1.05,5.9,8.5); s.win(S,(12.8-u)/25.6,1.05,2.6,5.2)
    for v,h0 in ((2.5,6.8),(0.5,5.6),(-1.5,4.4)): s.win(E,(7.2-v)/14.4,1.0,h0,h0+1.8)  # E stepped stair
    for v in (-5.2,-3.9):
        s.win(E,(7.2-v)/14.4,1.05,2.6,5.2); s.win(E,(7.2-v)/14.4,1.05,5.9,8.5)
    for v in (-3.5,3.5):
        s.win(W,(v+7.2)/14.4,1.05,2.6,5.2); s.win(W,(v+7.2)/14.4,1.05,5.9,8.5)
    s.win(W,0.5,1.2,1.8,4.2,'door')
    for u in (8.6,11.0):  # tower paired windows N, two levels + tablet zone
        s.win(N,(u+12.8)/25.6,1.0,6.0,8.6); s.win(N,(u+12.8)/25.6,1.0,9.8,12.2)
    for v in (5.6,3.2):
        s.win(E,(7.2-v)/14.4,1.0,6.0,8.6); s.win(E,(7.2-v)/14.4,1.0,9.8,12.2)
    s.win(N,(9.8+12.8)/25.6,1.8,1.9,4.4,'door')  # principal entry in tower
    s.win(E,(7.2+4.5)/14.4,2.6,0.2,2.0,'door')  # basement garage/wagon door
    s.win(E,0.5,1.2,0.2,2.0,'arch')  # basement segmental-arch door
    s.band(-12.8,12.8,-7.2,7.2,0,1.9,mat='accent',off=0.09)  # high brick foundation
    s.band(-12.8,12.8,-7.2,7.2,8.55,9.0,mat='trim',off=0.12)  # cornice
    s.band(6.8,12.8,1.2,7.2,14.9,15.5,mat='trim',off=0.16)  # tower deep cornice
    s.dormer(-1.0,5.4,'N',8.7,w=5.0,h=2.6,depth=2.6)  # north broad dormer
    s.dormer(-1.0,-5.4,'S',8.7,w=5.0,h=2.6,depth=2.6)  # south dormer
    s.dormer(11.0,0,'E',8.7,w=4.2,h=2.6,depth=2.6)  # east dormer
    for seg in (N,E):  # belfry louvers + clock-dial disc
        s.win(seg,0.88 if seg is N else 0.18,1.5,12.9,14.6)
        s.win(seg,0.88 if seg is N else 0.18,1.3,13.9,15.1,'disc')
    s.box(8.9,10.7,7.15,7.35,8.9,9.6,mat='trim')  # 1893 tablet
    s.column(8.0,8.35,1.9,3.6,0.16); s.column(11.6,8.35,1.9,3.6,0.16)
    s.box(7.6,8.4,7.2,8.6,0,1.9,mat='accent'); s.box(11.2,12.0,7.2,8.6,0,1.9,mat='accent')
    s.steps(N,(9.8+12.8)/25.6,w=2.6,top=1.9,n=6)
    s.chimney(-1.0,3.2,11.2,13.4,w=0.8,mat='accent'); s.chimney(-10.5,5.6,9.4,11.8,w=0.8,mat='accent')
    s.cyl(9.8,4.2,0.12,19.5,20.3)  # finial
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/main ridge 12.0m/tower total 19.5m from two stories+auditorium+high foundation and photo proportions; Overture height 9.51m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
