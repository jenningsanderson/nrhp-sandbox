#!/usr/bin/env python3
"""Moses--Kent House (85002184), 1 Pine St., Exeter.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1868/1901 French Second Empire/Italianate 2.5-story scored wood ashlar, L-plan, 3.5-story tower at wing intersection east facade, steep canted grey slate scallop mansard deck cornice, peaked paired dormers, dentil/bracket cornice, 3 brick chimneys, bowed 2-bay porch balustrade deck 7 steps, tall hooded windows blinds, tower curvilinear mansard + copper pyramidal roof finial, north telescoping wing/kitchen ell, south monumental brick chimney/polygonal bay. Photo east facade viewed.
MATCH: Chosen 7d8fe94d name-sim1.00 'Moses-Kent House' score43.3 dist21.7m 224.6m2; margin over far named houses. Confident.
Frame: u width 12m at -49.7deg, v depth 24m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002184"; NAME="Moses--Kent House"; GERS="7d8fe94d-275e-4ebe-8534-905991b989ee"
ANG=-49.7; EAVE=8; TOTAL=13.5; W=12; D=24
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.34, 0.36, 0.38, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-70.95499335, 42.976916737)
FOOTPRINTS=[{'gersId': '7d8fe94d-275e-4ebe-8534-905991b989ee', 'version': 1, 'outline': [[-70.9549159, 42.9770216], [-70.9550211, 42.9769559], [-70.9550015, 42.976939], [-70.9550251, 42.9769243], [-70.9550056, 42.9769076], [-70.955105, 42.9768455], [-70.9550505, 42.9767987], [-70.9548221, 42.9769413], [-70.9549159, 42.9770216]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008c3b94571dbd51c028be350b0f7d45405bdfd1101fbd51c02f1114e40c7d454061889cbe1ebd51c0ee974f560c7d4540fcd698211fbd51c07795ffda0b7d4540cddfcecf1ebd51c05f9be84e0b7d4540c0cfb87020bd51c055dff945097d4540d2e1218c1fbd51c03ea363bd077d4540e03f27ce1bbd51c04dce9a690c7d45408c3b94571dbd51c028be350b0f7d4540",-70.95499335,42.976916737)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.8,7,1,12.4,0,EAVE)
    s.roof_hip(-4.8,7,1,12.4,EAVE,9.7,1.1,over=0.4)  # stage-5: steep canted mansard lower tier
    s.roof_hip(-3.9,6.1,1.9,11.5,9.7,10.9,1.8,over=0.15)  # mansard deck tier
    s.walls(0,7,-12,1,0,6.4); s.roof_hip(0,7,-12,1,6.4,8.6,2.0,over=0.35)
    s.walls(-0.6,3.2,10.5,13.2,0,11.2); s.pyramid(1.3,11.8,2.3,1.7,11.2,13.0)
    s.cone(1.3,11.8,0.22,13.0,13.5,mat='accent')  # tower finial
    for u in (-3.4,5.4):
     s.win(((-4.8,12.4),(7,12.4)),(u+4.8)/11.8,1.15,1.3,4.2,'rect'); s.win(((-4.8,12.4),(7,12.4)),(u+4.8)/11.8,1.15,4.9,7.5,'rect')
    s.win(((-0.6,13.2),(3.2,13.2)),0.5,1.3,0.9,4.0,'door'); s.win(((-0.6,13.2),(3.2,13.2)),0.5,0.95,5.0,7.6,'rect'); s.win(((-0.6,13.2),(3.2,13.2)),0.5,0.9,8.6,10.6,'gothic')
    for v in (3,6,9):
     s.win(((7,12.4),(7,-12)),(12.4-v)/24.4,1.05,1.3,4.2,'rect'); s.win(((7,12.4),(7,-12)),(12.4-v)/24.4,1.05,4.9,7.5,'rect')
     s.dormer(-3.2,v,'W',7.8,w=1.25,h=1.7,depth=1.3)
    s.dormer(-3.4,11.6,'N',7.8,w=1.3,h=1.8,depth=1.3); s.dormer(5.4,11.6,'N',7.8,w=1.3,h=1.8,depth=1.3)
    s.band(-4.8,7,1,12.4,7.55,8.0,mat='trim',off=0.12); s.brackets(((-4.8,12.8),(7,12.8)),7.55,n=10)
    s.box(-4.6,6.8,12.4,14.0,4.45,4.7,mat='roof'); s.column(-4.2,13.7,0.9,4.45,0.14); s.column(1.3,13.85,0.9,4.45,0.14); s.column(6.4,13.7,0.9,4.45,0.14)
    s.rail(((-4.6,14.0),(6.8,14.0)),4.7,5.55,n=16); s.steps(((-0.6,13.2),(3.2,13.2)),0.5,w=2.4,top=0.9,n=5)
    s.chimney(-2,5,10.2,12.0,0.85); s.chimney(4.5,-4,8.0,9.8,0.85)
    # stage-5: polygonal bay + monumental chimney replace dark slab outside footprint
    s.prism([(7.0,4.2),(7.85,4.9),(7.85,6.5),(7.0,7.2)],0,7.4,mat='wall',cap='roof')
    s.win(((7.85,4.9),(7.85,6.5)),0.5,1.0,1.3,4.0,'rect'); s.win(((7.85,4.9),(7.85,6.5)),0.5,1.0,4.8,7.1,'rect')
    s.win(((7.0,4.2),(7.85,4.9)),0.5,0.6,1.3,4.0,'rect'); s.win(((7.85,6.5),(7.0,7.2)),0.5,0.6,4.8,7.1,'rect')
    s.chimney(6.7,2.9,0,10.6,1.05,mat='roof')  # south monumental brick chimney, on the wall line
    for v in (-10,-7,-4,-1):  # stage-5: fenestrate the long north wing, both faces
     s.win(((7,1),(7,-12)),(1-v)/13,0.95,1.2,3.4,'rect'); s.win(((7,1),(7,-12)),(1-v)/13,0.95,4.0,5.9,'rect')
     s.win(((0,-12),(0,1)),(v+12)/13,0.95,1.2,3.4,'rect'); s.win(((0,-12),(0,1)),(v+12)/13,0.95,4.0,5.9,'rect')
    s.win(((7,-12),(0,-12)),0.5,0.95,1.2,3.4,'rect'); s.win(((7,-12),(0,-12)),0.5,0.95,4.0,5.9,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 13.5m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
