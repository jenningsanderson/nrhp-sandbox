#!/usr/bin/env python3
# 79002087 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1914 Oregon Electric Station 1st red brick Georgian Revival central 58x36ft 25ft high 3 arched lights N+S, wings 41x30ft E+W, copper marquee S entries, stone lintels/voussoirs, balustrade/cornice, hip roofs; photos S/E + plan
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="79002087"; AZ=180
b=B(REF,wall=(0.52, 0.28, 0.22),roof=(0.38, 0.34, 0.32),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(-3.9, 6.5, 43.3, 10.7, 0))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(180)
b.walls(5.2,mat="wall")
b.gable_roof(5.2,7.6,hip=True)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=True)
b.box('wall',b.cx,b.cy,0,6.8,17.7,10.7); b.box('roof',b.cx,b.cy,6.8,7.6,18.2,11.2); b.porch(0,width_frac=0.35,h=4.4,depth=2.6); b.box('trim',b.cx,b.cy,5.2,5.7,43.3,10.7)
# render1
_tmp=Path(__file__).parent/"renders"/"79002087-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"79002087-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(0,3,1.2,5.6,w=1.8,arch=True)  # JUDGE r1: 3 central arches under-read vs photo
finish(b,"lane","79002087-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
