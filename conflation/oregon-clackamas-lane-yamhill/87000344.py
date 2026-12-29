#!/usr/bin/env python3
# 87000344 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st Classic Revival clapboard 28x54ft medium gable eave SE street, rear shed wing, small front porch lattice; photo white gable house porch + plat
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="87000344"; AZ=144
b=B(REF,wall=(0.92, 0.9, 0.84),roof=(0.45, 0.42, 0.4),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(144)
b.walls(3.4,mat="wall")
b.gable_roof(3.4,5.8)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.34,h=2.6,depth=1.5); b.chimney(0,0,6.4)
# render1
_tmp=Path(__file__).parent/"renders"/"87000344-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"87000344-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,3.4,3.65,10,16)  # JUDGE r1: eave cornice band missing
finish(b,"yamhill","87000344-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
