#!/usr/bin/env python3
# 83002158 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2.5st Craftsman cast concrete block 30x75ft axis E-W hip bell-cast eaves outriggers hip dormers each slope, faces W Oak, wraparound porch; photos W/S/N
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="83002158"; AZ=270
b=B(REF,wall=(0.72, 0.68, 0.62),roof=(0.36, 0.34, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(6.2, 22.5, 25.4, 11.8, 0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(270)
b.walls(7.2,mat="wall")
b.gable_roof(7.2,11.8,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(3,width_frac=0.9,h=3.4,depth=2.6); b.box('wall',b.cx,b.cy+4,7.2,9.4,6,3); b.chimney(-6,0,12.2)
# render1
_tmp=Path(__file__).parent/"renders"/"83002158-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"83002158-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(3,4,7.8,9.2,w=0.9)  # JUDGE r1: dormer windows missing
finish(b,"lane","83002158-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
