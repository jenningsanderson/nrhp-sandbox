#!/usr/bin/env python3
# 91001558 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: House c1910 1.5st Bungalow 30x46ft wood shingle, pavilion hip/gable E-W, projecting front/rear porches, raised concrete foundation; complex barn/shed/garage separate in photos
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="91001558"; AZ=28
b=B(REF,wall=(0.72, 0.64, 0.52),roof=(0.4, 0.36, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(28)
b.walls(3.9,mat="wall")
b.gable_roof(3.9,6.2,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.72,h=2.6,depth=2.0); b.chimney(0,0,6.8)
# render1
_tmp=Path(__file__).parent/"renders"/"91001558-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"91001558-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('stone',b.cx,b.cy,0,0.85,12,12)  # JUDGE r1: raised foundation under-read
finish(b,"lane","91001558-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
