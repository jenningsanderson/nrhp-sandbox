#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 16000830 Bon Marche Department Store MANUAL bespoke 2026-12-28.
# Read S7 + historic/current photos appendix. Art Deco 1929 4st + 1955 4st
# addition = 8st, 250x360ft chamfered corners full block, buff Indiana
# limestone (pinker above 4th), granite base, copper marquee wraps whole
# building gabled over entrances, plate-glass storefronts (38), upper sash
# single/double/triple decorative spandrels, stairwell bays N/S/E, 8th floor
# NO windows (storage), flat-top hip built-up roof penthouses. Floor heights
# text: 25ft+6x15.5+15=133ft=40.5m eave (Overture h49/fl7 rejected).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'4649a983-bf5d-4bfb-aef0-60f606cd6929','version':3,
  'outline':[[-122.338854,47.6111437],[-122.3388315,47.6111192],[-122.3387562,47.6110367],[-122.3386547,47.6109255],[-122.3386069,47.6109189],[-122.338384,47.6110112],[-122.3378647,47.6112273],[-122.337854,47.611261],[-122.3379418,47.6113569],[-122.338122,47.6115538],[-122.3382057,47.6116456],[-122.3382151,47.6116559],[-122.3385643,47.6120377],[-122.3386147,47.6120453],[-122.3391906,47.6118035],[-122.3393179,47.6117041],[-122.3393201,47.6116545],[-122.3392152,47.6115394],[-122.338854,47.6111437]]},
]
footprints.use(FOOTPRINTS, name='Bon Marche Department Store')
REF='16000830'; EAVE=40.5
b=B(REF,wall=(0.82,0.76,0.65),roof=(0.36,0.34,0.32),trim=(0.70,0.62,0.50),accent=(0.22,0.30,0.34))
b.colors['upper']=(0.84,0.74,0.64); b.colors['copper']=(0.35,0.55,0.48); b.colors['granite']=(0.32,0.30,0.30)
b.walls(EAVE); b.flat_roof(EAVE)
# upper limestone band overlay 19.5-EAVE + granite base + marquee slab
for a,bb in b.edges():
    nn,L=b.outward(a,bb)
    if L<2: continue
    for h0,h1,mat,off in [(19.5,EAVE,"upper",0.06),(0,1.2,"granite",0.09),(5.0,5.65,"copper",0.85)]:
        b.quad(mat,b.P([a[0]+nn[0]*off,a[1]+nn[1]*off],h0),b.P([bb[0]+nn[0]*off,bb[1]+nn[1]*off],h0),b.P([bb[0]+nn[0]*off,bb[1]+nn[1]*off],h1),b.P([a[0]+nn[0]*off,a[1]+nn[1]*off],h1))
# storefronts + windows floors2-7 on long edges, chamfers single
for e in range(len(b.edges())):
    a,bb=b.edges()[e]; L=math.hypot(bb[0]-a[0],bb[1]-a[1])
    if L<3: continue
    c=max(1,int(L//7.5))
    b.face_openings(e,c,0.3,4.8,w=3.4)
    for f in range(6):
        h0=8.2+f*4.72
        b.face_openings(e,c*2,h0,h0+2.7,w=1.35)
# penthouses W roof
for x,y,sx,sy,h in [(-30,0,16,10,44.5),(-18,22,10,8,43.5),(0,-30,12,8,43.0)]:
    b.box("trim",x,y,EAVE,h,sx,sy)
# JUDGE render1 fixes (iter2):
# horizontal copper marquee slab (render1 band invisible), entrance gablets,
# larger storefront glass, stairwell bay strips N/S/E
flat_slab(b,b._offset(1.15),5.45,mat="copper")
for e in (5,11,13,17):
    a,bb=b.edges()[e]; nn,L=b.outward(a,bb)
    mx,my=(a[0]+bb[0])/2+nn[0]*1.15,(a[1]+bb[1])/2+nn[1]*1.15
    b.box("copper",mx,my,5.45,6.5,7.0,0.5)
    b.box("accent",mx-nn[0]*0.9,my-nn[1]*0.9,0.2,5.0,4.6,0.5)
for e in (11,13,17,5):
    a,bb=b.edges()[e]; nn,L=b.outward(a,bb); d=[(bb[0]-a[0])/L,(bb[1]-a[1])/L]
    for t in (0.3,0.7):
        x=a[0]+(bb[0]-a[0])*t+nn[0]*.18; y=a[1]+(bb[1]-a[1])*t+nn[1]*.18
        b.box("trim",x,y,6.0,36.5,2.2,0.4)
# JUDGE render2 fixes (iter3):
# cornice/parapet cap strip + 4th/5th transition band
for a,bb in b.edges():
    nn,L=b.outward(a,bb)
    if L<2: continue
    for h0,h1 in [(39.9,40.6),(19.2,19.55)]:
        b.quad("trim",b.P([a[0]+nn[0]*.14,a[1]+nn[1]*.14],h0),b.P([bb[0]+nn[0]*.14,bb[1]+nn[1]*.14],h0),b.P([bb[0]+nn[0]*.14,bb[1]+nn[1]*.14],h1),b.P([a[0]+nn[0]*.14,a[1]+nn[1]*.14],h1))
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
