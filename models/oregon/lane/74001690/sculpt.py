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
 {'gersId':'e305d321-03fc-43c7-b178-3e48bbc14c0c','version':2,
  'outline':[[-123.0650004,43.7952745],[-123.0649996,43.7951244],[-123.0649278,43.7951247],[-123.064927,43.7950705],[-123.0644796,43.7950684],[-123.0644882,43.7953878],[-123.06472,43.7953872],[-123.0647197,43.7953378],[-123.0646544,43.795338],[-123.0646541,43.7952755],[-123.0650004,43.7952745]]},
]
footprints.use(FOOTPRINTS, name='First Presbyterian Church')
REF="74001690"; AZ=135
# Evidence: First Presbyterian Cottage Grove, Pietro Belluschi 1948-51,
# low massing, longitudinal nave block w/ flat roof gently rising in two
# undulating reverse curves low west to high east chancel, large north
# window pink/violet/yellow glass at chancel, entrance through large north
# courtyard w/ carved redwood bell tower + boulder, low flat-roofed west
# wing + east wing (office/study/library/chapel), rough-sawn board-and-
# batten Douglas fir siding stained soft grey, humble materials, ample
# roofs hip/gable/broken slopes. Photo NE: long low grey-brown building,
# clerestory band, broad overhanging roof planes, trees/courtyard.
b=B(REF,wall=(0.59,0.53,0.46),roof=(0.46,0.39,0.31),trim=(0.78,0.72,0.62),accent=(0.45,0.30,0.22))
b.colors["stained"]=(0.72,0.55,0.62)
cx,cy=b.cx,b.cy
# nave longitudinal E-W, walls rising east: 3 stepped bays + undulating roof slabs
for i,(dx,h) in enumerate([(-11,4.6),(0,5.6),(11,7.0)]):
 seg=rect(cx+dx,cy-6,11.5,15); setpts(b,seg); b.walls(h+0.85,mat="wall")
 shed(b,cx+dx,cy-6,12.6,16.2,h+0.9,h+0.25,1,0)  # rising east, broad overhang
# board-and-batten vertical strips north face
for k in range(22):
 b.box("accent",cx-16+k*1.55,cy+1.65,0.2,5.2,0.16,0.12)
# clerestory / large chancel coloured-glass window north-east
b.box("stained",cx+11,cy+1.7,2.2,6.4,7.5,0.18)
for _k in range(5): b.box("trim",cx+8.2+_k*1.4,cy+1.82,2.2,6.4,0.14,0.1)  # indep: chancel glass mullion grid
b.box("trim",cx+11,cy+1.82,4.2,4.36,7.5,0.1)
b.box("glass",cx-6,cy+1.7,3.4,4.9,16,0.16)
panels(b,2,3,0.1,2.8,w=1.4,door_at=1)
# low flat-roofed wings west + east
for dx,dy,sx,sy in [(-17,7,10,12),(17,-4,11,20)]:
 w=rect(cx+dx,cy+dy,sx,sy); setpts(b,w); b.walls(3.6,mat="wall"); slab(b,cx+dx,cy+dy,sx+0.9,sy+0.9,3.85)
 panels(b,2,3,1.0,2.9,w=1.2); panels(b,0,3,1.0,2.9,w=1.2)
# courtyard north: carved redwood bell tower (open post frame + bell + cap)
tx,ty=cx-2,cy+10
for dx,dy in [(-0.9,-0.9),(0.9,-0.9),(-0.9,0.9),(0.9,0.9)]:
 b.box("accent",tx+dx,ty+dy,0,9.5,0.38,0.38)
for h in (3.2,6.4,9.2):
 b.box("accent",tx,ty-0.9,h,h+0.35,2.2,0.3); b.box("accent",tx,ty+0.9,h,h+0.35,2.2,0.3)
 b.box("accent",tx-0.9,ty,h,h+0.35,0.3,2.2); b.box("accent",tx+0.9,ty,h,h+0.35,0.3,2.2)
pyramid(b,tx,ty,3.2,3.2,9.5,11.2,mat="roof")
prism(b,tx,ty,0.65,7.4,8.6,mat="trim",n=10)  # bell
prism(b,cx+3,cy+11,1.3,0,1.5,mat="accent",n=8)  # courtyard boulder
finish(REF,AZ,b,7.0,11.2,
 ["Text: Belluschi low longitudinal nave, roof rising in undulating reverse curves west->east chancel, large pink/violet/yellow north chancel window, north courtyard w/ carved redwood bell tower + boulder, low flat wings W/E, grey board-and-batten Douglas fir","Photo viewed NE: long low massing, clerestory band, broad roof planes"],
 ["Undulating roof approximated by 3 rising shed slabs; courtyard planting/trees not modelled"],
 "Footprint 41.8x35.3m area 1112m2 merged complex incl wings/courtyard edge; NRHP point 15.2m away but exact address + name 1.00; composed inside envelope")
