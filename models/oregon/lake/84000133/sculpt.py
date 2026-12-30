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
 {'gersId':'df937006-4d14-4716-b78f-198c93fefc40','version':1,
  'outline':[[-120.3444127,42.1897108],[-120.3447835,42.1897091],[-120.3447824,42.1895853],[-120.3444117,42.1895871],[-120.3444127,42.1897108]]},
]
footprints.use(FOOTPRINTS, name='Bailey and Massingill Store')
from _oregon_helpers import T, panels, band
import _oregon_tranche1_helpers as H
from _oregon_finish import finish
REF="84000133"; AZ=232
# Evidence: 1900 general store 44x96ft, oriented west; eastern 22.5ft bearing-
# wall brick (common bond, arched brick window openings, mezzanine/vault),
# remainder single-story pine balloon frame sheathed S+W in embossed sheet
# metal imitating rough ashlar; modest Italianate cornice, centered title
# crest (missing) + urn finials (missing); display windows replaced, double
# entrance doors probably original, diagonal entrance bay, single-light
# transoms, canopy (orig metal fire awning); tarred flat roof sloping to rear,
# covered central skylight. Photos: tall west false-front w/ sign band,
# transom row, canopy, big display windows, long embossed-metal south wall,
# lower brick east end.
b=B(REF, wall=(0.72,0.70,0.66), roof=(0.36,0.34,0.32), trim=(0.88,0.85,0.79), accent=(0.50,0.47,0.42))
b.colors["brick"]=(0.58,0.34,0.27); b.colors["metal"]=(0.76,0.74,0.70)
t=T(b,b.cx,b.cy,0)  # x -15.3(west front)..15.3(east), y -6.9..6.9
b.walls(5.55,mat="metal")                       # footprint-rooted frame/metal body
# east brick section (22.5ft=6.9m)
for _pts in [[t.pt(8.4,-6.9),t.pt(15.3,-6.9)],[t.pt(15.3,-6.9),t.pt(15.3,6.9)],[t.pt(15.3,6.9),t.pt(8.4,6.9)]]:
    b.walls(5.95,0,"brick",_pts+[_pts[0]])  # exterior brick faces only (no interior W wall/top fan)
for x in (10.2,13.4):
    t.panel(x,-7.0,0,-1,1.7,4.1,1.05,"glass",arch=True)
    t.panel(x,7.0,0,1,1.7,4.1,1.05,"glass",arch=True)
t.panel(15.4,0,1,0,1.7,4.1,1.1,"glass",arch=True)
t.panel(15.4,-3.6,1,0,0.05,2.9,1.15,"door",arch=True)
# embossed-metal panel seams south/north long walls
for x in range(-14,9,2):
    t.box(x,-6.96,0.3,5.3,0.14,0.1,"accent"); t.box(x,6.96,0.3,5.3,0.14,0.1,"accent")
band(b,5.25,5.62,"trim",0.16)                   # Italianate cornice
# flat roof sloping to rear (west high -> east low) + covered skylight
# independent review: one flat roof sloping to rear over frame+brick (no floating brick slab/gap); covered skylight is a low curb
b.quad("roof",t.P(-15.5,-7.1,6.05),t.P(-15.5,7.1,6.05),t.P(15.5,7.1,5.72),t.P(15.5,-7.1,5.72))
t.box(-2,0,5.88,6.14,5.5,3.2,"accent"); t.box(-2,0,6.14,6.24,5.9,3.6,"trim")
# west false-front parapet + cornice + sign band + title crest
t.box(-15.45,0,3.9,7.35,0.55,13.9,"metal")
t.box(-15.55,0,7.35,7.68,0.85,14.3,"trim")      # cornice cap
t.box(-15.78,0,5.55,6.75,0.18,10.5,"accent")    # sign band (lettering not modelled)
t.box(-15.5,0,7.68,8.25,0.5,3.6,"metal")        # centered title crest
for y in (-6.55,6.55): H.prism(b,*t.pt(-15.55,y),0.32,7.68,8.25,mat="trim",n=8)  # corner finial bases
# storefront: display windows, transom row, canopy, diagonal central entrance
for y in (-4.05,4.05):
    t.panel(-15.45,y,-1,0,0.45,3.15,5.5,"glass")
for y in (-5.5,-3.3,-1.1,1.1,3.3,5.5):
    t.panel(-15.45,y,-1,0,3.32,3.95,1.95,"glass")   # single-light transoms
t.box(-16.35,0,3.92,4.22,1.9,14.1,"accent")     # canopy / fire awning
for y in (-6.2,-4.05,-1.9,1.9,4.05,6.2): t.box(-15.62,y,0.45,3.15,0.14,0.14,"trim")  # display-window mullions (photo)
for y in (-6.6,6.6): H.prism(b,*t.pt(-17.15,y),0.09,0,3.98,mat="accent",n=8)
# diagonal entrance bay: angled door panels recessed at centre
for sgn in (-1,1):
    x,y=t.pt(-15.95,sgn*0.95)
    b.box("door",x,y,0.05,3.15,1.25,0.14,yaw=sgn*math.radians(38))
t.panel(-15.45,0,-1,0,0.05,3.15,1.7,"door")
# south freight entrance (text) + small windows north
t.panel(4.5,-7.0,0,-1,0.05,3.3,2.2,"accent")
for x in (-10,-4,2): t.panel(x,7.0,0,1,2.0,3.9,1.1,"glass")
finish(b,5.55,8.25,
 ["Text: 1900 store 44x96ft oriented west; east 22.5ft bearing-wall brick common bond arched openings (mezzanine/vault); remainder 1-story pine frame, S+W embossed sheet metal imitating ashlar; Italianate cornice, title crest+urn finials missing; diagonal entrance bay, double doors, transoms, canopy/fire awning; tarred flat roof sloping rear, covered central skylight; south freight entrance",
  "Photos viewed: tall west false-front, sign band, transom row, canopy, large display windows flanking central entrance, long embossed-metal south wall, lower brick east end"],
 ["North wall material not stated - embossed metal continued, labelled; sign lettering not modelled (no photo textures); crest/finials restored in form though missing at nomination"],
 az=AZ,height_note="No Overture heightM; single-story store w/ tall false front from photos, eave 5.55, crest 8.25")
