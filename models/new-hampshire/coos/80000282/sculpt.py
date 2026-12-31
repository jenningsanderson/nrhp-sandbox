#!/usr/bin/env python3
"""Congregational Church (80000282), 921 Main St., Berlin, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). 1882 Stick Style woodframe church, irregular/cross-gable plan, clapboard+shingle+stickwork, steep black asphalt nave roof with cupola, tall bell tower (peaked door hood on sawn brackets, trefoil, 2 tall pointed windows, open belfry with railings, steep pyramidal flared roof, brackets, cross), nave gable triple stained-glass window, 3-bay partially open porch with gothic arches/trefoil spandrels and enclosed gabled ends with gothic windows, circular memorial windows south/rear, north wing altered windows. Front southeast/side southwest photo viewed.
MATCH: Top b81a55ee score58.9 dist2.5m area399.2 named 'Berlin Congregational Church', irregular outline = cross-gable+tower+wing. Confident. Anchor = footprint ring vertex-mean, never NRHP point [-71.17113795999995, 44.47785546600005].
Frame: u width 28.6m at 52deg, v depth 31.7m. Heights eave 7.5m/total 19.0m from nomination form/photo proportion (Overture height 6.495131969451904 not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000282"; NAME="Congregational Church"; GERS="b81a55ee-77b1-4168-9d11-3a1aae3d047a"
ANG=52; EAVE=7.5; TOTAL=19.0; W=28.6; D=31.7
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.2, 0.2, 0.22, 1]; ACCENT=[0.35, 0.45, 0.5, 1]; TEXTURE="clapboard"
ANCHOR=(-71.171190925,44.477757612)
FOOTPRINTS=[
 {'gersId': 'b81a55ee-77b1-4168-9d11-3a1aae3d047a', 'version': 2, 'outline': [[-71.1713297, 44.4777869], [-71.1713417, 44.4777249], [-71.1712967, 44.4777204], [-71.1713058, 44.4776734], [-71.1712458, 44.4776675], [-71.1712371, 44.4777125], [-71.1711124, 44.4777001], [-71.1711195, 44.4776635], [-71.1710394, 44.4776556], [-71.1710107, 44.4778031], [-71.1710714, 44.4778091], [-71.1710762, 44.4777841], [-71.1711814, 44.4777945], [-71.1711575, 44.4779176], [-71.1712507, 44.4779268], [-71.1712788, 44.4777818], [-71.1713297, 44.4777869]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000005895d810f7ca51c086fa021f283d46403a7c2d43f7ca51c010feea16263d46406a1a6f86f6ca51c0e7502bf1253d46405e279aacf6ca51c0a695e766243d4640f3a4f1b0f5ca51c0596e6935243d46402917748cf5ca51c0f931e6ae253d46402a7c6c81f3ca51c0e165e146253d46404e0d349ff3ca51c0177fdb13243d4640f5543d4ff2ca51c0296096d1233d464007f1dcd6f1ca51c0b636e8a6283d4640fb1175d5f2ca51c0981d3dd9283d4640ef0797e9f2ca51c03f068607283d4640beabd4a2f4ca51c0b6dac35e283d4640c53d963ef4ca51c0661767672c3d4640b2fa7ec5f5ca51c0e3f093b42c3d4640e11f5b3bf6ca51c0e0cf3af4273d46405895d810f7ca51c086fa021f283d4640",-71.171190925,44.477757612)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.0,4.0,-14.0,4.0,0,7.5)  # nave, front gable at -v (SE)
    s.roof_gable(-10.0,4.0,-14.0,4.0,7.5,13.0,axis='v',over=0.4)
    s.walls(4.0,14.0,-2.0,12.0,0,6.5)  # north/cross wing
    s.roof_gable(4.0,14.0,-2.0,12.0,6.5,11.0,axis='u',over=0.4)
    s.walls(4.0,9.5,-10.0,-4.5,0,12.5)  # bell tower, front-east
    s.walls(4.4,9.1,-9.6,-4.9,12.5,15.0,mat='trim')  # open belfry stage
    s.pyramid(6.75,-7.25,3.1,3.1,15.0,19.0)  # steep pyramidal tower roof
    s.walls(-10.0,4.0,-16.2,-14.0,0,3.4)  # front porch
    s.roof_shed_v(-10.0,4.0,-16.2,-14.0,3.4,4.6,over=0.25)
    s.cyl(-3.0,-5.0,0.9,11.6,13.2,mat='trim',seg=8); s.cone(-3.0,-5.0,1.1,13.2,14.4,seg=8)  # cupola

    s.win(((-10.0,-14.0),(4.0,-14.0)),0.5,3.2,5.2,10.5,'gothic')  # triple gable window
    for t in (0.2,0.5,0.8): s.win(((-10.0,-16.2),(4.0,-16.2)),t,2.4,0.4,3.2,'gothic')  # porch arches
    s.win(((-10.0,-16.2),(4.0,-16.2)),0.5,1.8,0.2,3.0,'door')
    for u in (-8.6,2.6): s.win(((-10.0,-16.2),(4.0,-16.2)),(u+10)/14,1.1,1.2,3.0,'gothic')  # enclosed porch ends
    s.win(((4.0,-10.0),(9.5,-10.0)),0.5,1.7,0.2,3.2,'door')  # tower door
    s.win(((4.0,-10.0),(9.5,-10.0)),0.5,0.9,4.2,5.4,'disc')  # trefoil approx
    for t in (0.35,0.65): s.win(((4.0,-10.0),(9.5,-10.0)),t,0.9,6.2,10.5,'gothic')
    for t in (0.3,0.7): s.win(((4.4,-9.6),(9.1,-9.6)),t,1.3,12.8,14.8,'gothic')  # belfry
    for v in (-10,-5,0):  # nave side windows
        s.win(((-10.0,v-1),(-10.0,v+1)),0.5,1.2,2.2,6.2,'gothic')
    s.win(((-10.0,-6.0),(-10.0,-3.0)),0.5,1.6,5.8,7.4,'disc')  # circular memorial, south
    for u in (6.5,9.5,12.5): s.win(((u-1,12.0),(u+1,12.0)),0.5,1.1,2.0,5.2,'gothic')  # north wing

    s.band(-10.0,4.0,-14.0,4.0,6.9,7.5,mat='trim',off=0.09)  # stickwork eave band
    s.band(4.0,9.5,-10.0,-4.5,11.7,12.5,mat='trim',off=0.12)  # tower cornice/brackets
    s.brackets(((4.0,-10.3),(9.5,-10.3)),12.4,n=6)
    s.box(5.6,7.9,-10.7,-10.0,3.3,3.55,mat='trim')  # tower door hood
    s.box(6.6,6.9,-7.4,-7.1,19.0,19.9,mat='trim'); s.box(6.35,7.15,-7.4,-7.1,19.45,19.65,mat='trim')  # tower cross
    s.box(-3.15,-2.85,-14.2,-13.9,13.0,13.9,mat='trim')  # nave ridge cross
    s.steps(((-10.0,-16.2),(4.0,-16.2)),0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 19.0m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
