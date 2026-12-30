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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'c5a0c780-80c9-40ae-b3d1-d3c8d6ef2a6c','version':1,
  'outline':[[-122.6006245,45.3603749],[-122.6006681,45.3603955],[-122.6006896,45.3603984],[-122.6007365,45.3603514],[-122.6007127,45.3603398],[-122.6007203,45.3603326],[-122.6005537,45.3602494],[-122.6004844,45.3603205],[-122.6006152,45.3603853],[-122.6006245,45.3603749]]},
]
footprints.use(FOOTPRINTS, name='Babcock, Charles C., House')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="82001966"; AZ=215
# Evidence: 1892 Queen Anne, 2 stories+full basement, 25x55ft, rock foundation,
# shiplap siding; full gable to NW facade and either side, rear 1.5-story w/
# clipped gable; front/side/rear shed-roof porches, pedimented gable over main
# entrance, lattice base, turned posts; 1/1 sash, coloured glass top sashes;
# polygonal bay 1st-floor front, 2-story bay NE elevation, beveled bays w/
# fan-bracket canopies; fancy-butt shingles in 3 gable ends w/ flared bases,
# Eastlake ornament panels; library window SW w/ shingled hood; rear stove
# chimney corbelled cap + exterior straight-stack chimney. Photos: steep
# fish-scale shingle gables, white trim, porch right of front bay, tall chimney.
b=B(REF, wall=(0.55,0.58,0.52), roof=(0.32,0.30,0.29), trim=(0.92,0.90,0.85), accent=(0.42,0.44,0.40))
b.colors["stone"]=(0.50,0.48,0.45); b.colors["brick"]=(0.34,0.24,0.20); b.colors["shingle"]=(0.40,0.42,0.38)
t=T(b,b.cx,b.cy,-35)  # u: NW front(-6)->SE rear(12.2); v: SW(-5)->NE(4.6)
b.walls(0.95,mat="stone")                       # rock foundation
b.walls(6.1,0.9)                                # footprint-rooted shiplap walls
t.box(-1.2,4.72,5.85,6.18,10.8,0.3,"trim"); t.box(-1.2,-5.12,5.85,6.18,10.8,0.3,"trim")  # eave frieze, front block only
# rear 1.5-story portion: lower overlay walls + clipped-gable roof
t.box(8.3,-0.2,0.9,4.85,8.6,10.0,"wall")
t.hip(8.3,-0.2,8.8,10.2,4.85,7.45,over=0.5)    # clipped gable rear, covers wall top
# main front block roofs: front gable (ridge along u) + cross gables both sides
t.gable(-1.2,-0.2,10.6,9.9,6.1,9.5,axis="u",over=0.4,gable_mat="shingle")
t.gable(0.4,-0.2,9.9,7.6,6.1,9.3,axis="v",over=0.4,gable_mat="shingle")
# shingle gable ornament band on front gable
for dv in range(-5,6): t.box(-6.55,-0.2+dv*0.52,6.35,6.72,0.25,0.34,"trim")  # independent review: segmented Eastlake ornament band, not blank bar
for v in (-2.9,2.5): t.panel(-6.15,v,-1,0,4.35,5.95,0.95,"glass")  # front 2nd-floor sash (photo)
t.panel(-6.6,-0.2,-1,0,6.9,8.3,1.0,"glass")     # front gable window
for v,sgn in [(4.75,1),(-5.15,-1)]:
    t.panel(0.4,v,0,sgn,6.9,8.2,0.95,"glass")   # side gable windows
# front porch (NW, u=-6): shed roof, pediment over entrance, turned posts, lattice
t.box(-7.1,0.9,0.25,0.85,2.2,6.4,"accent")      # lattice base/platform
for v in (-1.9,0.9,3.7):
    H.prism(b,*t.pt(-8.05,v),0.11,0.85,3.35,mat="trim",n=8)
