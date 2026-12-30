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
 {'gersId':'503905da-c628-4920-bb75-4ecb1a5b0e4b','version':1,
  'outline':[[-123.0530798,44.0592601],[-123.0533074,44.0592845],[-123.0533627,44.0589903],[-123.0531387,44.0589685],[-123.0531095,44.0591103],[-123.0530121,44.0591022],[-123.0530145,44.0590945],[-123.0528095,44.0590889],[-123.0526259,44.0590821],[-123.0526288,44.0590987],[-123.0525866,44.0590979],[-123.0525861,44.0590804],[-123.0524862,44.0590765],[-123.0524862,44.0590812],[-123.0524226,44.0590804],[-123.0524375,44.058922],[-123.0524167,44.058922],[-123.0524125,44.0588549],[-123.0527649,44.0588472],[-123.0527667,44.0588413],[-123.0527946,44.0588408],[-123.0527952,44.0588477],[-123.0529277,44.0588438],[-123.0529194,44.0586816],[-123.05269,44.0586858],[-123.0526924,44.0586948],[-123.0526568,44.0586961],[-123.0526544,44.0586875],[-123.0522111,44.0587029],[-123.0522153,44.0588622],[-123.0522361,44.0588605],[-123.0522337,44.0589134],[-123.0522117,44.0589126],[-123.052204,44.0590864],[-123.0522355,44.0590868],[-123.052223,44.0592213],[-123.0522693,44.0592221],[-123.0522682,44.0592443],[-123.0524125,44.0592499],[-123.0524155,44.0592268],[-123.0524743,44.0592298],[-123.0524749,44.0592362],[-123.0529984,44.0592563],[-123.0529996,44.0592332],[-123.0530424,44.0592341],[-123.0530418,44.0592473],[-123.0530858,44.0592473],[-123.0530798,44.0592601]]},
]
footprints.use(FOOTPRINTS, name='Chase Gardens Residential Grouping')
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
