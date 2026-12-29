#!/usr/bin/env python3
# 06000662 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1.5st Craftsman square-plan weatherboard, side gable composition roof wide bargeboards brackets, large E gable dormer 6 casements, E entry porch grouped posts, N porch, 6/1 sash, brick chimneys; photos E/N/W + detached garage
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="06000662"; AZ=90
b=B(REF,wall=(0.88, 0.85, 0.78),roof=(0.4, 0.37, 0.34),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(-21.2, 10.1, 13.0, 13.2, 0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(3.9,mat="wall")
b.gable_roof(3.9,7.0,axis=[1,0])
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(1,width_frac=0.72,h=3.1,depth=2.6); b.box('wall',b.cx+5,b.cy,3.9,6.2,3.5,5.5); b.chimney(3,3,7.8); b.chimney(-3,-3,7.8)
# render1
_tmp=Path(__file__).parent/"renders"/"06000662-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"06000662-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(1,3,4.3,5.9,w=0.9)  # JUDGE r1: dormer casements missing
finish(b,"lane","06000662-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