b.quad("roof",t.P(-6.0,-2.4,3.75),t.P(-6.0,4.2,3.75),t.P(-8.35,4.2,3.3),t.P(-8.35,-2.4,3.3))
b.tri("accent",t.P(-8.35,-0.6,3.3),t.P(-8.35,2.4,3.3),t.P(-8.35,0.9,4.45))  # porch pediment
t.panel(-6.15,0.9,-1,0,0.9,3.15,1.15,"door")    # main entrance
t.panel(-6.15,3.3,-1,0,1.5,3.2,0.95,"glass")
# polygonal bay 1st-floor front (SW part of facade) w/ canopy
bx,by=t.pt(-6.7,-3.3); H.prism(b,bx,by,1.55,0.9,3.6,mat="wall",n=6,phase=0.5)
H.cone(b,bx,by,1.85,3.6,4.35,mat="roof",n=6,phase=0.5)
t.panel(-8.15,-3.3,-1,0,1.45,3.25,1.05,"glass")
# two-story bay NE elevation
t.box(0.4,5.15,0.9,6.0,3.6,1.5,"wall"); t.slab(0.4,5.15,4.1,2.0,6.25,"roof")
for h in (1.5,4.35): t.panel(0.4,5.95,0,1,h,h+1.65,1.5,"glass")
# side porch SW + rear porch shed roofs
for cu,cv,su,sv in [(3.2,-5.9,4.6,1.9),(11.2,-2.6,2.0,4.2)]:
    t.box(cu,cv,0.25,0.8,su,sv,"accent"); t.slab(cu,cv,su+0.4,sv+0.4,3.35,"roof",thick=0.18)
    for du,dv in [(-su/2+0.2,-sv/2+0.2),(su/2-0.2,-sv/2+0.2),(-su/2+0.2,sv/2-0.2),(su/2-0.2,sv/2-0.2)]:
        H.prism(b,*t.pt(cu+du,cv+dv),0.10,0.8,3.2,mat="trim",n=8)
# windows both floors, long sides + rear (1/1 tall sash)
for v,sgn in [(4.7,1),(-5.1,-1)]:
    for u in (-4.2,-1.6,2.6,5.2):
        t.panel(u,v,0,sgn,1.55,3.35,0.92,"glass"); t.panel(u,v,0,sgn,4.35,5.95,0.92,"glass")
    for u in (7.6,10.2): t.panel(u,v,0,sgn,1.55,3.2,0.92,"glass")
t.panel(12.35,-0.2,1,0,1.6,3.3,0.95,"glass"); t.panel(12.35,2.2,1,0,3.6,4.9,0.85,"glass")
# library window SW w/ shingled hood
t.panel(-3.2,-5.25,0,-1,1.35,3.45,1.5,"glass"); t.slab(-3.2,-5.55,2.1,0.85,3.75,"roof",thick=0.22)
# chimneys: rear corbelled + exterior straight stack near front gable (photo)
t.box(9.8,1.8,5.2,8.6,0.85,0.85,"brick"); t.box(9.8,1.8,8.35,8.75,1.1,1.1,"brick")
t.box(-2.6,-4.55,0,9.7,0.55,0.55,"brick")
finish(b,6.1,9.7,
 ["Text: 1892 Queen Anne 2-story+basement 25x55ft rock foundation shiplap; full gable to facade+either side, rear 1.5-story clipped gable; shed porches front/side/rear w/ pedimented entrance gable, lattice, turned posts; polygonal front bay, 2-story NE bay, fan-bracket canopies; fancy-shingle gable ends; library window shingled hood; rear+exterior chimneys",
  "Photos viewed: steep fish-scale shingle front gable w/ ornament band, white trim, front porch+pediment, beveled bay w/ canopy, long side elevation w/ cross gable, lower rear wing, tall dark chimney"],
 ["Siding colour inferred (B&W photos; medium grey-green w/ white trim); cross-gable positions from photos/text, footprint includes porches/bays so plan is footprint-rooted not 25x55 rectangle"],
 az=AZ,height_note="Overture heightM 7.0 below steep gable ridge in photos - overridden; eave 6.1, ridge 9.5, chimney 10.0")
