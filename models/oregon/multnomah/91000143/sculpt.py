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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2012eda3-ac9d-4299-8905-5b8c0015bb48','version':1,
  'outline':[[-122.6991202,45.5105406],[-122.6990982,45.5105831],[-122.6993809,45.510656],[-122.6994416,45.5105335],[-122.6992953,45.5104961],[-122.6993134,45.5104615],[-122.6991756,45.510426],[-122.6991381,45.5104991],[-122.6991845,45.510512],[-122.6991652,45.5105515],[-122.6991202,45.5105406]]},
]
footprints.use(FOOTPRINTS, name='Ball--Ehrman House')
from _oregon_helpers import panels, band, T
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="91000143"; AZ=215
# Evidence: 1923 A.E. Doyle English Cottage, 2.5 story, rough-cast stucco,
# wood-shingle simulated-thatch I-shaped clipped-gable roof: central E-W gable
# intersected at both ends by clipped gables, east N-S gable sweeps to 1st
# story over patio, rolled eaves on beam brackets, shed dormers E(2)+S(1)
# in roof contour, prominent west-end stucco chimney w/ clay pots + 2 south
# chimneys, multi-pane/diamond casements flush, brick sills, formal north
# front w/ central porch (rolled/eyebrow thatch roof, square posts, arched
# door+sidelights), south central semicircular bay, east/south patios.
# Footprint axis U=-20deg (north edge1); V=north-ish.
b=B(REF,wall=(0.76,0.68,0.55),roof=(0.40,0.34,0.27),trim=(0.85,0.80,0.68),accent=(0.48,0.30,0.22))
b.colors["brick"]=(0.52,0.32,0.24); b.colors["stone"]=(0.66,0.62,0.55)
b.walls(5.1,mat="wall")
band(b,0,0.7,"stone",0.08)
_yaw=math.radians(-20); _U=(math.cos(_yaw),math.sin(_yaw)); _V=(-_U[1],_U[0])
# footprint in U/V: u -15.9..7.9, v -8.9..9.5 rel centroid -> centre u=-4,v=0.3
t=T(b,b.cx-4*_U[0]+0.3*_V[0],b.cy-4*_U[1]+0.3*_V[1],-20)
# rolled-eave roof: 2-segment slopes (steep upper, shallow rolled lower)
def slope(vsign,u0,u1):
    # profile (v,h): ridge 0/8.6, mid 4.2/6.9, roll 6.8/5.6, eave 8.6/5.0
    prof=[(0,8.6),(4.4,6.95),(6.9,5.55),(8.7,5.0)]  # INDEP iter3 eave pulled to wall line (rolled, flush per text)
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        b.quad("roof",t.P(u0,vsign*v0,h0),t.P(u1,vsign*v0,h0),t.P(u1,vsign*v1,h1),t.P(u0,vsign*v1,h1))
slope(1,-10.9,10.9); slope(-1,-10.9,10.9)
# clipped end gables: stucco gable walls + clipped roof caps at u=+-10.5
for sgn in (-1,1):
    u=sgn*10.9
    b.tri("wall",t.P(u,-6.9,5.1),t.P(u,6.9,5.1),t.P(u,0,8.35))
    # clip: small sloped cap from ridge end down/out
    b.quad("roof",t.P(u,0,8.6),t.P(u+sgn*2.0,0,7.1),t.P(u+sgn*2.0,4.4,5.25),t.P(u,6.9,5.45))
    b.quad("roof",t.P(u+sgn*2.0,0,7.1),t.P(u,0,8.6),t.P(u,-6.9,5.45),t.P(u+sgn*2.0,-4.4,5.25))
