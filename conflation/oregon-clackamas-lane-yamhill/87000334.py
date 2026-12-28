#!/usr/bin/env python3
# 87000334 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st+attic Bungalow rectangular shiplap gable brackets wide eaves shed dormers, 1/1 sash grouped, leaded front window, wraparound porch fluted metal columns, rear garage, house+garage 64x30ft; photo front + plat
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="87000334"; AZ=45
b=B(REF,wall=(0.62, 0.55, 0.46),roof=(0.4, 0.36, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(45)
b.walls(3.6,mat="wall")
b.gable_roof(3.6,6.8)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.85,h=3.0,depth=2.2); b.box('wall',b.cx,b.cy,3.6,5.8,6,5)
# render1
_tmp=Path(__file__).parent/"renders"/"87000334-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"87000334-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(FRONT,3,4.0,5.4,w=0.9)  # JUDGE r1: shed dormer windows missing
finish(b,"yamhill","87000334-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
