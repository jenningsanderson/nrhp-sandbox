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
 {'gersId':'7317acb7-ee0e-4e98-842b-0e7237ea5af4','version':2,
  'outline':[[-122.7927679,44.7972801],[-122.7923284,44.7972805],[-122.7923295,44.7978334],[-122.7927558,44.797833],[-122.7927552,44.7975542],[-122.792564,44.7975544],[-122.7925637,44.7974207],[-122.7927682,44.7974205],[-122.7927679,44.7972801]]},
]
footprints.use(FOOTPRINTS, name='Beauchamp Building')
from _oregon_helpers import T
from _oregon_finish import finish
REF="100004557"; AZ=150
# Evidence: Text Sec.7 read in detail; Photos PDF NOT digitized (NPS returns
# placeholder PNG) - TEXT-ONLY model, labelled. 1913 Beauchamp Building,
# 2-story pre-cast concrete block, 25x100ft, >31ft high, NE corner lot
# Third Ave (east, 25ft) / High St (north, 100ft). Ground: plate glass +
# tall transoms east+north, 3 entries (east retail, lobby, west retail),
# 5 paneled concrete columns, dentil frieze dividing stories, paired
# 1-over-1 windows upper (east 2 sets, north 6 sets, west 2 singles),
# stepped parapet, shed roof hidden behind parapet, south party wall,
# west alley wall largely blank. FOOTPRINT 1862m2 merges the whole block
# row; text building is 232m2. Modelled at text dims on north edge/east
# end of footprint; HELD.
b=B(REF, wall=(0.72,0.70,0.66), roof=(0.40,0.39,0.37), trim=(0.30,0.30,0.31),
    accent=(0.55,0.50,0.44))
b.colors.update({"glass":(0.42,0.52,0.55),"conc":(0.78,0.76,0.71)})
# u=east (long axis), v=north; centre on footprint north edge
t=T(b,7.8,33.5,0)
SU,SV=30.5,7.6; TOP=9.6
t.walls(0,0,SU,SV,TOP,mat="wall")
t.slab(0,0,SU-0.5,SV-0.5,TOP-0.25,mat="roof")       # shed roof behind parapet
# stepped parapet north+east: raised centre steps
t.box(0,SV/2+0.06,TOP-0.15,TOP+0.45,SU,0.24,"conc")
t.box(SU/2+0.06,0,TOP-0.15,TOP+0.45,0.24,SV,"conc")
t.box(0,SV/2+0.06,TOP+0.45,TOP+0.75,18.0,0.24,"conc")
t.box(SU/2+0.06,0,TOP+0.45,TOP+0.75,0.24,4.4,"conc")
# dentil frieze + belt courses dividing stories (north/east)
for h0,h1 in [(4.55,5.05),(8.9,9.2)]:
    t.box(0,SV/2+0.09,h0,h1,SU+0.1,0.2,"trim")
    t.box(SU/2+0.09,0,h0,h1,0.2,SV+0.1,"trim")
# north storefront: plate glass + transoms, columns, 3 entries
for u in (-13.5,-7.5,-1.5,4.5,10.5,14.2):
    t.box(u,SV/2+0.10,0,4.55,0.55,0.24,"conc")      # paneled columns
for u in (-10.5,-4.5,1.5,7.5,12.4):
    t.panel(u,SV/2,0,1,0.45,3.1,w=4.6)
    t.panel(u,SV/2,0,1,3.25,4.45,w=4.6,mat="glass")
t.panel(-12.6,SV/2,0,1,0.05,3.1,w=1.5,mat="door")   # west retail entry
t.panel(-6.2,SV/2,0,1,0.05,3.1,w=1.7,mat="door")    # lobby entry
# east storefront (25ft principal facade) + entry
t.panel(SU/2,-1.9,1,0,0.45,3.1,w=2.6); t.panel(SU/2,-1.9,1,0,3.25,4.45,w=2.6)
t.panel(SU/2,1.7,1,0,0.05,3.1,w=1.6,mat="door"); t.panel(SU/2,1.7,1,0,3.25,4.45,w=2.2)
# upper paired 1-over-1: north 6 sets, east 2 sets, west 2 singles
for u in (-12.5,-7.5,-2.5,2.5,7.5,12.5):
    for du in (-0.55,0.55): t.panel(u+du,SV/2,0,1,5.7,8.55,w=0.85)
for v in (-1.9,1.9):
    for dv in (-0.55,0.55): t.panel(SU/2,v+dv,1,0,5.7,8.55,w=0.85)
for v in (-1.8,1.8): t.panel(-SU/2,v,-1,0,5.7,8.55,w=0.9)
t.panel(-SU/2,0,-1,0,0.05,2.6,w=1.1,mat="door")     # alley door, blank west
finish(b,TOP,TOP+0.75,
 ["Text Sec.7 (TEXT-ONLY, photos not digitized): 1913 2-story pre-cast concrete block 25x100ft >31ft, east 25ft + north 100ft storefronts plate glass/tall transoms, 3 entries, 5 paneled columns, dentil frieze, paired 1-over-1 upper windows (N 6 sets/E 2/W 2 singles), stepped parapet, shed roof behind parapet, south party wall"],
 ["TEXT-ONLY: nomination Photos PDF not digitized at NPS (placeholder returned); no photo review claimed",
  "HELD: footprint 1862m2 merges whole commercial row vs text 232m2 (25x100ft); modelled at text dims along footprint north edge to east end - needs rematch",
  "Render1->2 iteration recorded in README.md"],
 held=True,
 held_reason="Footprint 1862m2 merges entire block row; text building 25x100ft (232m2) modelled at text dims on north edge, needs rematch. Text-only (photos not digitized)",
 mismatch={"footprintAreaM2":1862,"textAreaM2":232,"note":"L polygon 34.7x61.2m is the row; Beauchamp is its NE 30.5x7.6m strip"},
 az=AZ,height_note="Parapet 9.6m from text >31ft; 14ft ground + 11ft upper ceilings in text")
