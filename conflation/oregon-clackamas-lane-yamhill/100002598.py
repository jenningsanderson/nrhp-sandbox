#!/usr/bin/env python3
# 100002598 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: Dutch/New England barn c1895 54x52ft steep metal gable, red drop siding/shiplap shingle lower fieldstone foundation boxed eaves, end sliding doors hayloft doors peak/second level, 501 doors; embedded colour photos (Photos PDF stub)
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="100002598"; AZ=35
b=B(REF,wall=(0.6, 0.28, 0.22),roof=(0.68, 0.64, 0.58),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(1.7, -3.0, 17.4, 17.1, 0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(5.4,mat="wall")
b.gable_roof(5.4,11.0,axis=[1,0])
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.face_openings(0,3,0.2,3.8,w=2.4); b.face_openings(0,1,5.9,8.3,w=1.7)
# render1
_tmp=Path(__file__).parent/"renders"/"100002598-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"100002598-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('stone',b.cx,b.cy,0,0.8,17.4,17.1)  # JUDGE r1: fieldstone foundation under-read
finish(b,"yamhill","100002598-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
