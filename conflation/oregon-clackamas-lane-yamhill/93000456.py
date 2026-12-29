#!/usr/bin/env python3
# 93000456 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2.5st Italianate 38x32ft +1st rear wing 30x24 + garage 30x24, weatherboard, boxed eaves, ornate 1-bay porch+balcony, polygonal bays, paired chimneys; photos NE/NW
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="93000456"; AZ=155
b=B(REF,wall=(0.52, 0.5, 0.46),roof=(0.38, 0.36, 0.34),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(155)
b.walls(6.6,mat="wall")
b.gable_roof(6.6,9.0)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.24,h=3.3,depth=1.7); b.chimney(-4,0,9.6); b.chimney(4,0,9.6)
# render1
_tmp=Path(__file__).parent/"renders"/"93000456-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"93000456-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('trim',b.cx,b.cy,3.35,3.65,10,10)  # JUDGE r1: porch balcony band missing (simplified)
finish(b,"clackamas","93000456-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
