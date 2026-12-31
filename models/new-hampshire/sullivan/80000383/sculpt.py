#!/usr/bin/env python3
"""Town Hall and Courthouse (80000383), 20 Main St., Newport — the Newport Opera House.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 2.5-story brick, central projecting clock/bell tower with pyramidal hip roof and clock dormers, centre entry portico on square brick columns with deck balustrade; 1st paired 4/4 sash segmental arches, 2nd paired 6/6 round-arch transoms; rusticated pilasters lower half, corbel-table cornices. Photo 1 viewed: tower louvered triple arches, tall arched windows, hip roof, two side chimneys.
MATCH (stage-5 re-root): duplicate GERS ab7f5d08 'The Old Courthouse' is 73000178 Sullivan County Courthouse (1825-26, Court Sq.), NOT this building. 80000383 is the 1886 Newport Opera House / Town Hall and Courthouse at 20 Main St. (NRHP ref 80000383, coords 43.3646,-72.1727). Re-rooted to cc397e97 'Newport Opera House' v2, 701.7m2, 2 floors, OSM, centroid ~15m from NRHP coords; 37.6x18.3m main block with NW tower projection matches opera-house depth + projecting tower. Rejected b282df49 399m2 unnamed low block south (h3.87m, no tower/name) and d43be2d2 'Newport Town Hall' 424m2 north (later town hall, not 20 Main St. opera house). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.4deg (long axis NE), front facade NW (+v), tower at footprint projection.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000383"; NAME='Town Hall and Courthouse'; GERS="cc397e97-8417-4746-a58d-8a11fba57270"
ANG=23.4; EAVE=9.0; TOTAL=21.0; W=37.6; D=18.3
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-72.17263452857142,43.36464275714286)
FOOTPRINTS=[
 {'gersId': 'cc397e97-8417-4746-a58d-8a11fba57270', 'version': 2, 'outline': [[-72.1726169, 43.3646948], [-72.1729054, 43.3646043], [-72.1728159, 43.3644536], [-72.172389, 43.3645875], [-72.1724864, 43.3647517], [-72.1726112, 43.3647126], [-72.1726169, 43.3646948]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000290fc1270c0b52c0b982b751aeae45405193cfe1100b52c0913d8c5aabae4540a5ae6b6a0f0b52c06974626aa6ae45402b4cdf6b080b52c0e4839ecdaaae45404ec065040a0b52c08854072fb0ae454018bbd80f0c0b52c035b808e7aeae4540290fc1270c0b52c0b982b751aeae4540",-72.17263452857142,43.36464275714286)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage6 reorientation: tower CENTRAL on the SHORT Main St facade (+v, 18.3m),
    # long auditorium depth (37.6m) behind it -- photo composition, one paired
    # bay each side of tower. Footprint identity remains merged/held (see README).
    s.walls(-9.15,9.15,-32.8,4.8,0,EAVE)
    s.roof_hip(-9.15,9.15,-32.8,4.8,EAVE,12.4,5.5,over=0.4)
    s.walls(-3.1,3.1,1.5,6.3,0,15.2)  # central projecting clock/bell tower
    s.pyramid(0,3.9,3.4,2.7,15.2,TOTAL)
    F=((9.15,4.8),(-9.15,4.8)); TF=((3.1,6.3),(-3.1,6.3))
    # One paired arched bay each side of tower on short front
    for u in (-7.2,-5.6,5.6,7.2):
        t=(9.15-u)/18.3
        s.win(F,t,1.05,1.1,4.1,'arch'); s.win(F,t,1.05,5.2,8.5,'arch')
    # Long auditorium sides: regular paired arched rhythm along depth
    for seg in (((-9.15,4.8),(-9.15,-32.8)),((9.15,-32.8),(9.15,4.8))):
        for i in range(7):
            t=(i+0.5)/7
            s.win(seg,t,1.05,1.2,4.1,'arch'); s.win(seg,t,1.05,5.2,8.4,'arch')
    for t in (0.3,0.5,0.7):
        s.win(((-9.15,-32.8),(9.15,-32.8)),t,1.05,1.2,4.1,'arch')
        s.win(((-9.15,-32.8),(9.15,-32.8)),t,1.05,5.2,8.4,'arch')
    s.win(TF,0.5,1.8,0.2,3.6,'door'); s.win(TF,0.5,1.6,5.0,8.7,'arch')
    s.win(TF,0.36,0.75,10.0,11.7); s.win(TF,0.64,0.75,10.0,11.7)
    for t in (0.3,0.5,0.7): s.win(TF,t,0.68,12.4,14.8,'arch')
    for seg in (((-3.1,1.5),(-3.1,6.3)),((3.1,6.3),(3.1,1.5))):
        for t in (0.32,0.5,0.68): s.win(seg,t,0.55,12.4,14.8,'arch')
        s.win(seg,0.5,0.9,5.2,8.4,'arch')
    s.box(-3.3,3.3,6.3,7.55,4.35,4.75,mat='trim')  # portico deck
    for u in (-2.75,-0.95,0.95,2.75):
        s.box(u-0.24,u+0.24,7.02,7.5,0.2,4.35,mat='wall')  # square brick column
        s.box(u-0.32,u+0.32,6.94,7.58,4.02,4.35,mat='accent')
    s.rail(((-3.2,7.5),(3.2,7.5)),4.75,5.55,n=13)
    s.band(-9.15,9.15,-32.8,4.8,8.55,9.0,mat='trim',off=0.12)
    s.band(-3.1,3.1,1.5,6.3,14.65,15.2,mat='trim',off=0.12)
    s.band(-9.15,9.15,-32.8,4.8,4.35,4.65,mat='accent',off=0.06)
    for u in (-8.8,-4.6,4.6,8.8):  # rusticated pilasters, lower front
        s.box(u-0.34,u+0.34,4.78,5.02,0,4.5,mat='accent')
    s.dormer(0,5.55,'N',16.0,w=1.7,h=1.9,depth=1.1)
    s.win(((-0.85,5.55),(0.85,5.55)),0.5,1.15,16.45,17.75,'disc')
    s.dormer(0,2.25,'S',16.0,w=1.7,h=1.9,depth=1.1)
    s.win(((0.85,2.25),(-0.85,2.25)),0.5,1.15,16.45,17.75,'disc')
    s.dormer(2.25,3.9,'E',16.0,w=1.5,h=1.8,depth=1.0)
    s.win(((2.25,3.15),(2.25,4.65)),0.5,1.05,16.4,17.65,'disc')
    s.dormer(-2.25,3.9,'W',16.0,w=1.5,h=1.8,depth=1.0)
    s.win(((-2.25,4.65),(-2.25,3.15)),0.5,1.05,16.4,17.65,'disc')
    s.chimney(-5.5,-20,10.4,13.2,0.85,mat='wall'); s.chimney(5.5,-20,10.4,13.2,0.85,mat='wall')
    s.steps(TF,0.5,w=2.8,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m/total 21.0m (tower) from 2.5-story brick form + Photo 1 proportions; main hip ridge ~12.4m.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
