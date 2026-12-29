#!/usr/bin/env python3
# 83002180 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2.5st balloon frame 36x40ft low hip broad eaves brackets, 2 brick chimneys, front gable dormers, oriel+polygonal bay, veranda portico deck; photos W front/N/S/oriel
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="83002180"; AZ=270
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.36, 0.33, 0.3),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(270)
b.walls(7.0,mat="wall")
b.gable_roof(7.0,10.0,hip=True)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.8,h=3.6,depth=2.4); b.box('wall',b.cx,b.cy+6,2.5,6.0,3.5,2.5); b.chimney(-4,0,10.6); b.chimney(4,0,10.6)
# render1
_tmp=Path(__file__).parent/"renders"/"83002180-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"83002180-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('wall',b.cx-5,b.cy,7.0,9.2,5,4)  # JUDGE r1: front dormer missing
finish(b,"yamhill","83002180-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
