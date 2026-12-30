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
 {'gersId':'cfb5a462-5a99-44b5-b44e-7ac8ed59e7cd','version':1,
  'outline':[[-122.6258802,45.5118024],[-122.62588,45.5118841],[-122.6259679,45.5118843],[-122.6259676,45.5119656],[-122.6259968,45.5119656],[-122.625997,45.5118844],[-122.6260814,45.5118846],[-122.6262535,45.5118848],[-122.6262538,45.5118029],[-122.6258802,45.5118024]]},
]
footprints.use(FOOTPRINTS, name='Frances Building and Echo Theater')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="93001566"; AZ=145  # Hawthorne north facade, photo 1 viewpoint
# HELD fragment footprint: queue polygon 286m2 = 29x9m strip + 2.2m spur,
# vs text Frances 95x57ft (29x17.4m, 2-story, Hawthorne/north front) +
# Echo Theater 43ft frontage on 37th/east, 95ft deep, 1-story hip roof.
# Sculpt true combined form aligned to footprint E-W extent/east edge; held.
# Text/photos: cream face brick street fronts, rusticated piers to head of
# 1st-floor openings, belt course at 2nd-floor sills (continues across
# theater), dentil wood/sheet-metal cornice on 2-story part, flat built-up
# roof Frances, composition-shingle hip theater roof w/ 2 louvered dormers
# on 37th slope, 4 storefronts Hawthorne, irregular 2nd-floor double-hung
# windows, arched theater entrance w/ bulb sockets near centre of Frances.
b=B(REF, wall=(0.82,0.74,0.60), roof=(0.35,0.32,0.29), trim=(0.88,0.81,0.68), accent=(0.70,0.60,0.46))
cx=-4.0; east=10.6; west=-18.6
# Frances: x west..east, y -8.1..9.3 (17.4 deep), h 7.6
b.box("wall",cx,0.6,0,7.6,29.2,17.4)
b.box("accent",cx,9.32,0,3.3,29.2,0.18)        # rusticated north piers zone
b.box("trim",cx,9.36,4.15,4.45,29.3,0.22)      # belt course at sills
b.box("trim",cx,9.38,7.15,7.65,29.4,0.30)      # dentil cornice
b.box("roof",cx,0.6,7.6,7.88,29.2,17.4)  # indep review: flat built-up slab (was painter-artifact quad merging w/ theater hip)
b.box("trim",cx,9.35,7.6,8.0,29.4,0.25)
# Echo Theater: south of Frances, same E-W depth, 13.1 wide, 1-story hip
b.box("wall",cx,-14.65,0,4.6,29.2,13.1)
b.box("trim",east+0.06,-14.65,4.15,4.45,0.22,13.1)  # belt continues (east)
hip_prism(b,cx,-14.65,29.2,13.1,4.6,7.05,over=0.35,ridge_frac=0.55)  # indep review: ridge below Frances cornice (photo 2)
for dy in (-17.5,-11.8):                        # 2 louvered dormers, 37th/east slope, facing east
    dormer(b,east-1.6,dy,4.95,w=1.5,d=1.9,h=1.5,yaw=-math.pi/2)  # indep review: was facing west
# Hawthorne storefronts (4) + arched theater entrance near centre
for k,x in enumerate([-15.5,-9.5,2.5,7.5]):
    b.box("trim",x,9.45,0.05,3.25,3.5,0.16); b.box("glass",x,9.52,0.25,2.65,3.15,0.16); b.box("accent",x,9.52,2.7,3.2,3.15,0.16)  # indep review: piers+transom, was full glass
b.box("accent",-3.2,9.45,0.05,3.55,2.3,0.18)
b.box("door",-3.2,9.55,0.05,2.9,1.7,0.16)      # arched entry (arch simplified)
prism(b,-3.2,9.55,1.0,2.9,3.55,mat="accent",n=12)
# irregular 2nd-floor windows north; east windows both parts
for x in [-16,-13,-9.8,-6.5,-3.2,0.2,3.6,7.0,9.3]:
    b.box("trim",x,9.42,4.6,6.7,1.15,0.16); b.box("glass",x,9.50,4.7,6.6,0.95,0.16)
for y in [-4,0.6,5.2]:
    for h0 in (1.1,4.6):
        b.box("trim",east+0.08,y,h0,h0+1.9,0.16,1.1); b.box("glass",east+0.15,y,h0+0.1,h0+1.8,0.16,0.9)
b.box("door",east+0.12,-14.65,0.05,2.7,0.18,1.4)  # theater street door east
b.box("glass",east+0.12,-18.5,0.8,3.2,0.18,2.6)
finish(b,7.6,7.95,
 ["Text S.7: Frances 2-story 95x57ft Hawthorne front + Echo Theater 1-story 43ft 37th frontage/95ft deep, cream face brick, rusticated piers, sill belt course continuing across theater, dentil cornice, flat Frances roof, hip theater roof w/ 2 louvered dormers, 4 storefronts, irregular 2nd-floor windows, arched theater entrance",
  "Photos 1-4 viewed: long cream-brick north facade, east facade w/ hip theater roof+dormers, rusticated storefront piers, arched entry detail",
  "FOOTPRINT FRAGMENT: queue polygon 286m2 (29x9m strip+spur) vs ~890m2 combined text plan; true form aligned to footprint width/east edge"],
 ["Held for rematch to full Frances+Echo footprint; not publishable as sited on fragment",
  "Arched entry arch simplified to prism cap; storefront alteration state per 1993 photos"],
 held=True, held_reason="Footprint fragment: Overture polygon 286 m2 is only a strip of the 95x57 ft Frances Building and omits most of it and the Echo Theater (~890 m2 combined); true form sculpted, held for rematch",
 mismatch={"footprintAreaM2":286,"expectedAreaM2":890,"note":"strip+spur fragment"},
 az=AZ, height_note="No Overture height; Frances eave 7.6 (2-story), theater hip ridge 7.4 from text/photos")
