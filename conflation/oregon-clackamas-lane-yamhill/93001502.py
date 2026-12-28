#!/usr/bin/env python3
# 93001502 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st Smith Motor 86.5x75ft Mission curvilinear parapet west half + flat canopy gas bay east, 16ft ceilings, scored concrete; photos N front/side
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="93001502"; AZ=0
b=B(REF,wall=(0.88, 0.84, 0.76),roof=(0.42, 0.4, 0.38),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(0)
b.walls(5.0,mat="wall")
b.flat_roof(5.0)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.box('trim',b.cx-18,b.cy+8,5.0,7.4,16,1.2); b.porch(FRONT,width_frac=0.4,h=4.2,depth=3.0)
# render1
_tmp=Path(__file__).parent/"renders"/"93001502-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"93001502-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('accent',b.cx-18,b.cy+8,7.4,8.0,1.0,1.0)  # JUDGE r1: parapet finial missing vs photo
finish(b,"clackamas","93001502-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
