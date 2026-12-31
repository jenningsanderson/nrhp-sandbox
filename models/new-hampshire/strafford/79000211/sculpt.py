#!/usr/bin/env python3
"""Lehoullier Building (79000211), 161--169 Main St., Somersworth.
Evidence read/viewed: NPS nomination Section 7 + photos. c.1843-50 Greek Revival brick tenement, two stories over basement/commercial level, approx. 85x45 ft, nine bays long x three bays wide, splayed lintels, echinus moulding, projecting eaves, classical pediment on north end only, Main St tenement entries ~12 ft above street with single wooden porch (removed, doorways bricked), commercial basement, two large chimneys per tenement (asymmetric spacing), gray-painted brick, 2/2 sash (orig. 6/6), two-story rear wooden porch/stair. Photo viewed: north pedimented gable, 3-bay end + 2 attic windows, large chimneys, rear porch. Text+Photos PDFs digitized.
MATCH: ASSUMPTIVE identity_held: top candidate score 23.4, dist 16.6 m (nearest, <=25 m), area 477.8 m2, OSM name 'Somersworth Historical Museum'; main block 25.9x13.6 m matches nomination 85x45 ft (25.9x13.7 m) exactly, long axis parallel Main St, west rear-porch block in footprint - size/name/road convergence. Next candidate 203.7 m away. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 11.5 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000211"; NAME="Lehoullier Building"; GERS="91dd7358-fcad-4348-aa14-88b71da82d5f"
ANG=11.5; EAVE=9.2; TOTAL=13.8
WALL=[0.62, 0.6, 0.58, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-70.8622762875,43.2588720875)
FOOTPRINTS=[
 {'gersId': '91dd7358-fcad-4348-aa14-88b71da82d5f', 'version': 2, 'outline': [[-70.8621619, 43.2590152], [-70.862324, 43.2589911], [-70.8623075, 43.2589319], [-70.8624122, 43.2589164], [-70.8623739, 43.2587797], [-70.8622713, 43.258795], [-70.8622619, 43.2587615], [-70.8620976, 43.2587859], [-70.8621619, 43.2590152]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dd161ba92db751c05d95fa6827a1454094a3005130b751c0403ad09e26a145401de6cb0b30b751c0113235ae24a14540f8aaf0c231b751c0f3322f2c24a14540225b4c2231b751c0312f76b11fa14540e271f6732fb751c025afce3120a145408e45894c2fb751c061fbc9181fa14540727d699b2cb751c03d9578e51fa14540dd161ba92db751c05d95fa6827a14540",-70.8622762875,43.2588720875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-1.3,12.3,-12.2,13.7,0,9.2)  # main block 25.9 long (v) x 13.6 wide, Main St facade u=12.3
    s.roof_gable(-1.3,12.3,-12.2,13.7,9.2,12.6,axis='v',over=0.45)
    s.walls(-9.8,-1.3,-8.4,7.0,0,6.8)  # two-story rear porch/addition block (west)
    s.roof_shed_u(-9.8,-1.3,-8.4,7.0,5.8,7.2,over=0.25)
    for v in (-9,-3,3,9): s.chimney(5.5,v,9.0,13.8,1.3)  # large tenement chimneys

    E=((12.3,-12.2),(12.3,13.7))
    for i in range(9):  # nine bays long
        t=(i+0.5)/9
        s.win(E,t,1.4,0.6,2.8)  # commercial/basement level
        s.win(E,t,1.2,3.8,6.0); s.win(E,t,1.2,6.8,8.8)
    for seg in (((-1.3,13.7),(12.3,13.7)),((12.3,-12.2),(-1.3,-12.2))):  # 3-bay ends
        for i in range(3):
            for y in (0.6,3.8,6.8): s.win(seg,(i+0.5)/3,1.2,y,y+2.0)
    N=((-1.3,13.7),(12.3,13.7))
    s.win(N,0.38,1.0,10.0,11.4); s.win(N,0.62,1.0,10.0,11.4)  # attic windows in pediment
    W=((-9.8,7.0),(-9.8,-8.4))
    for i in range(5):
        for y in (0.8,4.2): s.win(W,(i+0.5)/5,1.2,y,y+1.9)
    s.win(W,0.5,1.3,0.2,2.7,'door')  # rear access

    s.box(-1.5,12.5,13.7,14.0,9.0,9.5,mat='trim')  # north classical pediment entablature
    s.band(-1.3,12.3,-12.2,13.7,8.8,9.2,mat='trim',off=0.10)  # projecting eaves/echinus moulding
    s.band(-1.3,12.3,-12.2,13.7,0,0.7,mat='trim',off=0.05)
    for v in (-6.5,0.5,7.5): s.box(12.3,12.55,v-0.9,v+0.9,3.3,3.6,mat='trim')  # former tenement entry lintels, Main St
    s.rail(((-9.8,-8.4),(-9.8,7.0)),3.4,4.2,n=12)  # rear porch rail
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2 = basement/commercial + two stories; ridge 12.6 gable; total 13.8 large chimneys.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
