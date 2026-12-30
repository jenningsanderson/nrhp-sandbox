# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _or4_helpers import *
import footprints
FOOTPRINTS=[
 {'gersId':'68339864-76b3-4fef-aa02-3a753d946ce9','version':2,
  'outline':[[-123.0895656,44.0496365],[-123.0895667,44.0493772],[-123.0889621,44.0493763],[-123.088961,44.049636],[-123.0889607,44.049806],[-123.0895653,44.0498065],[-123.0895656,44.0496365]]},
]
footprints.use(FOOTPRINTS, name='Eugene Hotel')
REF="82001508"; AZ=140
# Evidence read/viewed: 1924-25 Eugene Hotel, 7-story reinforced concrete,
# U-shaped plan, light court facing north/Broadway, stucco Early Modern +
# Mission curvilinear (semicircular) parapet gables, N Italian Romanesque
# round-arched entrance portico centre north facade w/ clay-tile roof +
# raking arcaded corbel table, frameless 1/1 double-hung upper windows,
# ground street bays/storefronts, open balconies 2nd-7th at front west/east
# (infilled), 1956 rear SW addition. Photos 1926: two tall wings, recessed
# centre, arched portico, regular window grid, parapet gables.
# Footprint 48.4x47.5m solid rect (court not cut); compose U inside envelope.
b=B(REF,wall=(0.86,0.80,0.70),roof=(0.45,0.30,0.22),trim=(0.93,0.89,0.80),accent=(0.55,0.38,0.28))
b.colors["flat"]=(0.62,0.58,0.50)  # indep: flat roof pale, not clay-tile brown
cx,cy=b.cx,b.cy; H=21.5
for sx_ in (-16.5,16.5):  # east/west wings of U
 w=rect(cx+sx_,cy-1.5,15.5,46); setpts(b,w)
 b.walls(3.6,mat="accent"); b.walls(H,3.4,mat="wall"); band(b,H,H+0.5,"trim",0.15)
 slab(b,cx+sx_,cy-1.5,16.1,46.6,H+0.55,mat="flat")
 for f in range(6):  # upper floors window grid N + outer side
  panels(b,2,4,4.6+f*2.85,6.5+f*2.85,w=1.0)
  panels(b,1 if sx_<0 else 3,9,4.6+f*2.85,6.5+f*2.85,w=1.0)
 panels(b,2,4,0.3,3.1,w=2.2,mat="glass")  # ground storefront bays north
 # semicircular parapet gables on north front (Mission, photos)
 for dx in (-4.5,0,4.5):  # indep: vertical semicircular parapet gable facing north (was horizontal cylinder blob)
  b.box("wall",cx+sx_+dx,cy+21.9,H,H+0.7,3.6,0.55)
  cen=[cx+sx_+dx,H+0.7,-(cy+22.18)]
  for i in range(10):
   a1,a2=math.pi*i/10,math.pi*(i+1)/10
   b.tri("wall",cen,[cx+sx_+dx+1.8*math.cos(a1),H+0.7+1.5*math.sin(a1),-(cy+22.18)],[cx+sx_+dx+1.8*math.cos(a2),H+0.7+1.5*math.sin(a2),-(cy+22.18)])
  b.box("accent",cx+sx_+dx,cy+22.25,H+0.9,H+1.6,0.35,0.2)
 # infilled front balconies: recessed dark panels inner edge
 for f in range(5):
  b.box("glass",cx+sx_+(7.9 if sx_<0 else -7.9),cy+16,5.0+f*2.85,7.2+f*2.85,0.18,3.2)
# centre connector / light-court back wall, lower than wings
c=rect(cx,cy-11,18,28); setpts(b,c)
b.walls(3.6,mat="accent"); b.walls(13.5,3.4,mat="wall"); slab(b,cx,cy-11,18.6,28.6,13.55,mat="flat")
for f in range(3): panels(b,2,5,4.6+f*2.85,6.5+f*2.85,w=1.0)
panels(b,2,5,0.3,3.1,w=1.8,door_at=2)
# entrance portico: gabled clay-tile, raking arcade, big round arch (photo 2)
py=cy+4.5
b.box("wall",cx-4.2,py,0,5.4,0.8,3.0); b.box("wall",cx+4.2,py,0,5.4,0.8,3.0)  # indep: portico enlarged to photo prominence
gable_prism(b,cx,py,9.2,3.4,5.4,7.4,axis="y",over=0.3,gable_mat="wall")
panel_at(b,cx,py+1.65,0,0.1,5.1,w=4.4,mat="door",arch=True)
for dx in (-2.6,-1.7,-0.85,0,0.85,1.7,2.6):  # arcaded corbel table
 b.box("trim",cx+dx*1.25,py+1.75,5.5+0.6*(1-abs(dx)/3),6.05+0.6*(1-abs(dx)/3),0.42,0.18)
finish(REF,AZ,b,H,23.6,
 ["Text: 7-story reinforced-concrete U-plan hotel, north light court, stucco, Mission semicircular parapet gables, Romanesque round-arch portico w/ clay tile + raking arcade, 1/1 upper windows, front balconies","Photos viewed (1926 + entrance): twin tall wings, recessed centre, arched portico, regular grids, parapet gables, ground storefronts"],
 ["Overture height 9.5m contradicted by 7 stories in text/photos; modelled ~21.5m eave","Balcony infill, sign, interior/1956 rear addition simplified"],
 "Footprint solid 48.4x47.5m rectangle does not cut north light court; U composed inside envelope, court left open in model")
