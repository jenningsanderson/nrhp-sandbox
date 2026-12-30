#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 74001957 Bell Apartments / Austin A. Bell Building MANUAL bespoke 2026-12-28.
# Read S7 + Photo p.1 (W facade). 4st reddish-orange brick+terra cotta,
# Elmer Fisher 1889; ground commercial cast-iron cols, arched S doorway,
# rock-faced stone cols->brick pilasters, S pilasters rise to small flat
# tower, windows sets of 3 centre + pairs flanking + single over S door,
# 2nd tall rect, 3rd segmental-pointed, 4th fully arched, high parapet,
# terra-cotta wheel window in brick equilateral arch between central
# pilasters. Footprint e5=SW facade 28.2m. Overture h29.1/fl5 rejected vs
# 4st text; eave18.0 parapet20.2 wheel21.0 tower22.0.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'67a90057-09ef-4ddd-bad5-a78a7fca5f5a','version':3,
  'outline':[[-122.3471899,47.6139214],[-122.3468921,47.6141529],[-122.3471766,47.6143192],[-122.3471846,47.614313],[-122.3474699,47.6140913],[-122.3474745,47.6140877],[-122.3471899,47.6139214]]},
]
footprints.use(FOOTPRINTS, name='Bell Apartments')
REF='74001957'; EAVE=18.0
b=B(REF,wall=(0.62,0.34,0.22),roof=(0.30,0.27,0.25),trim=(0.70,0.42,0.28),accent=(0.15,0.19,0.23))
b.colors['stone']=(0.48,0.42,0.38)
b.walls(EAVE); b.flat_roof(EAVE)
# high parapet on facade e5 + pilaster strips
a,bb=b.edges()[5]; nn,L=b.outward(a,bb)
for h0,h1,mat in [(17.9,20.2,"wall"),(5.1,5.5,"trim")]:
    b.quad(mat,b.P([a[0]+nn[0]*.1,a[1]+nn[1]*.1],h0),b.P([bb[0]+nn[0]*.1,bb[1]+nn[1]*.1],h0),b.P([bb[0]+nn[0]*.1,bb[1]+nn[1]*.1],h1),b.P([a[0]+nn[0]*.1,a[1]+nn[1]*.1],h1))
for k in range(7):
    t=k/6; x=a[0]+(bb[0]-a[0])*t+nn[0]*.14; y=a[1]+(bb[1]-a[1])*t+nn[1]*.14
    b.box("trim",x,y,0,20.2,0.55,0.55)
# ground storefronts + S arched door (door_at last)
b.face_openings(5,6,0.4,4.4,w=2.2,door_at=5)
for (h0,h1,arch) in [(6.1,9.6,False),(10.2,13.8,True),(14.3,17.4,True)]:
    b.face_openings(5,9,h0,h1,w=1.05,arch=arch)
# side e0 / rear e1 plain arched rows
for e,c in [(0,8),(1,7)]:
    for h0 in (6.1,10.2,14.3): b.face_openings(e,c,h0,h0+3.0,w=1.0,arch=True)
# JUDGE render1 fixes (iter2):
# wheel window in equilateral arch parapet centre + S tower block (text/photo)
a,bb=b.edges()[5]; nn,L=b.outward(a,bb)
cx=a[0]+(bb[0]-a[0])*0.5+nn[0]*.3; cy=a[1]+(bb[1]-a[1])*0.5+nn[1]*.3
# arch panel
d=[(bb[0]-a[0])/L,(bb[1]-a[1])/L]
pts=[(-2.6,18.0),(2.6,18.0),(0,22.6)]
poly=[[cx+d[0]*u,h,-(cy+d[1]*u)] for u,h in pts]
b.tri("wall",poly[0],poly[1],poly[2])
for r,mat in [(1.55,"trim"),(1.3,"accent"),(0.45,"trim")]:
    seg=18; cen=[cx,19.7,-cy]
    ring=[[cx+d[0]*r*math.cos(2*math.pi*i/seg),19.7+r*math.sin(2*math.pi*i/seg),-(cy+d[1]*r*math.cos(2*math.pi*i/seg))] for i in range(seg)]
    for i in range(seg): b.tri(mat,cen,ring[i],ring[(i+1)%seg])
for ang in range(0,360,45):
    u=1.3*math.cos(math.radians(ang)); h=19.7+1.3*math.sin(math.radians(ang))
    b.box("trim",cx+d[0]*u/2,cy+d[1]*u/2,min(19.7,h)-0.06,max(19.7,h)+0.06,0.12,0.12)
# S tower: pilasters at S end rise to flat cap
sx=a[0]+(bb[0]-a[0])*0.93+nn[0]*.2; sy=a[1]+(bb[1]-a[1])*0.93+nn[1]*.2
b.box("wall",sx,sy,17.9,22.0,3.4,0.7); b.box("roof",sx,sy,22.0,22.35,3.8,1.0)
b.box("accent",sx+nn[0]*.3,sy+nn[1]*.3,18.6,21.2,1.1,0.5)
# JUDGE render2 fixes (iter3):
a,bb=b.edges()[5]; nn,L=b.outward(a,bb)
for h0 in (9.65,13.85):
    b.quad("trim",b.P([a[0]+nn[0]*.13,a[1]+nn[1]*.13],h0),b.P([bb[0]+nn[0]*.13,bb[1]+nn[1]*.13],h0),b.P([bb[0]+nn[0]*.13,bb[1]+nn[1]*.13],h0+0.45),b.P([a[0]+nn[0]*.13,a[1]+nn[1]*.13],h0+0.45))
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
