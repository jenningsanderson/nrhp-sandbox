#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 100012443 Bloch House MANUAL bespoke 2026-12-28. NRHP text/photos NOT
# digitized (NPGallery returns placeholder); SUBSTITUTE labelled: Seattle
# Landmark Nomination 2023 (Hembree/Anderson) architectural description +
# Figs 2,6-12 read/viewed. Tudor Revival 1908, 66x40ft, 3st+attic+basement,
# maroon clinker brick 1st, half-timber stucco upper (now green, orig
# brown/cream), symmetrical paired gables N flanking recessed central bay +
# 1st entry porch, steep hip main roof, 9-window shed dormer, E porch,
# sweeping W eave porches, 3 sculptural brick chimneys. Eave6.9 ridge11.6
# (Overture h6.4 ML rejected vs 3st text).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'0cfd7319-c384-4c92-8e6a-6c16eac927f9','version':2,
  'outline':[[-122.3127811,47.6282763],[-122.3127806,47.6283073],[-122.3130225,47.6283092],[-122.3130231,47.6282732],[-122.313064,47.6282736],[-122.3130654,47.6281897],[-122.3128464,47.628188],[-122.3128461,47.6282048],[-122.3127874,47.6282044],[-122.312787,47.6282293],[-122.3127717,47.6282291],[-122.3127709,47.6282762],[-122.3127811,47.6282763]]},
]
footprints.use(FOOTPRINTS, name='Bloch, William and Minna, House')
REF='100012443'; EAVE=6.9
b=B(REF,wall=(0.42,0.20,0.18),roof=(0.24,0.25,0.27),trim=(0.20,0.28,0.22),accent=(0.55,0.62,0.55))
b.colors['stucco']=(0.62,0.68,0.58); b.colors['glass']=(0.20,0.28,0.30)
b.walls(3.4,mat="wall")
# upper half-timber stucco band overlay 3.4-EAVE
for a,bb in b.edges():
    nn,L=b.outward(a,bb)
    if L<1.0: continue
    b.quad("stucco",b.P([a[0]+nn[0]*.06,a[1]+nn[1]*.06],3.4),b.P([bb[0]+nn[0]*.06,bb[1]+nn[1]*.06],3.4),b.P([bb[0]+nn[0]*.06,bb[1]+nn[1]*.06],EAVE),b.P([a[0]+nn[0]*.06,a[1]+nn[1]*.06],EAVE))
    b.quad("trim",b.P([a[0]+nn[0]*.1,a[1]+nn[1]*.1],3.35),b.P([bb[0]+nn[0]*.1,bb[1]+nn[1]*.1],3.35),b.P([bb[0]+nn[0]*.1,bb[1]+nn[1]*.1],3.65),b.P([a[0]+nn[0]*.1,a[1]+nn[1]*.1],3.65))
# main steep hip + paired N gables (E/W halves, ridge N-S)
roof_prism(b,-3.5,0,19.0,12.6,EAVE,11.6,yaw=0,hip=True)
roof_prism(b,-8.6,2.2,6.4,9.0,EAVE,11.2,yaw=math.pi/2,hip=False)
roof_prism(b,3.4,2.2,6.4,9.0,EAVE,11.2,yaw=math.pi/2,hip=False)
# N facade e1: paired-gable window groups + central porch door
b.face_openings(1,5,0.7,2.9,w=1.15); b.face_openings(1,5,4.0,6.3,w=1.05)
b.face_openings(1,1,0.1,3.1,w=1.3,door_at=0)
for e,c in [(5,5),(4,3),(10,2),(0,1)]:
    b.face_openings(e,c,0.7,2.9,w=1.1); b.face_openings(e,c,4.0,6.3,w=1.0)
# chimneys: SE massive, W pair
for x,y,h in [(5.2,-5.6,12.6),(-11.5,-3.5,12.0),(-8.0,-1.0,12.4)]:
    b.box("wall",x,y,6.0,h,1.15,1.15); b.box("trim",x,y,h-0.25,h,1.35,1.35)
# JUDGE render1 fixes (iter2):
# paired gables must read over main hip (render1 swallowed): raise gable
# prisms, stucco gable-end triangles + half-timber strips, N entry porch,
# 9-window shed dormer centre N roof
roof_prism(b,-8.6,2.6,6.8,9.6,EAVE,12.1,yaw=math.pi/2,hip=False)
roof_prism(b,3.4,2.6,6.8,9.6,EAVE,12.1,yaw=math.pi/2,hip=False)
for gx in (-8.6,3.4):
    b.tri("stucco",[gx-3.2,EAVE,-6.55],[gx+3.2,EAVE,-6.55],[gx,11.7,-6.55])
    b.box("accent",gx,6.62,7.6,10.2,1.5,0.25)
    for dx in (-2.4,-1.2,0,1.2,2.4): b.box("trim",gx+dx,6.6,3.4,EAVE,0.22,0.22)
# entry porch centre N + half-timber parapet
b.box("roof",-2.6,7.6,3.15,3.5,7.6,2.2); b.box("trim",-2.6,8.55,3.5,4.25,7.6,0.3)
for dx in (-3.4,-1.15,1.15,3.4): b.box("trim",-2.6+dx,8.45,0,3.15,0.3,0.3)
b.box("brick",-6.3,7.6,0,3.15,0.8,2.0); b.box("brick",1.1,7.6,0,3.15,0.8,2.0)
# shed dormer
b.box("stucco",-2.6,4.9,8.6,10.15,6.4,2.4); b.box("roof",-2.6,4.9,10.15,10.45,6.9,2.9)
for dx in (-2.4,-1.2,0,1.2,2.4): b.box("accent",-2.6+dx,6.15,8.85,9.9,0.75,0.2)
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
