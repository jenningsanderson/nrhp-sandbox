#!/usr/bin/env python3
# 74001675 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1859 saltbox 2st east front 1st rear lean-to, lapped siding, large brick chimney west slope, box cornice returns, small front porch; photo SE saltbox form. REASSIGNED 23cf0b21 Dibble Museum places inside
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="74001675"; AZ=40
b=B(REF,wall=(0.55, 0.53, 0.48),roof=(0.25, 0.23, 0.21),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(110)
b.walls(5.2,mat="wall")
b.gable_roof(5.2,8.2)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.3,h=2.8,depth=1.6); b.chimney(-2,0,8.8)
# render1
_tmp=Path(__file__).parent/"renders"/"74001675-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"74001675-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('brick',b.cx-2,b.cy,7.8,8.9,0.9,0.9)  # JUDGE r1: large brick chimney under-scale vs photo
finish(b,"clackamas","74001675-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
