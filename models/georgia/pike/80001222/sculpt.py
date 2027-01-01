#!/usr/bin/env python3
""" Pike County Courthouse (80001222), Courthouse Sq., Zebulon.
Evidence: 1895 Romanesque two-story painted-brick courthouse, compact exterior with four gabled pavilions, projecting clock tower (top replaced smaller after cyclone), large round-arch front entry, segmental-arch first-floor windows, round-arch second-floor windows with ornamental keystones, some chimneys remain. Photos PDF not digitized; text-only.
MATCH: score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 942.6 m2, margin 105.0 over 57.2 m2 neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001222"; NAME='Pike County Courthouse'; GERS="a2096c60-66d4-4637-95a0-e758613ffe70"
ANG=0; EAVE=8.0; TOTAL=16.0
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.28, 0.29, 0.32, 1]; ACCENT=[0.22, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-84.34206088,33.10257078)
FOOTPRINTS=[
 {'gersId': 'a2096c60-66d4-4637-95a0-e758613ffe70', 'version': 4, 'outline': [[-84.3419153, 33.1026106], [-84.3419116, 33.1027296], [-84.3419623, 33.1027307], [-84.3422359, 33.1027366], [-84.3422391, 33.1026333], [-84.3422043, 33.1026326], [-84.3422072, 33.1025388], [-84.3422111, 33.1024117], [-84.3420434, 33.1024081], [-84.3420428, 33.1024246], [-84.3419426, 33.1024224], [-84.3419392, 33.1025301], [-84.3419367, 33.102611], [-84.3419153, 33.1026106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000021e0b5f0e11555c0899c1958228d4040e00731e1e11555c0642a583e268d4040c2bdd7b5e21555c0c9659247268d404019816731e71555c0168d1079268d4040667ad33ee71555c0837d8516238d40403d43ddace61555c07140a610238d40402b1d07b9e61555c01949ccfd1f8d404001b562c9e61555c0271d9bd31b8d40400234000ae41555c0392c68b51b8d404044f57b07e41555c027a7d13f1c8d4040fd063763e21555c05d305d2d1c8d40401b4ef454e21555c0852dd1b41f8d404057f3774ae21555c0dd9a745b228d404021e0b5f0e11555c0899c1958228d4040",-84.34206088,33.10257078)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-11,8,-13,13,0,EAVE); s.roof_hip(-11,8,-13,13,EAVE,10.4,5.0)  # stage-5: main hip below pavilion gables
    for (u0,u1,v0,v1) in ((-16.3,-8,7,18.2),(5,13.8,7,17.7),(-14,-6,-17.8,-8),(4,11.3,-16.5,-7)):
        s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,11.2,axis='v',over=0.3)
    s.walls(-17.4,-10.5,-2.6,4.2,0,13.8)  # stage-5: clock tower projecting well clear of west notch
    s.box(-17.7,-10.2,-2.9,4.5,10.7,11.05,mat='trim')  # clock-stage sill band
    s.box(-17.7,-10.2,-2.9,4.5,13.45,13.8,mat='trim')  # clock-stage cornice
    s.pyramid(-13.95,0.8,2.1,2.3,13.8,TOTAL)  # smaller replacement top, inset from tower
    # Stage 2: openings/features
    Wf=((-17.4,4.2),(-17.4,-2.6))
    s.win(Wf,0.5,3.3,0.1,5.1,'arch')  # large round-arch front entry, the front focus
    s.win(Wf,0.5,1.6,5.7,7.6,'arch')
    for t in (0.18,0.38,0.62,0.82):
        s.win(((-11,-13),(8,-13)),t,1.15,1.2,3.4); s.win(((-11,-13),(8,-13)),t,1.15,4.8,7.2,'arch')  # segmental 1st / round+keystone 2nd
        s.win(((8,13),(-11,13)),t,1.15,1.2,3.4); s.win(((8,13),(-11,13)),t,1.15,4.8,7.2,'arch')
    for (seg,ts) in [(((-16.3,18.2),(-8,18.2)),(0.3,0.7)),(((5,17.7),(13.8,17.7)),(0.3,0.7)),(((-14,-17.8),(-6,-17.8)),(0.3,0.7)),(((4,-16.5),(11.3,-16.5)),(0.3,0.7))]:
        for t in ts:
            s.win(seg,t,1.1,1.2,3.4); s.win(seg,t,1.1,4.8,7.2,'arch')
    # Stage 3: materials/refinement
    s.band(-11,8,-13,13,7.65,8.0,mat='trim',off=0.07)
    s.win(Wf,0.5,1.9,11.25,13.15,'disc')  # readable clock face in its own stage (hands not modelled)
    for seg in (((-17.4,4.2),(-10.5,4.2)),((-10.5,-2.6),(-17.4,-2.6))): s.win(seg,0.42,1.5,11.45,12.95,'disc')
    for u,v in ((-6,10),(3,-10)): s.chimney(u,v,9.5,12.0,0.8)  # 'some remain': two, not four invented
    s.steps(((-17.4,4.2),(-17.4,-2.6)),0.5,w=4.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8m/pavilion ridge 11m/tower 16m from two-story form; Overture height 9.08m corroborates eave/ridge zone, tower taller.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