# east sweep-down over patio (text): lower roof plane east end south/east
b.quad("roof",t.P(10.5,-9.2,4.6),t.P(13.6,-6.4,3.2),t.P(13.6,-0.5,3.2),t.P(10.5,0.5,4.6))  # shrunk render1: sweep read as huge wing
# north porch centre: rolled thatch slab, square posts, arched door
t.box(0,9.5,3.15,3.55,6.6,2.6,"roof")  # INDEP wider north porch
t.box(0,10.3,3.55,3.95,4.6,1.3,"roof")   # eyebrow roll
for du in (-2.9,2.9): t.box(du,10.5,0,3.15,0.48,0.48,"trim")
t.panel(0,9.25,0,1,0.05,2.75,w=1.35,mat="door",arch=True)
# south semicircular bay (prism rooted in south wall)
bay=t.pt(0,-9.1); H.prism(b,bay[0],bay[1],2.35,0,5.1,mat="wall",n=14)
H.cone(b,bay[0],bay[1],2.6,5.1,6.15,mat="roof",n=14)
for _du in (-1.5,0,1.5): t.panel(_du,-11.35,0,-1,1.15,2.9,w=1.05)  # INDEP semicircular bay windows
# windows: north formal bands, south, ends; brick sills via trim panels
panels(b,1,7,1.15,2.85,w=1.35); panels(b,1,7,3.55,4.95,w=1.25)
panels(b,3,4,1.15,2.85,w=1.25); panels(b,5,4,1.15,2.85,w=1.25)
panels(b,3,4,3.55,4.95,w=1.15); panels(b,5,4,3.55,4.95,w=1.15)
panels(b,2,3,1.2,2.9,w=1.2); panels(b,2,3,3.6,5.0,w=1.1)
panels(b,6,2,1.2,2.9,w=1.1); panels(b,0,2,3.6,5.0,w=1.0)
# attic pairs in end gables
for sgn in (-1,1):
    for dv in (-1.6,1.6): t.panel(sgn*10.95,dv,sgn,0,6.15,7.35,w=0.95)
# shed dormers east(2, on east slope/end) + south(1) in roof contour
for du,dv,h in [(0,-7.7,5.85)]:  # south shed dormer; east dormers below on east end
    t.box(du,dv,h,h+1.05,2.3,1.7,"wall"); t.box(du,dv,h+1.05,h+1.3,2.6,2.0,"roof")
    t.panel(du,dv+(0.88 if dv>0 else -0.88),0,1 if dv>0 else -1,h+0.18,h+0.9,w=1.5)
for dv in (-3.4,2.8):  # east shed dormers in clipped-gable contour
    t.box(12.3,dv,5.55,6.5,1.7,2.1,"wall"); t.box(12.3,dv,6.5,6.75,2.0,2.4,"roof")
    t.panel(13.2,dv,1,0,5.7,6.35,w=1.3)
# chimneys: prominent west end + two south, clay pots
wpt=t.pt(-11.9,0); b.box("wall",wpt[0],wpt[1],0,9.35,1.05,1.05,yaw=t.yaw)  # INDEP slimmer chimneys
for dx in (-0.32,0.32): b.box("brick",wpt[0]+dx,wpt[1],9.35,9.85,0.34,0.34)
for du in (-5.5,6.0):
    p=t.pt(du,-8.0); b.box("wall",p[0],p[1],4.6,8.9,0.78,0.78,yaw=t.yaw)
    b.box("brick",p[0],p[1],8.9,9.35,0.4,0.4)
finish(b,5.1,9.85,
 ["Text: 1923 Doyle English Cottage 2.5-story rough stucco, wood-shingle thatch-simulating I-shaped clipped-gable roof, rolled eaves, shed dormers E2+S1, west-end + 2 south stucco chimneys w/ clay pots, flush multi-pane casements, north central porch w/ eyebrow rolled roof, south semicircular bay, east sweep-down over patio",
  "Photos viewed: north/west, north, south+east, east, south elevations; steep rolled roof dominates, ivy stucco, end gables"],
 ["Render1: east sweep read as huge wing, dormers misplaced - shrank sweep, east dormers to east end, view north front. Rolled eave approximated by 2-segment slope profile; ivy not modelled; east patio recess shown as sweep-down roof plane",
  "Garage SE is second contributing building outside footprint, not modelled"],
 az=AZ,height_note="Overture 8.6m adopted as ridge; chimney pots 9.85m, eave 5.1m (roof sweeps low per text/photos)")
