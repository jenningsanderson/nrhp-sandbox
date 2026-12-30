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
 {'gersId':'11d1e038-09de-4fc0-b36e-bd0e3dcf95fa','version':3,
  'outline':[[-122.6836426,45.516524],[-122.6838081,45.5165685],[-122.6838593,45.5164748],[-122.6838457,45.5164712],[-122.6838531,45.5164576],[-122.6838666,45.5164612],[-122.6839008,45.5163987],[-122.6838849,45.5163944],[-122.6838929,45.5163797],[-122.6839086,45.5163839],[-122.6839744,45.5162637],[-122.6839522,45.5162577],[-122.6839631,45.5162379],[-122.683985,45.5162437],[-122.6840578,45.5161105],[-122.6835366,45.5159706],[-122.6835685,45.5159123],[-122.6834427,45.5158785],[-122.6833367,45.5160722],[-122.6833081,45.5160645],[-122.6832391,45.5161906],[-122.6832701,45.5161989],[-122.6831623,45.5163961],[-122.6832868,45.5164295],[-122.6833326,45.5163457],[-122.6834258,45.5163707],[-122.6833805,45.5164537],[-122.6836426,45.516524]]},
]
footprints.use(FOOTPRINTS, name='Portland Art Museum')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="74001710"; AZ=305
# Evidence: Belluschi Ayer Wing 1932 east/Park Blocks 5 divisions symmetric
# triple entrance, orange-red brick, travertine door/window frames, base +
# crowning band, long windows N/S ends; Hirsch Wing 1938 south to 10th,
# tall ground windows, sculpture court; Madison Wing later; four-sided
# glass monitor skylights rise above roof, not hidden by parapet.
# Footprint = whole current museum block (69.9x76.3m, area 2969, h8.9, 3fl).
b=B(REF, wall=(0.62,0.36,0.26), roof=(0.42,0.40,0.38), trim=(0.82,0.76,0.66), accent=(0.35,0.30,0.26))
b.colors["glass"]=(0.38,0.48,0.52)
EAVE=8.4
b.walls(EAVE)
band(b,0,0.9,"trim",0.12)              # travertine base course
band(b,7.85,8.45,"trim",0.16)          # crowning travertine band
b.flat_roof(EAVE+0.05,overhang=0.1)
# glass-sided monitor boxes over galleries (text: rise above roofline)
yaw=math.radians(-21)
# independent review: render2 monitors were roof-dominating slabs; text says
# they do not count as important in usual view - smaller, lower, inset
for (x,y,sx,sy) in ((-11,15,9,5),(-6,-3,10,5.5),(3,-19,10,5.5),(16,-4,8.5,5),(7,11,8,4.5)):
    b.box("glass",x,y,EAVE+0.1,9.45,sx,sy,yaw=yaw)
    b.box("trim",x,y,9.45,9.62,sx+0.4,sy+0.4,yaw=yaw)
    b.box("trim",x,y,EAVE+0.05,EAVE+0.28,sx+0.35,sy+0.35,yaw=yaw)
# east Park Ave facade (edges 17,19,21): tall windows, triple entrance centre
for idx,cnt in ((21,6),(17,6)):
    panels(b,idx,cnt,1.1,4.6,w=1.15)
    panels(b,idx,cnt,5.3,7.3,w=1.15)
panels(b,19,4,5.3,7.3,w=1.15)  # centre upper only; ground is triple entrance (no duplicate panels)
panels(b,19,3,0.1,4.4,w=1.5)  # triple entrance, glazed travertine-framed
# north Madison (26,0): horizontal strip + tall end windows (photo NE)
panels(b,26,7,2.9,4.3,w=1.9); panels(b,26,5,5.4,7.2,w=1.2)
panels(b,0,4,1.1,4.6,w=1.15)
# south Jefferson/Hirsch (14): tall ground windows + upper strip
panels(b,14,11,1.1,4.8,w=1.2); panels(b,14,11,5.5,7.3,w=1.2)
# west 10th Ave (13,9,5,1): plainer gallery walls, sparse tall windows
for idx,cnt in ((13,4),(9,4),(5,2),(1,3)):
    panels(b,idx,cnt,1.2,4.6,w=1.1); panels(b,idx,cnt,5.5,7.2,w=1.0)
finish(b,EAVE,9.62,
 ["Text Sec7 (Ross excerpt): Ayer Wing 1932 east facade 5 divisions symmetric about triple entrance; orange-red brick, travertine frames/base/crowning band, long windows at N/S ends; Hirsch Wing 1938 south side tall ground windows, sculpture court; Madison Wing addition; four-sided glass monitors cantilevered over upper galleries rising above roofline, glass-sided boxes in elevation",
  "Photo viewed: NE view 1973 - brick mass, travertine band, horizontal window strip, tall framed windows/doors, monitors above roof (only 1 exterior photo in packet)"],
 ["COMPLEX: footprint is entire current museum block incl. Madison and any post-1974 infill; wings cannot be separated from footprint, modelled as one brick mass with monitors - later fabric not distinguished",
  "Only one exterior nomination photo (NE); south/west openings from text description, counts estimated",
  "Sculpture courts (internal/open) not cut into footprint mass"],
 az=AZ,mismatch="Whole-block museum complex footprint; nominated wings + later additions inseparable in footprint",
 height_note="Eave 8.4 near Overture heightM 8.9 (3 floors); monitors to 9.62 per text rising above roof")
