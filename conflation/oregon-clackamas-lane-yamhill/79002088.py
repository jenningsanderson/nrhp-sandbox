#!/usr/bin/env python3
# 79002088 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1.5st Gothic Revival T-form shiplap, main front gable E 16x20ft central entry porch, lancet door/transom, N wing 15x40ft recessed porch jigsaw trim, 4/4 sash, 2 brick chimneys ornate cast-tile; photos E front/chimney/W/S
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="79002088"; AZ=90
b=B(REF,wall=(0.9, 0.87, 0.8),roof=(0.4, 0.37, 0.34),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(90)
b.walls(4.6,mat="wall")
b.gable_roof(4.6,8.4)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=True)
b.porch(FRONT,width_frac=0.6,h=3.0,depth=1.8); b.chimney(0,4,9.0); b.chimney(0,-4,9.0)
# render1
_tmp=Path(__file__).parent/"renders"/"79002088-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"79002088-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('brick',b.cx,b.cy+4,8.2,9.2,1.1,1.1)  # JUDGE r1: ornate chimney cap under-scale
finish(b,"lane","79002088-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
