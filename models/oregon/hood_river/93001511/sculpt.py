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
 {'gersId':'0ea072eb-650e-479a-b52f-49f21b8caf09','version':1,
  'outline':[[-121.5113405,45.70922],[-121.5117284,45.7092212],[-121.5117319,45.7089522],[-121.5114439,45.7089507],[-121.5113423,45.7089502],[-121.5113411,45.7091372],[-121.5113405,45.70922]]},
]
footprints.use(FOOTPRINTS, name='Mt. Hood Hotel Annex')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="93001511"; AZ=-40
# Evidence: text+photos viewed. 1911-12 Commercial Style, 100x100ft square,
# red brick common bond, 3 stories+full basement (2 visible south due slope),
# 5 bays brick piers, deep wooden cornice S+E, parapet recessed stucco panels,
# roof slopes W->E around 14x40ft courtyard, corbelled chimney east end,
# upper 1/1 sash single/tripartite alternating, corbelled beltcourse,
# south storefronts w/ transoms, east tall 2-story lobby windows.
# Edges: 0=N 1=W 2,3=S 4,5=E
b=B(REF, wall=(0.55,0.28,0.20), roof=(0.35,0.33,0.30), trim=(0.82,0.76,0.66), accent=(0.42,0.22,0.16))
b.colors["stone"]=(0.62,0.58,0.52)
b.walls(1.4, mat="stone")            # exposed basement/foundation
b.walls(10.6, 1.4, mat="wall")       # red brick upper
band(b,4.9,5.25,"accent",0.12)       # corbelled beltcourse
band(b,9.7,10.6,"trim",0.35)         # deep cornice S/E (all round, photo parapet)
band(b,10.6,11.7,"wall",0.05)        # brick parapet
# recessed stucco parapet panels on S+E+N
for idx in (0,2,4):
    panels(b,idx,7,10.85,11.45,w=1.7,mat="trim")
# south storefronts: 5 bays, large display glass + transoms, doors
for idx,count in [(2,4),(3,1)]:
    panels(b,idx,count,0.3,3.4,w=2.6)
    panels(b,idx,count,3.6,4.6,w=2.6)
# south+east upper windows: alternating single/tripartite read as grouped panels
panels(b,2,7,5.7,8.9,w=1.15); panels(b,3,2,5.7,8.9,w=1.15)
panels(b,4,3,1.8,8.6,w=1.9)         # tall 2-story lobby windows east
panels(b,5,2,5.7,8.9,w=1.1); panels(b,5,2,2.0,4.2,w=1.1)
# north bands of 1/1 windows, 3 levels; west sparse (abuts building)
panels(b,0,8,1.9,4.2,w=1.1); panels(b,0,8,5.7,8.9,w=1.1)
panels(b,1,5,5.7,8.9,w=1.1); panels(b,1,5,2.0,4.2,w=1.1)
# sloping roof W->E around courtyard: inset flat-ish slab + courtyard well
b.box("roof",-5.3,-0.8,10.55,11.0,28.5,28.5)  # sloping roof inset behind parapet
# INDEPENDENT REVIEW fix: courtyard as dark recessed well panel flush with roof
# (was raised mass); chimney inside east parapet (was cx+12.5, outside footprint)
b.box("accent",-3.3,-0.8,10.98,11.06,12.2,4.3)  # open courtyard well 14x40ft
for sx in (-7.5,-3.3,0.9): b.box("glass",sx,-0.8,11.06,11.22,1.6,1.1)  # skylights
b.box("accent",8.2,b.cy+4,10.6,13.0,1.1,1.1)  # corbelled chimney east end, inside parapet
finish(b,10.6,13.0,
 ["Text: 1911-12 Commercial Style 100x100ft square red brick, 3 stories+basement, 5 bays, deep cornice S+E, parapet stucco panels, sloping roof around 14x40ft courtyard, chimney east, storefronts+transoms south, tall lobby windows east",
  "Photos viewed: SE corner storefronts/transoms, upper sash w/ window boxes, parapet panels, deep cornice; east tall lobby windows; north 3-story+basement bands, HOOD RIVER HOTEL sign (not modelled)"],
 ["Flat-ground model cannot show slope (2 stories S vs 3+basement N); courtyard modelled as roof mass, skylights simplified; sign omitted",
  "Render1->2: see REVIEW"],
 az=AZ, height_note="No Overture height; 10.6m eave from 3 stories+basement text/photo proportions, chimney 13.0")
