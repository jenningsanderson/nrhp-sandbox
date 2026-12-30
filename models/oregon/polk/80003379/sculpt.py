# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'1535d1c2-50d5-43ea-b417-3a044f33d7d4','version':2,
  'outline':[[-123.320315,44.925543],[-123.320348,44.925352],[-123.320261,44.925344],[-123.320246,44.92543],[-123.320136,44.925421],[-123.320124,44.925493],[-123.320212,44.9255],[-123.320206,44.925536],[-123.3203,44.925544],[-123.320294,44.925578],[-123.32037,44.925584],[-123.320377,44.925548],[-123.320315,44.925543]]},
]
footprints.use(FOOTPRINTS, name='Dallas Tannery')
from _oregon_helpers import T
from _oregon_finish import finish
REF="80003379";AZ=105
# Text+photos: 1903 Dallas Tannery 2.5st wood shiplap red paint, 126x103ft,
# 45deg corrugated gable, monitor beam house clerestory, shed hide/office
# false front south, 6/6 sash, roller doors. Footprint 251m2 << text
# ~1205m2, so HELD partial; model main tannery volume at footprint scale.
b=B(REF,wall=(0.62,0.30,0.24),roof=(0.55,0.56,0.55),trim=(0.88,0.82,0.70),accent=(0.42,0.30,0.22))
b.colors.update({"glass":(0.34,0.42,0.44),"conc":(0.68,0.64,0.56)})
t=T(b,1.5,-3.2,0)
t.walls(0,0,19,24,7.2,mat="wall");t.gable(0,0,19,24,7.2,13.4,axis="v",over=0.7,gable_mat="wall")
t.box(0,0,10.6,12.2,8,15,"wall");t.gable(0,0,8,15,12.2,13.9,axis="v",over=0.4,gable_mat="wall")
for s in (1,-1):
 for y in (-6,-3,0,3,6):t.panel(s*4.05,y,s,0,11.0,11.95,w=1.25)
 for y in (-9,-5,5,9):
  t.panel(s*9.5,y,s,0,1.6,4.2,w=1.45);t.panel(s*9.5,y,s,0,4.9,6.8,w=1.35)
t.walls(0,-14.2,13,4.2,3.8,mat="wall");t.slab(0,-14.2,13.6,4.8,4.15,mat="roof",thick=0.2)
t.box(0,-16.45,3.8,5.6,13,0.35,"wall")
t.panel(0,-16.35,0,-1,0.25,3.45,w=1.6,mat="door")
for x in (-4.5,4.5):t.panel(x,-16.35,0,-1,1.25,3.25,w=1.7)
t.panel(9.5,0,1,0,0.05,4.6,w=4.4,mat="door")
t.panel(0,12.0,0,1,0.05,4.6,w=4.4,mat="door")
finish(b,7.2,13.9,["Text Sec.7 + photos: red shiplap tannery steep corrugated gable monitor clerestory shed office false front"],["HELD: footprint 251m2 vs text 126x103ft (~1205m2); partial/one-volume match, outbuildings excluded","Render1->2 iteration in README.md"],held=True,held_reason="Footprint 251 m2 vs nomination 126x103 ft (~1205 m2); partial match needs rematch",mismatch="251 vs ~1205 m2",az=AZ,height_note="Eave 7.2m monitor 13.9m; Overture 3.85m")
