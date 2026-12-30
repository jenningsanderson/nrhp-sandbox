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
from _oregon_builder import B
from _oregon_helpers import T
from _oregon_finish import finish
REF="99000943";AZ=35
# Text+photos: Chase Gardens grouping five houses 1889-1945 (4 contributing
# +1 non), styles Gothic/Queen Anne/Bungalow/NW Regional, gardens. Single
# 3238m2 footprint merges ensemble, so HELD; five house masses shown.
b=B(REF,wall=(0.86,0.80,0.68),roof=(0.38,0.34,0.30),trim=(0.95,0.91,0.84),accent=(0.48,0.38,0.28))
b.colors.update({"glass":(0.32,0.40,0.44),"shingle":(0.64,0.53,0.40),"brick":(0.60,0.40,0.31)})
houses=[(-36,-20,24,16,6.4,9.6,'u'),(-10,10,26,17,6.8,10.2,'v'),(18,-16,28,16,4.8,7.6,'u'),(26,16,24,15,5.6,8.8,'u'),(-34,20,22,14,4.4,6.8,'v')]
for i,(x,y,sx,sy,e,r,ax) in enumerate(houses):
 t=T(b,x,y,8*i-12)
 t.walls(0,0,sx,sy,e,mat="wall" if i%2==0 else "shingle")
 t.gable(0,0,sx,sy,e,r,axis=ax,over=0.7,gable_mat="shingle")
 t.slab(0,-sy/2-1.5,sx*0.75,3.2,3.5,mat="roof",thick=0.2)
 for dx in (-sx/3,0,sx/3):t.box(dx,-sy/2-2.9,0.4,3.4,0.3,0.3,"trim")
 t.panel(0,-sy/2,0,-1,0.35,3.25,w=1.4,mat="door")
 for dx in (-sx/3.2,sx/3.2):
  t.panel(dx,-sy/2,0,-1,1.25,3.25,w=1.5)
  if e>5.5:t.panel(dx,-sy/2,0,-1,4.2,6.1,w=1.3)
 t.box(sx/4,0,r-1.2,r+1.3,0.85,0.85,"brick")
finish(b,6.8,11.5,["Text + photos: five-house Chase Gardens ensemble 1889-1945, mixed vernacular styles, porches/gables"],["HELD: one 3238m2 GERS footprint merges five residences/gardens; house positions schematic within footprint","Render1->2 iteration in README.md"],held=True,held_reason="Single footprint merges five-house Chase Gardens grouping; needs split into individual buildings",mismatch="3238 m2 ensemble footprint",az=AZ,height_note="House ridges 6.8-10.2m; queue height null")
