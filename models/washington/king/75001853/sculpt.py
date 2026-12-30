#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 75001853 Barnes Building (Ionic Masonic Hall) MANUAL bespoke 2026-12-28.
# Read S7 + Photos p.1 (SW/SE facades view N), p.3 interior window. 4st brick
# bearing-wall, Elmer Fisher; W facade 4 bays, storefront L + arched formal
# entry R under false-gable "tower" bay (S end), paired arched windows in
# recesses (seg 2nd/4th, semicirc 3rd), sheer windowless S wall, flat roof
# parapet. Footprint 12.2x34.0m e2=SW facade e3=SE sheer wall. Overture
# h28.8/fl4 rejected vs 4st text+photo proportions; eave17.5 parapet18.6.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'e7eab61e-2af8-48af-be5a-456961ef47d0','version':1,
  'outline':[[-122.3467692,47.614081],[-122.3468921,47.6141529],[-122.3471899,47.6139214],[-122.347067,47.6138495],[-122.3467692,47.614081]]},
]
footprints.use(FOOTPRINTS, name='Barnes Building')
REF='75001853'; EAVE=17.5
b=B(REF,wall=(0.52,0.30,0.22),roof=(0.30,0.27,0.25),trim=(0.62,0.42,0.32),accent=(0.16,0.20,0.24))
b.walls(EAVE); b.flat_roof(EAVE)
# parapet band + corbel strips on facade e2
for h0,h1 in [(5.0,5.45),(16.9,17.5)]:
    a,bb=b.edges()[2]; n,L=b.outward(a,bb)
    b.quad("trim",b.P([a[0]+n[0]*.12,a[1]+n[1]*.12],h0),b.P([bb[0]+n[0]*.12,bb[1]+n[1]*.12],h0),b.P([bb[0]+n[0]*.12,bb[1]+n[1]*.12],h1),b.P([a[0]+n[0]*.12,a[1]+n[1]*.12],h1))
# upper windows: 3 bays over storefront (paired) + tower bay single/pair, arch alt
for (h0,h1,arch) in [(6.0,9.4,True),(10.0,13.6,True),(14.1,16.7,True)]:
    b.face_openings(2,4,h0,h1,w=1.15,arch=arch)
# storefront plate glass + transom, arched entry at S end (t~0.88)
b.face_openings(2,3,0.4,3.6,w=2.0)
b.face_openings(2,3,3.8,4.8,w=2.0)
a,bb=b.edges()[2]
# arched formal entry at S end of facade (t=0.86) added iter2 below
# rear e0 plain windows, sheer e3 none (text)
for h0 in (6.0,10.0,14.1): b.face_openings(0,3,h0,h0+2.6,w=1.0,arch=True)
# JUDGE render1 fixes (iter2):
# facade pilasters, false-gable parapet over S tower bay, arched entry S end,
# storefront recess; windows shorter/wider than render1 via overlay trim
a,bb=b.edges()[2]; nn,L=b.outward(a,bb)
for t in (0.03,0.28,0.53,0.74,0.97):
    x=a[0]+(bb[0]-a[0])*t+nn[0]*.16; y=a[1]+(bb[1]-a[1])*t+nn[1]*.16
    b.box("trim",x,y,5.0,18.4 if t>0.7 else 17.5,0.5,0.5)
# false gable over tower bay (S quarter)
p1=[a[0]+(bb[0]-a[0])*0.72+nn[0]*.15,a[1]+(bb[1]-a[1])*0.72+nn[1]*.15]
p2=[a[0]+(bb[0]-a[0])*1.0+nn[0]*.15,a[1]+(bb[1]-a[1])*1.0+nn[1]*.15]
pm=[(p1[0]+p2[0])/2,(p1[1]+p2[1])/2]
b.tri("wall",b.P(p1,17.5),b.P(p2,17.5),b.P(pm,20.1))
b.tri("trim",b.P(p1,19.2),b.P(p2,19.2),b.P(pm,20.35))
# arched entry surround + door at t=0.86, small false gable over it
ex=a[0]+(bb[0]-a[0])*0.86+nn[0]*.22; ey=a[1]+(bb[1]-a[1])*0.86+nn[1]*.22
b.box("trim",ex,ey,0,5.6,2.5,0.45); b.box("door",ex+nn[0]*.15,ey+nn[1]*.15,0.15,4.3,1.7,0.5)
b.tri("trim",b.P([ex-1.4,ey-0.6],5.6),b.P([ex+0.6,ey+1.2],5.6),b.P([ex,ey],6.7))
# JUDGE render2 fixes (iter3):
a,bb=b.edges()[2]; nn,L=b.outward(a,bb)
for h0 in (9.45,13.65):
    b.quad("trim",b.P([a[0]+nn[0]*.13,a[1]+nn[1]*.13],h0),b.P([bb[0]+nn[0]*.13,bb[1]+nn[1]*.13],h0),b.P([bb[0]+nn[0]*.13,bb[1]+nn[1]*.13],h0+0.5),b.P([a[0]+nn[0]*.13,a[1]+nn[1]*.13],h0+0.5))
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
