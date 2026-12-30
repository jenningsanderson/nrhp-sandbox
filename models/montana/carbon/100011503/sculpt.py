#!/usr/bin/env python3
"""MANUAL bespoke: Farmers Trading Company (100011503), Bridger, 120 S Main St.
NPS Text/Photos PDFs return 150x90 not-digitized placeholder PNG (1965 bytes,
checked 2026-12-17). Evidence: Montana SHPO/Historic Montana text (1906,
Western Commercial, sandstone quarried in west Bridger rims, large plate
glass, loft office, full basement) + photographs viewed (modern Historic
Montana corner view: 1-storey rusticated ashlar sandstone, flat parapet,
blue-painted wooden storefront band/frieze, 2 display windows + central
recessed door, long exposed side wall with 5 narrow windows, stepped
parapet blocks toward rear, chimney; historic B/W Main St view: sign band
'FARMERS TRADING CO.', 3-bay storefront, bracketed cornice).
FOOTPRINT FLAG (MAJOR): Overture ML polygon 35x34.6m L-shape is a merged
block (neighbours N/S), not this store. Sculpted store only: front 12.4m
on east (Main St) edge at southern portion (exposed side = south, party
wall north per modern photo), depth 25m west along south edge y~-17.6.
Parapet 5.8m = Overture height 5.78m, consistent with photo.
Local: u north along front, v west inward; origin front centre."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'1ddc54b2-6bd2-4f1f-99a0-3f21afe95ec6','version':4,
  'outline':[[-108.9147689,45.2950937],[-108.9147682,45.29494],[-108.9147334,45.2949401],[-108.9147327,45.2947816],[-108.9143223,45.2947825],[-108.9143237,45.2950947],[-108.9147689,45.2950937]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100011503", "1ddc54b2-6bd2-4f1f-99a0-3f21afe95ec6"
EU=(0,1); EV=(-1,0); ORIGIN=(16.75,-11.4)  # east edge, southern slice centre
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
PARAPET=5.8
def build():
    footprint(GERS)
    corners=[T(-6.2,0),T(6.2,0),T(6.2,25),T(-6.2,25)]
    B=Builder(corners); g=B.g
    faces={"front":S(-6.2,0,6.2,0),"north":S(6.2,0,6.2,25),"rear":S(6.2,25,-6.2,25),"south":S(-6.2,25,-6.2,0)}
    for name,seg in faces.items():
        B.wall(seg[0],seg[1],PARAPET if name in("front","south") else 5.45,"wall",0,0)
        B.strip(seg[0],seg[1],0,0.5,"trim",0.07)  # rough stone base course
    g.quad("roof",P(T(-6.2,0.3),5.35),P(T(6.2,0.3),5.35),P(T(6.2,25),5.35),P(T(-6.2,25),5.35),u=4,v=8,normal=[0,1,0])
    f=faces["front"]
    def at(u): return (u+6.2)/12.4
    # stone parapet cap + cornice course above storefront band
    B.strip(f[0],f[1],5.55,PARAPET,"trim",0.14)
    # blue wooden storefront frieze/sign band wrapping front + south return
    B.rect(f[0],f[1],0.5,11.9,3.35,4.55,mat="accent",trim=False,mullions=7)
    B.strip(f[0],f[1],4.55,4.72,"accent",0.16)
    s=faces["south"]
    B.rect(s[0],s[1],1-1.6/25,3.2,3.35,4.55,mat="accent",trim=False,mullions=2)
    # display windows + bulkheads, recessed central door w/ transom
    for u in (-3.6,3.6):
        B.rect(f[0],f[1],at(u),4.3,0.95,3.3,mullions=2)
        B.rect(f[0],f[1],at(u),4.3,0.25,0.9,mat="trim",trim=False,mullions=3)
    B.door(f[0],f[1],at(0),w=1.5,h0=0.15,h1=2.7,double=True,transom=True)
    # stone piers at front corners / between bays
    for u in (-5.9,-1.05,1.05,5.9):
        B.rect(f[0],f[1],at(u),0.55,0.5,4.55,mat="wall",trim=False,mullions=0)
    # south side: 5 narrow windows (modern photo), spaced toward rear
    for v in (6,10,14,18,22):
        B.rect(s[0],s[1],1-v/25,0.75,2.5,4.1,mullions=0)
    # stepped parapet blocks along south top toward rear + rear chimney
    for v,h in [(17,6.05),(21,6.2),(24.2,6.35)]:
        c=T(-6.2,v); g.box("wall",[c[0],(PARAPET+h)/2,-c[1]],[1.4,h-PARAPET,0.5])
    c=T(3.5,22); g.box("wall",[c[0],5.9,-c[1]],[0.7,1.2,0.7])
    # north party wall: plain, 2 high windows (inferred, labelled in review)
    n=faces["north"]
    for v in (8,17):
        B.rect(n[0],n[1],v/25,0.8,3.0,4.3,mullions=0)
    # rear: loading door + 2 windows (inferred; basement freight entrance noted in text)
    r=faces["rear"]
    B.door(r[0],r[1],0.5,w=1.6,h0=0.15,h1=2.6,double=True,transom=False)
    for t in (0.22,0.78):
        B.rect(r[0],r[1],t,0.9,2.6,4.1,mullions=1)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Farmers Trading Company",GERS,B,
      [0.72,0.62,0.45,1],[0.40,0.38,0.35,1],[0.16,0.28,0.42,1],5.45,PARAPET,
      "Manual bespoke; NPS Text/Photos PDFs are not-digitized placeholder PNGs, so sculpted from Montana SHPO/Historic Montana text + modern/historic photographs viewed (labelled). 1906 rusticated sandstone Western Commercial store, flat parapet 5.8m (Overture height), blue storefront frieze, plate-glass bays, 5 narrow south windows. Footprint is merged 35x34.6m block - model is southern 12.4x25m store slice on Main St edge (major mismatch flagged). No generator, no photo textures.",
      texture="ashlar")
