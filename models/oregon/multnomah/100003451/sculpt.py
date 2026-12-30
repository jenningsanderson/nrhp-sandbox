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
 {'gersId':'3398de09-2f29-45e5-a851-60b2d68993de','version':1,
  'outline':[[-122.6432411,45.5209504],[-122.6432414,45.5209705],[-122.6433061,45.5209706],[-122.6433063,45.5209633],[-122.6433438,45.5209627],[-122.6433415,45.5208457],[-122.6433149,45.5208307],[-122.6432108,45.5208296],[-122.6432133,45.5209114],[-122.6431907,45.5209113],[-122.6431911,45.5209509],[-122.6432411,45.5209504]]},
]
footprints.use(FOOTPRINTS, name='Blakely, Charles O. and Carie C., House')
from _oregon_helpers import T
from _oregon_tranche1_helpers import panels
from _oregon_finish import finish
REF="100003451"; AZ=215
# Evidence: Text Sec.7 read in detail; Photos PDF NOT digitized - TEXT-ONLY.
# Blakely House c.1893 Queen Anne/Stick, 2 stories, ground area 1234sqft,
# butterfly L massing SW recessed angled facade, near-cubic hip roof mass
# intersected by 3 gables W/SW/S, tongue-groove siding below fish-scale
# decorative gables, pent roof wrap, stucco brick central chimney, tall
# narrow sash colored multi-pane borders, open porch SW + 2nd porch/balcony
# under extended SW gable with bargeboard/arch, bays west+south.
# Footprint is the butterfly L with chamfered SW corner.
b=B(REF, wall=(0.78,0.70,0.58), roof=(0.34,0.31,0.29), trim=(0.92,0.88,0.80),
    accent=(0.55,0.30,0.28))
b.colors.update({"shingle":(0.66,0.56,0.44),"glass":(0.36,0.44,0.46),
                 "brick":(0.70,0.62,0.54)})
EAVE,RIDGE=6.4,10.2
b.walls(EAVE,mat="wall"); b.walls(0.7,0.0,mat="brick")
b.gable_roof(EAVE,RIDGE,axis=[0,1])                   # hip-like main mass N-S
b.walls(3.55,3.25,mat="roof",pts=b._offset(0.28))    # pent roof wrap band
t=T(b,0,0,0)
def gable_face(cx,cy,nu,nv,w=4.6):
    # decorative fish-scale gable projecting at eave, bargeboard trim
    t.box(cx+nu*0.55,cy+nv*0.55,EAVE-1.7,EAVE+0.9,w if nv else 1.3,1.3 if nv else w,"shingle")
    if nv: b.tri("shingle",t.P(cx-w/2,cy+nv*1.22,EAVE+0.9),t.P(cx+w/2,cy+nv*1.22,EAVE+0.9),t.P(cx,cy+nv*1.22,RIDGE+0.25))
    else: b.tri("shingle",t.P(cx+nu*1.22,cy-w/2,EAVE+0.9),t.P(cx+nu*1.22,cy+w/2,EAVE+0.9),t.P(cx+nu*1.22,cy,RIDGE+0.25))
    t.panel(cx+nu*1.24,cy+nv*1.24,nu,nv,EAVE-1.35,EAVE+0.55,w=1.5)
gable_face(-6.3,-2.0,-1,0)                            # west gable
gable_face(1.2,-10.0,0,-1)                            # south gable
# SW extended gable + balcony below (angled facade approximated SW corner)
s=T(b,-4.6,-8.6,-45)
s.box(0,0.4,4.6,7.3,4.8,1.4,"shingle")
b.tri("shingle",s.P(-2.4,-0.35,7.3),s.P(2.4,-0.35,7.3),s.P(0,-0.35,8.6))
s.slab(0,-1.15,4.6,2.0,4.55,mat="trim",thick=0.16)    # balcony deck
s.box(0,-2.05,4.6,5.35,4.6,0.10,"trim")
s.panel(0,0.25,0,-1,4.65,6.9,w=1.15,mat="door")
# SW open porch below, angled deck + posts + entry
s.slab(0,-1.5,5.2,2.8,0.65,mat="brick")
s.slab(0,-1.5,5.4,3.0,3.25,mat="roof",thick=0.16)
for dx in (-2.4,0,2.4): s.box(dx,-2.75,0.65,3.2,0.20,0.20,"trim")
s.box(0,-2.75,0.85,1.6,5.0,0.12,"trim")
s.panel(-0.7,0.1,0,-1,0.65,3.05,w=1.2,mat="door")
s.panel(1.3,0.1,0,-1,1.1,3.0,w=0.95)
# bays west + south, tall sash colored borders (accent trim via panels)
t.box(-6.75,1.8,0.7,3.25,1.1,3.4,"wall"); t.panel(-7.32,1.8,-1,0,1.05,3.0,w=1.9)
t.box(3.2,-10.35,0.7,3.25,3.2,1.0,"wall"); t.panel(3.2,-10.88,0,-1,1.05,3.0,w=1.9)
for fl,(h0,h1) in enumerate([(1.05,3.05),(3.85,5.95)]):
    panels(b,4,4,h0,h1,w=0.9)       # west
    panels(b,6,3,h0,h1,w=0.9)       # south
    panels(b,9,2,h0,h1,w=0.9)       # east wing
    panels(b,2,3,h0,h1,w=0.9)       # north
t.box(-0.6,-1.5,8.2,11.5,0.95,0.95,"brick")           # central chimney
t.box(-0.6,-1.5,11.2,11.5,1.2,1.2,"trim")
finish(b,EAVE,11.5,
 ["Text Sec.7 (TEXT-ONLY, photos not digitized): c.1893 Queen Anne/Stick 2st butterfly L SW angled facade, cubic hip mass 3 gables W/SW/S, fish-scale gables, pent roof, SW porch + balcony under extended gable, west/south bays, colored-border sash, central stucco chimney"],
 ["TEXT-ONLY: Photos PDF not digitized at NPS; no photo review claimed. SW angled facade approximated at chamfered footprint corner",
  "Render1->2 iteration recorded in README.md"],
 az=AZ,height_note="Eave 6.4m/ridge 10.2m 2-story Queen Anne; Overture heightM 11.3 to chimney")
