#!/usr/bin/env python3
# 72001083 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: Villard Hall 1885-86 brick/concrete 115x69ft 2st+basement long faces E/W, corner towers troncs des pyramides pale mansard, pseudo-rustication, arched 1st windows, 2nd 7 E/W 1-3-1 central salient, modillion cornice balustrade; photos E/S. Duplicate 72001082 Deady separate
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="72001083"; AZ=90
b=B(REF,wall=(0.5, 0.44, 0.38),roof=(0.8, 0.78, 0.73),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(-13.9, -4.0, 35.0, 21.0, 0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(9.0,mat="wall")
b.gable_roof(9.0,13.5,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=True)
b.tower(-15,-8,4.5,11.5,roof_h=3.5); b.tower(15,-8,4.5,11.5,roof_h=3.5); b.tower(-15,8,4.5,11.5,roof_h=3.5); b.tower(15,8,4.5,11.5,roof_h=3.5)
# render1
_tmp=Path(__file__).parent/"renders"/"72001083-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"72001083-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,9.0,9.5,35,21)  # JUDGE r1: cornice/balustrade band missing
finish(b,"lane","72001083-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
