#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100004297 Beacon Hill School (El Centro de la Raza) MANUAL bespoke 2026-12-28.
# Read S7 + current photos appendix (S/W/N/E). Classical Revival 1904+1912,
# H-plan 2st over daylit brick basement (lower 10ft brick), cream siding
# (vinyl, hist wood shiplap), dark-brown trim, red-brown hip roofs, classroom
# windows groups of 5, S/N entry masses w/ Palladian stair window, W main
# entry porch 8ft proj terra-cotta arch + name entablature, taller central
# stair volume own hip. Footprint H 39x68m area1888. Eave10.4 ridge13.4.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
REF='100004297'; EAVE=10.4; AZ=235
b=B(REF,wall=(0.88,0.84,0.74),roof=(0.42,0.22,0.16),trim=(0.30,0.18,0.14),accent=(0.16,0.22,0.28))
b.colors['brick']=(0.45,0.28,0.22)
b.walls(EAVE)
# brick basement band 0-3.0 all edges (overlay)
for a,bb in b.edges():
    nn,L=b.outward(a,bb)
    if L<1.2: continue
    b.quad("brick",b.P([a[0]+nn[0]*.07,a[1]+nn[1]*.07],0),b.P([bb[0]+nn[0]*.07,bb[1]+nn[1]*.07],0),b.P([bb[0]+nn[0]*.07,bb[1]+nn[1]*.07],3.0),b.P([a[0]+nn[0]*.07,a[1]+nn[1]*.07],3.0))
    b.quad("trim",b.P([a[0]+nn[0]*.1,a[1]+nn[1]*.1],9.9),b.P([bb[0]+nn[0]*.1,bb[1]+nn[1]*.1],9.9),b.P([bb[0]+nn[0]*.1,bb[1]+nn[1]*.1],10.4),b.P([a[0]+nn[0]*.1,a[1]+nn[1]*.1],10.4))
# hip roofs: S wing, N wing, central pavilion (rects from footprint)
roof_prism(b,-1.1,-17.1,33.1,18.7,EAVE,13.4,yaw=0,hip=True)
roof_prism(b,-1.3,27.2,33.0,17.9,EAVE,13.4,yaw=0,hip=True)
roof_prism(b,-2.0,5.2,20.7,26.2,EAVE,13.0,yaw=math.pi/2,hip=True)
# classroom window groups: W e23/e15, E e0/e8, S e24/e32, N e14/e9; basement pairs
for e,c in [(23,5),(15,5),(0,5),(8,5),(24,3),(32,3),(14,3),(9,3),(19,3),(17,3),(21,3),(2,3),(6,3)]:
    for h0 in (3.7,7.0): b.face_openings(e,c,h0,h0+2.4,w=1.05)
    b.face_openings(e,max(2,c-1),0.9,2.4,w=0.95)
# entries: W e19 door, S e28, N e11
b.face_openings(19,1,3.0,6.2,w=2.2,arch=True,door_at=0)
b.face_openings(28,1,3.0,6.0,w=2.4,arch=True,door_at=0)
b.face_openings(11,1,3.0,6.0,w=2.4,arch=True,door_at=0)
# JUDGE render1 fixes (iter2):
# W main entry porch (8ft proj, terra-cotta arch, hip cap, name entablature),
# S/N entry masses, central stair pediment; roofs read disjoint in render1
b.box("brick",-15.6,4.6,0,6.4,2.6,7.0)
roof_prism(b,-15.6,4.6,3.4,7.8,6.4,8.3,yaw=0,hip=True)
b.box("trim",-16.95,4.6,5.7,6.4,0.35,7.4)
b.box("accent",-17.0,4.6,0.4,5.2,0.3,2.6)
for sx,sy in [(-1.1,-27.6),(-1.3,37.0)]:
    b.box("wall",sx,sy,0,7.2,7.5,1.8); roof_prism(b,sx,sy,8.3,2.6,7.2,8.8,yaw=0,hip=True)
    b.box("trim",sx,sy+( -1.0 if sy<0 else 1.0),6.5,7.2,7.9,0.3)
# pediment over W stair window
b.tri("trim",[-14.6,10.4,-1.4],[-14.6,10.4,-7.8],[-14.6,12.2,-4.6])
# JUDGE render2 fixes (iter3):
# roof junction caps: central ridge raised to wing ridges
roof_prism(b,-2.0,5.2,19.0,24.0,12.2,13.45,yaw=math.pi/2,hip=True)
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf",f'{REF}-render{n}.png',az=AZ)
