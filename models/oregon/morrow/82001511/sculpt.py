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
 {'gersId':'72dc4a2e-0147-44ee-a9e4-cc741b625bcd','version':1,
  'outline':[[-119.5528015,45.3540061],[-119.5533324,45.3540127],[-119.5533432,45.3535883],[-119.5528762,45.3535824],[-119.5528333,45.3536125],[-119.5528278,45.3538273],[-119.552806,45.353827],[-119.5528015,45.3540061]]},
]
footprints.use(FOOTPRINTS, name='Heppner Hotel')
from _oregon_helpers import finish,T
REF="82001511"; AZ=225
# Text: Mediterranean 3-story, 62x126ft rectangular, U upper floors, principal W
# Main St 3 bays center entrance+marquee, N Willow 8 bays, stucco street facades,
# ground structural bays square columns+entablature, 6-light storefront windows,
# upper 1/1 sash, decorative tile-clad eave on outriggers, panelled parapet,
# S/E unfinished clay tile. Photo N: cream stucco, tile eave band, parapet.
# Footprint 1913m2/42x47m >> 726m2 building: HELD, sculpted at NW corner
# (W Main + N Willow frontages) at true 38.4x18.9m.
b=B(REF,wall=(0.88,0.84,0.76),roof=(0.55,0.35,0.25),trim=(0.94,0.91,0.85),accent=(0.35,0.33,0.30))
t=T(b,0,0,0)
cu,cv,su,sv=-11.3,12.9,38.4,18.9       # NW corner of footprint
t.walls(cu,cv,su,sv,10.6,mat="wall")
t.box(cu,cv+sv/2+0.18,10.75,11.08,su+0.5,0.42,mat="roof"); t.box(cu-su/2-0.18,cv,10.75,11.08,0.42,sv+0.5,mat="roof")  # iter3: tile eave slimmer (photo)
t.walls(cu,cv,su,sv,12.0,11.15,mat="wall")           # panelled parapet
t.slab(cu,cv,su-1.2,sv-1.2,11.82,mat="accent")        # iter3: roof raised to parapet, was deep dark trench
t.box(cu,cv+sv/2+0.12,3.95,4.55,su+0.3,0.3,mat="trim"); t.box(cu-su/2-0.12,cv,3.95,4.55,0.3,sv+0.3,mat="trim")  # entablature N/W iter2
t.row("+v",cu,cv,su,sv,8,0.4,3.7,w=3.0)              # N 8 structural bays
t.row("-u",cu,cv,su,sv,3,0.4,3.7,w=3.2)              # W 3 bays
t.panel(cu-su/2,cv,-1,0,0.1,3.5,w=1.5,mat="door")     # iter3: centre entrance door, was full-bay brown slab
for h0 in (5.3,8.3):
 t.row("+v",cu,cv,su,sv,11,h0,h0+1.7,w=1.0)
 t.row("-u",cu,cv,su,sv,5,h0,h0+1.7,w=1.0)
 t.row("-v",cu,cv,su,sv,9,h0,h0+1.7,w=1.0)
t.box(cu-su/2-0.9,cv,3.55,3.85,1.9,5.5,mat="accent") # W marquee
# iter3 indep: fire escapes N+W and ground awnings N (photos 7,11,12); HELD stays
for h in (4.7,7.7):
 t.slab(cu+8,cv+sv/2+0.45,4.6,0.8,h,mat="accent"); t.box(cu+8,cv+sv/2+0.82,h,h+0.6,4.6,0.08,mat="accent")
 t.slab(cu-su/2-0.45,cv+3,0.8,4.2,h,mat="accent"); t.box(cu-su/2-0.82,cv+3,h,h+0.6,0.08,4.2,mat="accent")
for dx in (-14,-5,5,14): t.slab(cu+dx,cv+sv/2+0.5,7.5,1.0,3.8,mat="accent")
finish(b=b,ref=REF,az=AZ,eave=10.6,total=12.0,
 evidence=["Text: 3-story Mediterranean stucco, 62x126ft, W 3-bay entrance+marquee, N 8 bays, entablature, tile eave, panelled parapet",
           "Photo viewed: N elevation cream stucco, ground bays, tile eave band, parapet"],
 gaps=["U-shaped upper lightwell not cut; S/E clay-tile unfinished walls same stucco color"],
 mismatch="HELD: footprint 1913m2 42x47m vs text 62x126ft=726m2; merged/oversize polygon, model at true size on NW frontages",
 held="Footprint oversize/merged (1913m2 vs 726m2 text dimensions); rematch to true 62x126ft building before publish")
