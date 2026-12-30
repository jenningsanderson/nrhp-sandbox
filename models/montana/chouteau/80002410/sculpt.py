#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 80002410 Lonetree main house -- MANUAL, complex main building only.
# Text+photos: 1.5-story 26x40ft, hand-cut sandstone 1st story, gambrel
# corrugated galvanized roof, shed dormers E (1 win) + W (3 win), board-and-
# batten gable ends to gambrel break, shingled above, 2 windows each end,
# S shed porch 6x26ft full width 4 turned posts, 2 chimneys, stone lintels/
# sills, bays E3 W2 S2+door N1+door. Other 6 contributing not modeled.
# Match reassigned b1b182d8 111.8m2 (main+porch ~115m2) S end of N cluster;
# nearest 1a68b677 61m2 cabin-scale, 88349361 S = barn, aaca17 N = cabin/spring.
import sys,math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B,finish,ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7','version':4,
  'outline':[[-110.290284,47.5438743],[-110.2903442,47.5438142],[-110.2901916,47.5437444],[-110.2901314,47.5438045],[-110.290284,47.5438743]]},
]
footprints.use(FOOTPRINTS, name='Lonetree')
from _big_horn_helpers import band,panels,win
REF='80002410'; GERS='b1b182d8-0f33-4bc8-a6eb-53faacdc4cd7'
b=B(REF,wall=(0.72,0.62,0.48),roof=(0.55,0.57,0.58),trim=(0.90,0.86,0.76),accent=(0.78,0.72,0.60))
b.colors['stone']=(0.66,0.58,0.44); b.colors['door']=(0.35,0.25,0.16); b.colors['brick']=(0.55,0.35,0.26)
EAVE=3.0; RIDGE=6.6
b.walls(EAVE,mat='stone')
# gambrel roof, ridge NW-SE long axis (axis vector SE)
# profile across NE-SW: use gable_roof hip=False then dormers; gambrel via custom quads along axis
ax=(0.83,-0.55); perp=(0.55,0.83); cx,cy=b.cx,b.cy
prof=[(-4.35,EAVE),(-2.2,5.35),(0,RIDGE),(2.2,5.35),(4.35,EAVE)]  # SW eave->break->ridge->break->NE eave (perp + = NE)
L=7.4
def pt(along,across,h): return [cx+ax[0]*along+perp[0]*across,h,-(cy+ax[1]*along+perp[1]*across)]
for (a1,h1),(a2,h2) in zip(prof,prof[1:]):
    b.quad('roof',pt(-L,a1,h1),pt(L,a1,h1),pt(L,a2,h2),pt(-L,a2,h2))
for along in (-L+0.35,L-0.35):  # gable ends board-batten accent
    cen=pt(along,0,4.5)
    pts=[pt(along,a,h) for a,h in prof]
    for p,q in zip(pts,pts[1:]): b.tri('accent',cen,p,q)
    b.tri('accent',cen,pts[-1],pts[0])
# shed dormers: NE slope 1 window, SW slope 3 windows
for sgn,nwin in [(1,1),(-1,3)]:
    c_along=0; c_across=sgn*3.1
    x=cx+ax[0]*c_along+perp[0]*c_across; y=cy+ax[1]*c_along+perp[1]*c_across
    b.box('accent',x,y,3.55,5.05,4.6,1.7,yaw=math.atan2(ax[1],ax[0]))
    for k in range(nwin):
        off=(k-(nwin-1)/2)*1.45
        wx=x+ax[0]*off+perp[0]*sgn*0.95; wy=y+ax[1]*off+perp[1]*sgn*0.95
        win(b,wx,wy,3.85,4.9,w=0.7,yaw=math.atan2(ax[1],ax[0]))
# S porch along SE short end (edge2): shed roof + 4 posts
a,c=b.edges()[2]; n,_l=b.outward(a,c)
mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.quad('roof',[a[0],3.05,-a[1]],[c[0],3.05,-c[1]],[c[0]+n[0]*1.9,2.65,-(c[1]+n[1]*1.9)],[a[0]+n[0]*1.9,2.65,-(a[1]+n[1]*1.9)])
for t in (0.08,0.38,0.62,0.92):
    x=a[0]+(c[0]-a[0])*t+n[0]*1.75; y=a[1]+(c[1]-a[1])*t+n[1]*1.75
    b.box('trim',x,y,0,2.65,0.16,0.16)
panels(b,2,3,0.9,2.5,w=0.9,door_at=1)   # S front 2 bays + door
panels(b,0,2,0.9,2.5,w=0.9,door_at=0)   # N rear door + bay
panels(b,1,2,0.9,2.5,w=0.9)             # SW long side 2 bays (W)
panels(b,3,3,0.9,2.5,w=0.9)             # NE long side 3 bays (E)
win(b,6.9,-3.4,3.6,4.7,w=0.7,yaw=-0.58); win(b,5.6,-5.6,3.6,4.7,w=0.7,yaw=-0.58)  # SE gable pair
b.box('brick',cx-2.2,cy+1.5,5.0,7.1,0.5,0.5)
b.box('brick',cx+3.4,cy-1.2,5.4,7.3,0.5,0.5)
n=sys.argv[1] if len(sys.argv)>1 else '1'
finish(b,ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf')

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/f'models/montana/chouteau/models-by-gers/{GERS}.gltf', _Path(__file__).resolve().parent / 'candidate.gltf')
