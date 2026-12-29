#!/usr/bin/env python3
# 98000206 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1904 Queen Anne 1.5st hip, octagonal SE turret conical bellcast cap+finial, cutaway wrap veranda S+E Tuscan columns, cant bays E, steep S gable dormer, patterned shingle frieze; photos S/E
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="98000206"; AZ=135
b=B(REF,wall=(0.84, 0.8, 0.71),roof=(0.33, 0.3, 0.27),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(-5.0, -1.0, 13.0, 15.4, 0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(3.9,mat="wall")
b.gable_roof(3.9,7.4,hip=True)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.tower(5.2,-6.2,4.4,6.2,roof_h=3.6); b.porch(0,width_frac=0.85,h=3.35,depth=1.9); b.porch(1,width_frac=0.8,h=3.35,depth=1.9)
# render1
_tmp=Path(__file__).parent/"renders"/"98000206-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"98000206-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx+5.2,b.cy-6.2,9.8,10.7,0.18,0.18)  # JUDGE r1: turret finial missing
finish(b,"lane","98000206-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
