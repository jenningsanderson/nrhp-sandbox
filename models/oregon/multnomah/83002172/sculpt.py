# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math; from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'488a6843-6957-4814-815d-7a034edf161c','version':1,
  'outline':[[-122.6207859,45.5356245],[-122.6208245,45.5355729],[-122.6208213,45.5355464],[-122.6207897,45.5355464],[-122.6207897,45.5353392],[-122.6208246,45.5353384],[-122.6208257,45.5352811],[-122.6207984,45.5352811],[-122.6207962,45.5352141],[-122.6204282,45.5352141],[-122.6204283,45.5357656],[-122.6207859,45.5356245]]},
]
footprints.use(FOOTPRINTS, name='Hollywood Theatre')
from _oregon_helpers import finish,panels,band,T
REF="83002172"; AZ=180
# Text: 2-story concrete stucco rhomboid lot, diagonal N entrance pavilion
# Churrigueresque tinted terra cotta 3 levels/3 angled sections, semicircular
# window over marquee, 3 arched recesses level2, balcony+finials/urns level3,
# blue quoins/green pilasters; E commercial section 5 storefront bays pilasters
# red clay tile roof; auditorium/stage taller blank masses, tile roofs ~10 levels.
# Photo 1926 N: ornate pavilion, HOLLYWOOD marquee, shops W, blank auditorium E.
# Footprint: e10 diagonal N, e9 E long, e8 S, e0-7 W stepped. Height 13.3.
b=B(REF,wall=(0.85,0.78,0.68),roof=(0.62,0.32,0.22),trim=(0.92,0.86,0.74),accent=(0.25,0.45,0.50))
b.colors["terra"]=(0.88,0.72,0.58)
b.walls(10.8,mat="wall"); b.flat_roof(10.8)  # iter3 indep: footprint flat roof, was red slab triangle over auditorium
band(b,10.55,10.95,"roof",0.22)        # clay tile roof edge, slimmer
panels(b,10,9,0.3,3.6,w=2.4)          # storefronts along Sandy diagonal
panels(b,10,9,5.2,8.6,w=1.5)          # lounge casements
panels(b,9,7,2.0,4.2,w=0.9,arch=True) # E arched loggia/windows
# entrance pavilion NW end of diagonal, turned to traffic
t=T(b,-1.5,21.5,28)
t.walls(0,0,11.5,4.8,15.2,mat="terra")  # iter3: pavilion widened (photo 1)
t.slab(0,0,12.2,5.5,15.65,mat="trim")
for h in (5.2,10.2): t.box(0,2.48,h,h+0.45,11.9,0.25,mat="trim")  # cornices
t.row("+v",0,0,11.5,4.8,3,10.9,14.2,w=1.9,arch=True)   # level3 arched recesses/balcony
t.row("+v",0,0,11.5,4.8,3,6.2,9.6,w=1.9,arch=True)     # level2 arched recesses
t.panel(0,2.4,0,1,3.9,5.9,w=3.6,arch=True)           # semicircular window over marquee
t.row("+v",0,0,11.5,4.8,3,0.1,3.4,w=2.0,doors={0,1,2}) # entrance doors
t.slab(0,3.9,11,3.2,3.85,mat="accent")               # iter3: deeper marquee
t.box(0,5.45,3.25,3.85,11,0.18,mat="trim")            # marquee sign band
for x in (-5.2,-2.6,0,2.6,5.2):
 t.pyramid(x,0,1.0,1.0,15.65,17.6,mat="terra")        # finials/urns
t.box(0,2.6,15.65,17.0,1.6,0.4,mat="trim")            # central pedestal
# iter3 indep: stepped central pediment on pavilion (photo 1 silhouette)
t.box(0,0,15.65,16.7,4.6,3.6,mat="terra"); t.pyramid(0,0,3.4,2.8,16.7,17.6,mat="terra")
finish(b=b,ref=REF,az=AZ,eave=10.8,total=17.6,
 evidence=["Text: rhomboid stucco theatre, diagonal terra-cotta pavilion 3 levels, semicircular window, arched recesses, balcony/finials, 5-bay commercial section, clay tile roofs, blank auditorium mass",
           "Photo viewed: 1926 N elevation ornate pavilion+marquee, shops, blank E auditorium wall"],
 gaps=["Churrigueresque ornament reduced to arches/cornices/finials; vertical sign not modeled"],
 mismatch=None)
