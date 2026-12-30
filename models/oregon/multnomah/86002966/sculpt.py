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
 {'gersId':'8e270057-60c4-4e59-bd92-e910a413bc1a','version':1,
  'outline':[[-122.6911852,45.5241182],[-122.6911758,45.5239035],[-122.6911295,45.5239045],[-122.6911148,45.5238922],[-122.6910806,45.5238913],[-122.6910679,45.5239045],[-122.6910685,45.5239773],[-122.6909331,45.5239782],[-122.690929,45.5239096],[-122.690917,45.523896],[-122.6908794,45.523896],[-122.6908687,45.5239087],[-122.6908084,45.5239115],[-122.690813,45.5240003],[-122.6907983,45.5240008],[-122.6908023,45.5240506],[-122.6908164,45.5240501],[-122.6908197,45.5241257],[-122.6909317,45.5241224],[-122.6909317,45.5241032],[-122.691088,45.524099],[-122.6910893,45.5241196],[-122.6911852,45.5241182]]},
]
footprints.use(FOOTPRINTS, name='Belle Court Apartments')
from _oregon_helpers import T
from _oregon_tranche1_helpers import panels
from _oregon_finish import finish
REF="86002966"; AZ=15
# Evidence: Text Sec.7 read + Photos viewed (c.1911 principal facade, south,
# entry detail, west). 1912 Ellis Lawrence Jacobethan, 4 stories + basement,
# U-plan wings south around entry forecourt (35ft), perimeter 92x79ft,
# ~50ft to castellated brick parapet, flat roof concealed, tapestry red
# brick S/W with cast-stone trim, common brick plain N/E, oriel/projecting
# bays, stone mullions, elaborately framed central entrance in recess,
# drip molds between floors. Footprint is the U exactly.
b=B(REF, wall=(0.52,0.30,0.24), roof=(0.36,0.34,0.32), trim=(0.82,0.78,0.68),
    accent=(0.42,0.26,0.21))
b.colors.update({"glass":(0.30,0.38,0.42),"stone":(0.62,0.58,0.50)})
EAVE=14.4
b.walls(EAVE,mat="wall")
b.walls(1.1,0.0,mat="stone")                    # striated concrete base
# segmented flat roof over north block + wings (fan roof would fill court)
t0=T(b,0,0,0)
t0.slab(-1.5,6.2,29.5,16.2,EAVE-0.3,mat="roof")
t0.slab(-11.6,-6.0,9.2,9.6,EAVE-0.3,mat="roof")
t0.slab(8.2,-5.6,10.2,8.8,EAVE-0.3,mat="roof")
b.walls(EAVE+0.05,EAVE-0.35,mat="wall",pts=b._offset(0.18))  # parapet
# castellated parapet: merlons along south wing ends + west edge
t=T(b,0,0,0)
for x in range(-15,14,2):
    if -7 < x < 4: continue
    t.box(x,-10.6,EAVE-0.1,EAVE+0.55,0.9,0.35,"wall")
for y in range(-9,14,2): t.box(-16.0,y,EAVE-0.1,EAVE+0.55,0.35,0.9,"wall")
for x in range(-15,13,2): t.box(x,13.9,EAVE-0.1,EAVE+0.4,0.9,0.35,"wall")
# drip-mold bands: offset wall rings at floor lines (segmented via walls)
for h in (3.9,7.2,10.5):
    b.walls(h+0.28,h,mat="trim",pts=b._offset(0.10))
# oriel bays: south wing fronts + west facade, 3 levels, stone mullions
def oriel(x,y,nu,nv):
    for fl in range(3):
        h0=2.0+fl*3.35
        t.box(x+nu*0.45,y+nv*0.45,h0,h0+2.5,2.6 if nv else 1.0,1.0 if nv else 2.6,"wall")
        t.panel(x+nu*0.98,y+nv*0.98,nu,nv,h0+0.25,h0+2.25,w=1.9)
        t.box(x+nu*0.5,y+nv*0.5,h0+2.5,h0+2.72,2.9 if nv else 1.15,1.15 if nv else 2.9,"trim")
oriel(-11.8,-10.9,0,-1); oriel(8.0,-10.9,0,-1)
oriel(-16.1,7.0,-1,0); oriel(-16.1,-3.0,-1,0)
# windows by footprint edge: west long edge1, south wings, court, north/east plain
# edge indices from footprint_pts order (see queue geometry)
for fl in range(4):
    h0=1.7+fl*3.3; h1=h0+1.9
    panels(b,0,6,h0,h1,w=1.05)        # west facade
    panels(b,19,4,h0,h1,w=1.0); panels(b,17,3,h0,h1,w=1.0); panels(b,21,2,h0,h1,w=1.0)  # north plain
    panels(b,12,3,h0,h1,w=1.0); panels(b,16,2,h0,h1,w=1.0)  # east plain
    panels(b,5,2,h0,h1,w=1.0); panels(b,7,2,h0,h1,w=1.0)    # court inners
    panels(b,6,3,h0,h1,w=1.0)        # court back (entry wall)
# elaborately framed entrance centre of court back wall (y=-1.85)
t.box(-1.9,-2.05,0,4.3,2.6,0.5,"trim")
t.panel(-1.9,-2.32,0,-1,0.05,3.5,w=1.6,arch=True,mat="door")
b.tri("trim",t.P(-3.5,-2.35,4.3),t.P(-0.3,-2.35,4.3),t.P(-1.9,-2.35,5.3))
finish(b,EAVE,EAVE+0.55,
 ["Text Sec.7: 1912 Jacobethan 4 stories+basement, U-plan wings south around 35ft entry forecourt, 92x79ft, ~50ft castellated parapet, flat roof, tapestry red brick S/W cast-stone trim, plain common brick N/E, oriels, stone mullions, drip molds, framed central entrance",
  "Photos viewed: dark red brick U block, white stone-trimmed oriel bays, arched entry in court, castellated parapet"],
 ["Oriel polygonal plan simplified to rectangular projecting bays with stone caps; brick bond patterns not modelled",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Parapet 14.4m vs text ~50ft (15.2m incl basement exposure); Overture heightM 13.9")
