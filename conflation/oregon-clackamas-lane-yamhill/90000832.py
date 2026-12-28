#!/usr/bin/env python3
# 90000832 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1954 Wade Pipes square main volume around courtyard, white stucco, dark vertical-board flat gables, cedar shingle hip, open front porch iron rods, 2st 3-sided bay east, daylight basement, brick chimney; photos N/E
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="90000832"; AZ=120
b=B(REF,wall=(0.93, 0.92, 0.88),roof=(0.36, 0.3, 0.24),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(-2, -5, 18.6, 19.4, 19))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(19)
b.walls(3.6,mat="wall")
b.gable_roof(3.6,7.0,hip=True)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.5,h=2.9,depth=2.0); b.box('wall',b.cx+8,b.cy,0,6.2,3.0,5.0); b.chimney(2,2,8.2)
# render1
_tmp=Path(__file__).parent/"renders"/"90000832-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"90000832-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('accent',b.cx+8,b.cy,6.2,6.5,3.4,5.4)  # JUDGE r1: east bay cap/dark board gable read missing
finish(b,"clackamas","90000832-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
