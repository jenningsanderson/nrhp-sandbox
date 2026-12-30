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
 {'gersId':'1f02fe26-eca2-4a5f-be51-0cc624ef0990','version':3,
  'outline':[[-123.065083,43.79905],[-123.0650173,43.7990498],[-123.0649707,43.7990833],[-123.0649349,43.7990832],[-123.0649347,43.7991306],[-123.0649705,43.7991307],[-123.0650168,43.7991644],[-123.0650825,43.7991645],[-123.0651292,43.7991311],[-123.0651294,43.7990836],[-123.065083,43.79905]]},
]
footprints.use(FOOTPRINTS, name='Our Lady of Perpetual Help Roman Catholic Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="97000127"; AZ=35
# Evidence: 1897 one-story balloon-frame octagon + rectangular west wing,
# tent octagon cedar roof, blind octagonal lantern, belfry over west wing
# (spire missing), east hip-roof porch stairs N+S, white drop siding, gray
# skirting, tall semicircular stained-glass windows hood moulds/keystones on
# six octagon sides + wing N/S, west wing 4 double-hung, brick chimney NW.
# Footprint = octagon (12.7m across, faces 5.3m) + east porch protrusion;
# west wing absent from footprint, added from text/photos at west face.
b=B(REF, wall=(0.92,0.90,0.85), roof=(0.36,0.32,0.28), trim=(0.96,0.94,0.90), accent=(0.45,0.45,0.44))
b.colors["glass"]=(0.25,0.42,0.45); b.colors["door"]=(0.82,0.79,0.72); b.colors["stone"]=(0.55,0.55,0.53); b.colors["brick"]=(0.55,0.32,0.24)
pts=b.pts; oct_pts=[pts[0],pts[1],pts[2],pts[5],pts[6],pts[7],pts[8],pts[9]]
cx,cy=-1.45,0.55; EAVE=5.2
b.walls(EAVE,mat="wall",pts=oct_pts)
b.walls(0.85,0,"accent",[[cx+(p[0]-cx)*1.02,cy+(p[1]-cy)*1.02] for p in oct_pts])  # gray skirting
b.walls(EAVE,4.75,"trim",[[cx+(p[0]-cx)*1.03,cy+(p[1]-cy)*1.03] for p in oct_pts]) # frieze/boxed eave
# tent roof frustum to lantern
top=[[cx+(p[0]-cx)*0.24,cy+(p[1]-cy)*0.24] for p in oct_pts]
eave_pts=[[cx+(p[0]-cx)*1.05,cy+(p[1]-cy)*1.05] for p in oct_pts]
for i in range(8):
    a,c=eave_pts[i],eave_pts[(i+1)%8]; a2,c2=top[i],top[(i+1)%8]
    b.quad("roof",b.P(a,EAVE),b.P(c,EAVE),b.P(c2,9.35),b.P(a2,9.35))
# blind lantern + faceted tent cap (cross removed, omitted)
prism(b,cx,cy,1.55,9.3,11.0,mat="wall",n=8,phase=math.pi/8)
for k in range(8):
    ang=math.pi/8+2*math.pi*k/8
    b.box("trim",cx+1.55*math.cos(ang),cy+1.55*math.sin(ang),9.75,10.65,0.34,0.10,yaw=ang+math.pi/2)
cone(b,cx,cy,1.9,11.0,12.85,mat="roof",n=8,phase=math.pi/8)
# stained glass on six octagon sides (not east entrance / west wing)
saved=b.pts; b.pts=oct_pts
for idx in (0,1,3,4,5,7):
    panels(b,idx,1,1.25,4.35,w=0.95,arch=True)
panels(b,2,1,0.9,3.15,w=1.25,doors=(0,))  # double-leaf east door behind porch
b.pts=saved
# east porch: closed railing, columns, hip roof (footprint protrusion)
b.box("wall",6.35,0.55,0,1.45,2.9,5.3)
b.box("accent",6.35,0.55,0,0.55,3.0,5.4)
for dy in (-2.45,2.45):
    b.box("trim",7.55,0.55+dy,1.45,3.55,0.24,0.24)
    b.box("trim",5.15,0.55+dy,1.45,3.55,0.24,0.24)
hip_prism(b,6.35,0.55,3.1,5.6,3.55,4.45,over=0.18,ridge_frac=0.35)  # indep: render2 porch roof oversized flat slab
for sgn in (-1,1):  # porch stairs north+south (text/photos)
    for k in range(4): b.box("stone",7.0,0.55+sgn*(2.9+k*0.42),0,1.35-k*0.34,1.45,0.45)
# west wing (absent footprint): sacristy/upper room, clipped gable, belfry
b.box("wall",-9.7,0.55,0,5.0,3.9,6.3)
b.box("accent",-9.7,0.55,0,0.8,4.0,6.4)
gable_prism(b,-9.7,0.55,4.1,6.5,5.0,7.0,axis="x",over=0.25,gable_mat="wall")  # indep: intersecting gable ridge runs E-W (text/photo); hip_prism gave N-S ridge. Clipped west gable simplified
# wing windows: stained N/S, double-hung west x4, north door+hood
b.box("trim",-9.7,3.75,1.15,4.45,1.15,0.16); b.box("glass",-9.7,3.82,1.25,4.35,0.95,0.16)
b.box("trim",-9.7,-2.65,1.15,4.45,1.15,0.16); b.box("glass",-9.7,-2.72,1.25,4.35,0.95,0.16)
for dy in (-1.5,1.5):
    for h0,h1 in ((1.2,2.7),(3.1,4.5)):
        b.box("trim",-11.68,0.55+dy,h0-0.08,h1+0.08,0.16,1.0); b.box("glass",-11.75,0.55+dy,h0,h1,0.16,0.82)
b.box("door",-8.6,3.78,0.15,2.45,1.0,0.16)
gable_prism(b,-8.6,4.05,1.5,0.9,2.55,3.05,axis="y",over=0.12)
# square belfry, louvered, steep hip flat deck, spire missing
b.box("wall",-9.9,0.55,6.6,9.35,2.3,2.3)
for dx,dy,yaw in ((0,1.18,0),(0,-1.18,0),(1.18,0,math.pi/2),(-1.18,0,math.pi/2)):
    b.box("accent",-9.9+dx,0.55+dy,8.0,8.95,0.92,0.12,yaw=yaw)
hip_prism(b,-9.9,0.55,2.6,2.6,9.35,10.35,over=0.18,ridge_frac=0.18)
# slender brick chimney NW side of octagon
b.box("brick",-6.6,4.6,0,6.4,0.55,0.55)
finish(b,EAVE,12.85,
 ["Text Sec7+SHPO: 1897 one-story octagon+rectangular west wing; tent octagon cedar roof; blind lantern; clipped-gable wing with square louvered belfry, spire missing; east hip porch stairs N/S closed railing; white drop siding gray skirting water table; tall semicircular stained glass hood moulds on six octagon sides + wing N/S; west wing 4 double-hung; NW brick chimney; ceiling 14ft11",
  "Photos viewed (12): SE/east/north facades, porch+stairs, lantern, belfry NW corner, window detail, interiors"],
 ["FOOTPRINT MISMATCH: Overture footprint is octagon+east porch only - west wing/belfry absent; wing added west of footprint from text/photos (length/width estimated from photos+55ft overall plan), so model extends beyond footprint",
  "Text overall plan 30x55ft conflicts footprint octagon 12.7m across (faces 5.3m match photo face/height ratio); footprint scale retained, discrepancy flagged",
  "Overture heightM 4.26 (ML) is below eave, ignored; heights from ceiling/photos. Lantern cross + belfry spire removed, omitted"],
 az=AZ,mismatch="Footprint omits west wing/belfry; wing modelled beyond footprint from nomination evidence",
 height_note="Eave 5.2 (ceiling 4.55m+frieze), lantern cap 12.85 from photos; Overture heightM 4.26 rejected")
