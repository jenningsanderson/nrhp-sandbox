#!/usr/bin/env python3
# 14000180 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 1st+basement Georgian Revival Carnegie library 58x68ft red/yellow brick, paired pilasters, central pedimented portico, window bands, modillion entablature; embedded colour photos primary facade (Photos PDF not digitized)
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="14000180"; AZ=305
b=B(REF,wall=(0.58, 0.3, 0.24),roof=(0.4, 0.38, 0.35),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=None)
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(270)
b.walls(5.8,mat="wall")
b.flat_roof(5.8)
b.openings_all(stories=1,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.35,h=5.2,depth=2.4); b.box('trim',b.cx,b.cy,5.8,6.4,14,14)
# render1
_tmp=Path(__file__).parent/"renders"/"14000180-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"14000180-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.box('stone',b.cx,b.cy,0,0.8,30,30)  # JUDGE r1: basement plinth missing (simplified band)
finish(b,"clackamas","14000180-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
