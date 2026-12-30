# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'cedbe401-768a-47f6-a2be-de69fcd210e2','version':2,
  'outline':[[-122.6848889,45.5224538],[-122.6849077,45.5224587],[-122.6848392,45.5225876],[-122.6848204,45.5225827],[-122.6847934,45.5226336],[-122.6851656,45.5227306],[-122.6853033,45.5224711],[-122.6849312,45.5223741],[-122.6848889,45.5224538]]},
]
footprints.use(FOOTPRINTS, name='Franklin Hotel')
from _oregon_helpers import finish,panels,band,T
REF="85003474"; AZ=290
# Text: 4-story (5 rear) dark red rusticated brick, Chicago Commercial, sheet-metal
# cornice on paired brackets, S+W elevations 8 bays brick piers 2nd-4th, 6 center
# elaborate elliptical-arch 6/1 windows w/ sidelights+cream spandrels flanked simple
# bays, ground retail S, lobby entrance W corner of S front, E lightwell windows.
# Photos: dark brick block, cream window surrounds/spandrels, flat roof, storefronts.
# Footprint edges: e6 S, e5 W, e4 N, e7/e1/e3 stepped E lightwell.
b=B(REF,wall=(0.42,0.20,0.16),roof=(0.25,0.23,0.22),trim=(0.87,0.82,0.70),accent=(0.30,0.16,0.13))
b.walls(13.0,mat="wall"); b.flat_roof(13.0)  # iter3 indep: footprint-true flat roof; iter2 inset slab left parapet trench/back walls exposed
band(b,3.9,4.25,"trim",0.10)          # belt above storefronts
band(b,12.55,13.35,"trim",0.28)       # projecting sheet-metal cornice
for e in (6,5):                        # S + W: 8 bays, 3 upper floors
 for f in range(3):
  panels(b,e,8,4.7+f*2.85,6.5+f*2.85,w=1.35,arch=(f>0))
 panels(b,e,6,0.35,3.35,w=2.6)         # retail storefronts
panels(b,6,8,0.1,3.5,w=1.5,doors={0})  # lobby entrance, west corner of S front
for f in range(3):
 panels(b,4,8,4.7+f*2.85,6.5+f*2.85,w=1.1)   # N rear
 panels(b,1,4,4.7+f*2.85,6.5+f*2.85,w=1.0)   # E lightwell bays
# iter3 indep: cream spandrel panels between upper windows (photo S/W), bracket row under cornice
for e in (6,5):
 for f in range(3): panels(b,e,8,4.15+f*2.85,4.68+f*2.85,w=1.7,mat="trim")
 panels(b,e,8,3.55,4.15,w=1.3,arch=True)
finish(b=b,ref=REF,az=AZ,eave=13.0,total=13.7,
 evidence=["Text: 4-story dark-red rusticated brick, 8-bay S/W elevations, elliptical-arch elaborate windows, cream spandrels, sheet-metal cornice, ground retail, W-corner lobby entrance, E lightwell",
           "Photos viewed: dark brick flat-roof block, cream surrounds, storefront base"],
 gaps=["5th rear story not stepped (footprint single polygon); bracket pairs/awnings simplified"],
 mismatch="Footprint 904m2 quarter-block w/ stepped E lightwell edge; matches text")
