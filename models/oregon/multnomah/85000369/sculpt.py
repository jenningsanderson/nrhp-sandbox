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
 {'gersId':'7bde34c4-969e-42d9-9b1e-2dbff8c4f455','version':1,
  'outline':[[-122.6743064,45.5224198],[-122.6745918,45.5218973],[-122.6744117,45.521849],[-122.6743144,45.5218229],[-122.6742242,45.5217987],[-122.6741305,45.5217736],[-122.6740329,45.5217474],[-122.6738515,45.5216988],[-122.673566,45.5222212],[-122.6737474,45.5222699],[-122.673845,45.5222961],[-122.6740289,45.5223454],[-122.6741262,45.5223715],[-122.6743064,45.5224198]]},
]
footprints.use(FOOTPRINTS, name='Multnomah Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="85000369"; AZ=-55
# Evidence text+photos: 1911 American Renaissance, full 200x200ft block,
# 9-story M-shaped tan brick over 2-story base, base/shaft/capital, corbelled
# brick ornament, E/W paired 1/1 shaft windows, capital pilasters grouped
# windows, N/S single windows flanking recessed porch bay per wing, bowed
# balconies S + centre N, storefronts Pine St. Photo: 3 wings + light courts.
# Edges 0=W 1-6=S 7=E 8-12=N. Footprint solid square: courts as recess panels.
b=B(REF, wall=(0.72,0.60,0.46), roof=(0.52,0.48,0.44), trim=(0.84,0.76,0.62), accent=(0.38,0.32,0.26))
b.colors["court"]=(0.45,0.36,0.27)  # shaded light-court recess
b.walls(7.4, mat="wall")             # INDEPENDENT REVIEW: 2-story base tan brick like shaft (photo), not dark brown
b.walls(24.0, 7.4, mat="wall")       # shaft
b.walls(29.5, 24.0, mat="wall")      # capital
band(b,7.1,7.7,"trim",0.20); band(b,23.7,24.3,"trim",0.20)
band(b,29.5,30.4,"trim",0.42)       # heavy cornice
b.flat_roof(30.4,mat="roof",overhang=-3.5)
# base storefronts all sides, tall glass
for idx in (0,7): panels(b,idx,11,0.4,5.6,w=2.6)
for idx in (1,3,5,8,10,12): panels(b,idx,3,0.4,5.6,w=2.4)
for idx in (2,4,6,9,11): panels(b,idx,1,0.4,5.6,w=2.4)
# shaft: E/W paired windows 5 rows; N/S singles
for row in range(5):
    h0=8.6+row*3.05
    for idx in (0,7): panels(b,idx,12,h0,h0+1.9,w=1.15)
    for idx in (1,6,8,12): panels(b,idx,3,h0,h0+1.9,w=1.1)
    for idx in (2,3,4,5,9,10,11): panels(b,idx,2,h0,h0+1.9,w=1.1)
# capital 2 rows grouped + pilaster strips E/W
for row in range(2):
    h0=24.9+row*2.45
    for idx in (0,7): panels(b,idx,12,h0,h0+1.7,w=1.25)
    for idx in (1,6,8,12): panels(b,idx,3,h0,h0+1.7,w=1.2)
    for idx in (2,3,4,5,9,10,11): panels(b,idx,2,h0,h0+1.7,w=1.2)
# light-court recesses + bowed balconies on S (pts1->7) and N (pts8->13/0)
def along(p,q,t): return [p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t]
for (p,q,sgn) in [(b.pts[1],b.pts[7],1),(b.pts[8],b.pts[0],1)]:
    yaw=math.atan2(q[1]-p[1],q[0]-p[0]); n,L=b.outward(p,q)
    for t in (1/3,2/3):  # courts between wings: dark recess panel
        x,y=along(p,q,t); b.box("court",x+n[0]*0.12,y+n[1]*0.12,7.4,29.5,8.5,0.25,yaw=yaw)
        for row in range(7):
            panels_t=None
            b.box("glass",x+n[0]*0.30,y+n[1]*0.30,8.8+row*2.95,10.5+row*2.95,3.2,0.18,yaw=yaw)
    for t in (1/6,1/2,5/6):  # wing-centre bowed balconies per floor
        x,y=along(p,q,t)
        for row in range(7):
            h=8.3+row*2.95
            prism(b,x+n[0]*0.40,y+n[1]*0.40,1.15,h,h+0.85,mat="trim",n=10)  # bowed balcony, smaller
finish(b,29.5,30.4,
 ["Text: 1911 9-story M-shaped tan brick full 200x200ft block, 2-story base, base/shaft/capital, corbelled brick ornament, E/W paired shaft windows, capital pilasters, N/S recessed porch bays + bowed balconies, Pine St storefronts",
  "Photos viewed: historic exterior 3 wings/light courts/balconies/base storefronts/cornice; lobby interior (not modelled)"],
 ["Overture footprint solid square - M light courts shown as recess panels+balconies on envelope, not true cut-outs; corbelled ornament simplified to bands/pilaster rhythm",
  "Render1->2: see REVIEW"],
 az=AZ, height_note="Overture heightM 30.4/floors 9 adopted; cornice top 30.4")
