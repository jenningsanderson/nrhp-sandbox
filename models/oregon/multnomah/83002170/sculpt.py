# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'a3bc7b09-3b12-488c-9640-92bbab8d1627','version':1,
  'outline':[[-122.6796004,45.5197238],[-122.6795313,45.5198524],[-122.6799003,45.5199498],[-122.6799694,45.5198212],[-122.6796004,45.5197238]]},
]
footprints.use(FOOTPRINTS, name='Berg, Charles F., Building')
from _oregon_helpers import T
from _oregon_finish import finish
REF="83002170"; AZ=100
# Evidence: Text Sec.7 read + Photos viewed (1930 facade, display windows).
# Charles F. Berg Building 1929-30 Moderne/Art Deco remodel, 3 stories,
# 50x100ft lot, east facade Broadway in 3 major bays (central entrance +
# flanking) divided by continuous streamline pilasters, black+cream terra
# cotta with gold accent, cream spandrels peacock/sunburst motifs, marble
# upper panels, zigzag parapet, large display windows segmental-arched
# bronze grille toplights, steel industrial upper windows, fire escape
# north bay. Footprint rect 30.7x15.2m = lot exactly; facade is +u end.
b=B(REF, wall=(0.78,0.72,0.62), roof=(0.40,0.38,0.35), trim=(0.16,0.15,0.15),
    accent=(0.85,0.68,0.30))
b.colors.update({"cream":(0.90,0.84,0.70),"black":(0.13,0.12,0.12),
                 "glass":(0.36,0.44,0.46),"brick":(0.60,0.48,0.40)})
# u=ESE toward Broadway facade, v=NNE; origin footprint centre
t=T(b,-2.3,2.5,-21)
SU,SV=30.5,15.0; TOP=15.6
t.walls(0,0,SU,SV,TOP,mat="brick")                    # plain side/rear walls
t.slab(0,0,SU-0.8,SV-0.8,TOP+0.12,mat="roof")
# east facade skin: black terra cotta frame, cream spandrels
t.box(SU/2+0.16,0,0,TOP,0.36,SV,"black")
for v in (-7.1,-2.5,2.5,7.1):                        # streamline pilasters
    t.box(SU/2+0.42,v,0,TOP+0.25,0.34,0.85,"black")
    t.box(SU/2+0.60,v,TOP-0.9,TOP+0.45,0.16,0.30,"accent")  # gold cap
for h0,h1 in [(4.9,6.1),(9.7,10.9),(14.2,15.6)]:     # cream spandrel bands
    t.box(SU/2+0.36,0,h0,h1,0.22,SV-0.6,"cream")
# zigzag parapet ornament (gold diamonds on black)
for k in range(9):
    v=-6.4+k*1.6
    b.tri("accent",t.P(SU/2+0.52,v-0.55,15.05),t.P(SU/2+0.52,v+0.55,15.05),t.P(SU/2+0.52,v,15.65))
# storefront: display windows flanking central entrance, arched toplights
for v in (-4.8,4.8):
    t.panel(SU/2+0.36,v,1,0,0.35,3.9,w=3.9)
    t.panel(SU/2+0.36,v,1,0,4.0,4.85,w=3.9,arch=True,mat="accent")
t.panel(SU/2+0.36,0,1,0,0.05,4.1,w=2.4,mat="door")
t.panel(SU/2+0.36,0,1,0,4.2,4.9,w=2.4,arch=True,mat="accent")
# upper industrial windows 3 bays x 2 floors, subdivided
for h0,h1 in [(6.4,9.5),(11.2,14.0)]:
    for v in (-4.8,0,4.8):
        t.panel(SU/2+0.36,v,1,0,h0,h1,w=3.7)
        for dv in (-1.23,0,1.23): t.box(SU/2+0.52,v+dv,h0,h1,0.10,0.14,"black")
        t.box(SU/2+0.52,v,(h0+h1)/2,(h0+h1)/2+0.14,0.10,3.7,"black")
# fire escape north bay (+v side of facade, text/photo)
for h in (6.2,11.0):
    t.slab(SU/2+1.05,4.8,1.5,4.2,h,mat="black",thick=0.10)
for v in (3.0,6.6): t.box(SU/2+1.7,v,5.0,14.2,0.09,0.09,"black")
# side/rear sparse windows
for u in (-11,-5,1,7):
    t.panel(u,SV/2,0,1,6.4,9.5,w=1.4); t.panel(u,-SV/2,0,-1,6.4,9.5,w=1.4)
    t.panel(u,SV/2,0,1,11.2,14.0,w=1.4); t.panel(u,-SV/2,0,-1,11.2,14.0,w=1.4)
t.panel(-SU/2,0,-1,0,0.05,3.0,w=1.4,mat="door")
finish(b,TOP,TOP+0.45,
 ["Text Sec.7: 1929-30 Moderne 3-story Berg Building 50x100ft, east Broadway facade 3 bays streamline pilasters, black+cream terra cotta gold accent, cream Art Deco spandrels, zigzag parapet, display windows segmental-arched bronze toplights, steel industrial upper windows, fire escape north bay",
  "Photos viewed: dark-framed 3-bay facade, tall display glass, gridded upper windows, fire escape"],
 ["Peacock/sunburst spandrel motifs simplified to cream bands + gold zigzag parapet; party-wall sides given sparse windows (undocumented elevations labelled)",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Top 15.6m, Overture heightM 16.4 (parapet/fire escape)")
