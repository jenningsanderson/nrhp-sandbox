#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 91000781 Blomeen House MANUAL bespoke 2026-12-28.
# Read S7 + Photos 1-2 (facade+S, facade+N). 1913-14 Craftsman/Late Victorian,
# 2st 36x30ft, clapboard + shingled gable ends, cross-gabled roof gently
# pitched side gable flared overhang eaves, cross-gable box bay over front
# entry, N 2nd box bay, engaged SW corner tower conical flared roof +
# finial, 1st veranda front(W)+S 8ft Tuscan cols on block bases turned
# balusters, S box bay hip roof, triple windows Palladian 2nd. Footprint
# incl veranda/tower arc SW; house delineated x[-3.6,7.5] y[-1.4,10.8].
# Eave5.7 ridge8.7 tower cone10.3 (Overture h5.5 = eave-ish ML).
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from _wa_king_c_builder import *
import footprints
FOOTPRINTS=[
 {'gersId':'4a72cd33-ee7d-4947-b861-5b59c9de6bae','version':2,
  'outline':[[-122.2275137,47.3109128],[-122.2275126,47.3110224],[-122.2276835,47.3110207],[-122.2276843,47.3109491],[-122.2276931,47.3109337],[-122.2276941,47.3109183],[-122.227671,47.3108926],[-122.227641,47.3108824],[-122.2276182,47.3108824],[-122.2275973,47.3108882],[-122.2275802,47.310898],[-122.2275688,47.3109123],[-122.2275137,47.3109128]]},
]
footprints.use(FOOTPRINTS, name='Blomeen, Oscar, House')
REF='91000781'; EAVE=5.7
b=B(REF,wall=(0.86,0.82,0.72),roof=(0.30,0.26,0.23),trim=(0.92,0.90,0.84),accent=(0.18,0.24,0.28))
b.colors['shingle']=(0.72,0.66,0.56)
# house volume (delineated) + foundation
volume(b,rect_pts(1.95,4.7,11.1,12.2),EAVE)
volume(b,rect_pts(1.95,4.7,11.3,12.4),0.7,mat="stone")
# main side gable ridge N-S? dominant side gable slopes to front/rear(W/E):
# ridge along y, + cross gable over W entry ridge along x
roof_prism(b,1.95,4.7,11.1,12.2,EAVE,8.7,yaw=math.pi/2,hip=False,over=0.65)
roof_prism(b,-1.5,5.2,7.5,4.6,EAVE-0.3,7.9,yaw=0,hip=False,over=0.5)
# SW tower: cylinder-ish 12-gon + conical roof + finial
cx,cy,r=-3.6,-1.2,2.55
arc=[[cx+r*math.cos(2*math.pi*i/14),cy+r*math.sin(2*math.pi*i/14)] for i in range(14)]
volume(b,arc,EAVE+0.5)
for i in range(14):
    a,bb=arc[i],arc[(i+1)%14]
    b.tri("roof",b.P(a,EAVE+0.5),b.P(bb,EAVE+0.5),[cx,10.3,-cy])
b.box("trim",cx,cy,10.2,10.85,0.14,0.14)
# veranda W+S: slab roofs + columns + railing
b.box("roof",-4.95,4.7,2.95,3.2,2.7,12.2)
b.box("roof",0.6,-3.05,2.95,3.2,8.6,3.3)
for y in (-0.8,2.2,5.2,8.2,10.4): b.box("trim",-6.05,y,0.7,2.95,0.24,0.24)
for x in (-2.5,0.5,3.5): b.box("trim",x,-4.35,0.7,2.95,0.24,0.24)
b.box("trim",-6.05,4.7,0.85,1.0,0.1,11.4); b.box("trim",0.6,-4.35,0.85,1.0,7.6,0.1)
# windows: W facade triple groups, N/E/S rows (rect faces via openings_rect)
for h0 in (1.2,3.9):
    openings_rect(b,1.95,4.7,11.1,12.2,0,'W',3,h0,h0+1.55,w=1.15)
    openings_rect(b,1.95,4.7,11.1,12.2,0,'N',3,h0,h0+1.55,w=1.1)
    openings_rect(b,1.95,4.7,11.1,12.2,0,'E',3,h0,h0+1.55,w=1.1)
    openings_rect(b,1.95,4.7,11.1,12.2,0,'S',2,h0,h0+1.55,w=1.1)
openings_rect(b,1.95,4.7,11.1,12.2,0,'W',1,0.75,3.0,w=1.25,door_at=0)
# JUDGE render1 fixes (iter2):
# cross-gable box bay over W entry (2nd), tower windows, veranda columns denser,
# shingled gable ends N/S
b.box("wall",-4.15,5.2,3.3,5.9,1.5,4.4)
roof_prism(b,-4.15,5.2,2.1,5.0,5.9,7.6,yaw=0,hip=False,over=0.35)
for dy in (-1.35,0,1.35): b.box("accent",-4.95,5.2+dy,3.9,5.5,0.25,0.95)
for ang in (200,235,270,305):
    x=cx+2.62*math.cos(math.radians(ang)); y=cy+2.62*math.sin(math.radians(ang))
    b.box("accent",x,y,3.8,5.5,0.85,0.85); b.box("accent",x,y,1.3,2.9,0.85,0.85)
for y in (0.7,3.7,6.7,9.3): b.box("trim",-6.05,y,0.7,2.95,0.2,0.2)
for x in (-1.0,2.0): b.box("trim",x,-4.35,0.7,2.95,0.2,0.2)
b.tri("shingle",[-3.6,EAVE,-10.8],[7.5,EAVE,-10.8],[1.95,8.55,-10.8])
b.tri("shingle",[7.5,EAVE,1.4],[-3.6,EAVE,1.4],[1.95,8.55,1.4])
# JUDGE render2 fixes (iter3):
# tower windows smaller/flush (render2 blobs overpainted by trim frames)
for ang in (215,250,285):
    x=cx+2.58*math.cos(math.radians(ang)); y=cy+2.58*math.sin(math.radians(ang))
    b.box("trim",x,y,3.75,5.55,0.95,0.95); b.box("accent",x,y,3.9,5.4,0.7,0.7)
finish(b,ROOT/f"models/washington/king/models-by-gers/{record(REF)['gers']}.gltf")
