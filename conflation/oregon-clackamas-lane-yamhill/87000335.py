#!/usr/bin/env python3
# 87000335 bespoke re-sculpt, Oregon Clackamas/Lane/Yamhill held rematch 2026-12-28.
# Evidence read/viewed: 2st brick Commercial Club-Stuckey 60x70ft common bond rowlock/soldier cornice title blocks 1911, stringcourse, 4-bay 2nd 1/1 sash transoms, 3-bay 1st two storefronts central arched entry; photo front + plat. Modelled at text dims in merged block
# Latest Overture 2026-12-16.0 phase1 (+1km); lobe/footprint per phase1 candidate map.
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from _cly_builder import B,finish,render,record
REF="87000335"; AZ=45
b=B(REF,wall=(0.62, 0.44, 0.36),roof=(0.42, 0.4, 0.38),trim=(0.92,0.89,0.82),accent=(0.32,0.28,0.24),lobe=(0, 0, 18.3, 21.3, -38))
b.colors.update({"brick":(0.52,0.32,0.24),"stone":(0.58,0.56,0.52)})
def front_edge(az):
    best=None
    for i,(a,c) in enumerate(b.edges()):
        n,L=b.outward(a,c); eaz=math.degrees(math.atan2(n[0],n[1]))%360
        d=min(abs(eaz-az),360-abs(eaz-az))
        if best is None or d<best[0]: best=(d,i)
    return best[1]
FRONT=front_edge(45)
b.walls(7.6,mat="wall")
b.flat_roof(7.6)
b.openings_all(stories=2,front_edge=FRONT,front_bays=5,arch=False)
b.porch(FRONT,width_frac=0.9,h=3.6,depth=1.2); b.box('trim',b.cx,b.cy,7.6,8.2,18.3,21.3)
# render1
_tmp=Path(__file__).parent/"renders"/"87000335-v1.gltf"; b.write(_tmp); render(_tmp,Path(__file__).parent/"renders"/"87000335-render1.png",az=AZ)
# same-agent critical judge (depth 2/2, NOT independent): largest discrepancy fix
b.face_openings(FRONT,4,4.6,7.0,w=1.2)  # JUDGE r1: 4-bay upper sash under-read
finish(b,"yamhill","87000335-render2.png",az=AZ)
print(REF,"front",FRONT,"pts",[(round(x,1),round(y,1)) for x,y in b.pts])
