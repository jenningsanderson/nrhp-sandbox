# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'78872f56-f5b2-4dce-9e07-384f3f9ac0df','version':4,
  'outline':[[-123.610853,45.0599761],[-123.6106277,45.0599785],[-123.6106295,45.060061],[-123.6108547,45.0600586],[-123.610853,45.0599761]]},
]
footprints.use(FOOTPRINTS, name='Grand Ronde Rail Depot')
from _oregon_helpers import finish,T
REF="12001092"; AZ=18  # iter3 indep: S+E viewpoint as photo 5, was E-gable-dominant
# Text: Craftsman depot 52x20ft, 2-story primary E-W + 1.5-story W attachment,
# shiplap/drop siding (blue-grey photos), medium gable wood shingles, intersecting
# gable S facade, lower gable W wing, hip canopy on sawn brackets wraps S/E/N,
# deep eaves knee braces, 2-story rectangular bay S w/ 3-part 6/1 window+pent
# roof, 3 doors S, paired 6/1 windows. Photos S + N + eaves viewed.
# Footprint 17.7x9.1 rect (incl canopy): e0 S.
b=B(REF,wall=(0.45,0.55,0.62),roof=(0.38,0.34,0.28),trim=(0.92,0.90,0.84),accent=(0.30,0.28,0.25))
t=T(b,b.cx,b.cy,0)
t.walls(3.2,0.9,11.5,7.6,6.1,mat="wall"); t.gable(3.2,0.9,11.5,7.6,6.1,8.7,axis="u",over=0.45)
t.walls(-5.2,0.9,5.6,7.6,4.1,mat="wall"); t.gable(-5.2,0.9,5.6,7.6,4.1,6.3,axis="u",over=0.45)
# intersecting S gable over bay
t.box(5.6,-3.35,0,6.1,3.4,1.1,mat="wall")          # 2-story bay S
t.gable(5.6,-3.2,3.6,1.6,6.1,7.6,axis="v",over=0.4)
t.panel(5.6,-3.9,0,-1,1.2,3.4,w=2.2); t.panel(5.6,-3.9,0,-1,4.2,5.8,w=1.8)
# hip canopy wrap S/E/N of primary at 3.1m
t.slab(3.2,-3.85,12.6,1.7,3.25,mat="roof"); t.slab(9.35,0.9,1.3,7.8,3.25,mat="roof"); t.slab(3.2,5.55,12.6,1.7,3.25,mat="roof")
for x in (-1,1.5,8.5): t.box(x,-4.55,2.2,3.1,0.18,0.18,mat="trim")  # brackets/posts hint
t.row("-v",3.2,0.9,11.5,7.6,5,1.1,2.8,w=1.1,doors={0})  # iter3: main entry W of bay (text: 3 S doors, 2 on W wing)
t.row("-v",3.2,0.9,11.5,7.6,5,4.2,5.7,w=1.0)
t.row("+u",3.2,0.9,11.5,7.6,2,1.3,2.7,w=0.85); t.row("+u",3.2,0.9,11.5,7.6,2,4.4,5.6,w=0.8)
t.row("-v",-5.2,0.9,5.6,7.6,3,1.0,2.7,w=1.0,doors={0,2})
t.row("+v",3.2,0.9,11.5,7.6,4,1.1,2.8,w=1.0,doors={1})
t.row("-u",-5.2,0.9,5.6,7.6,2,1.1,2.8,w=1.0)
t.box(1.5,0.9,8.2,9.4,0.55,0.55,mat="accent")      # chimney
# iter3 indep: canopy posts S+E, pent roof over bay 1st floor, bay corner boards,
# eave knee-brace hints S (text/photos 5,7)
for x in (-2.2,0.5,8.6): t.box(x,-4.55,0,3.15,0.16,0.16,mat="trim")
for y in (-2.2,0.9,4.0): t.box(9.55,y,0,3.15,0.16,0.16,mat="trim")
t.slab(5.6,-4.05,3.9,1.5,3.62,mat="roof")
for x in (3.95,7.25): t.box(x,-3.92,0,6.1,0.18,0.18,mat="trim")
for x in (-1.5,1.0,3.5,8.0): t.box(x,-2.98,5.45,6.05,0.16,0.3,mat="trim")
finish(b=b,ref=REF,az=AZ,eave=6.1,total=9.4,
 evidence=["Text: 2-story primary + 1.5-story W wing, Craftsman deep eaves/brackets, gable+intersecting S gable, hip canopy S/E/N, 2-story S bay, 6/1 windows",
           "Photos viewed (in Text PDF; Photos URL placeholder): S facade bay/canopy, N facade, eave brackets, blue-grey siding"],
 gaps=["Knee braces as posts; platform not modeled"],
 mismatch="Footprint 17.7x9.1m/163m2 larger than 52x20ft building; canopy/platform included, masses inset")
