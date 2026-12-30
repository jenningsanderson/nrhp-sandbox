"""Airway Radio Station, Three Forks. Evidence (Text S7 + Photos pp1,3):
Craftsman, side-gabled 14x18ft + 6.5x10ft shed-roofed wing, asphalt shingles,
exposed rafter tails, '3 Forks' painted SE roof slope (not modeled as text),
each gable end revival lunette w/ fake voussoir + fanlight glazing, narrow
clapboard in panels (corner boards + vertical boards at third points long
sides, half points ends), concrete foundation, front (SE) center door in
middle panel flanked by 9/1 double-hung, bracketed hood over door, 6/1 on
SE side, two 6/1 SW side, wing two six-light windows; faces SE to runway.
Photos: white clapboard, dark door, lunette, shed wing on gable end, two
stovepipes. Front SE = edge e1, gable ends e0/e2."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'fa8697f8-b6d2-401f-b2b4-bbd16d58129c','version':4,
  'outline':[[-111.563321,45.8848839],[-111.5632592,45.8848535],[-111.5632106,45.8849013],[-111.5632724,45.8849317],[-111.563321,45.8848839]]},
]
footprints.use(FOOTPRINTS, name='Airway Radio Station')
from _finish_st import *
b=B("98001340",wall=(0.90,0.88,0.83),roof=(0.48,0.45,0.42),trim=(0.95,0.94,0.90),accent=(0.30,0.27,0.24))
EAVE,RIDGE=2.95,4.75
b.walls(EAVE)
b.gable_roof(EAVE,RIDGE,axis=[0.57,0.82])         # side-gable, ridge parallel to SE front
b.face_openings(1,3,0.85,2.5,w=0.8,door_at=1)   # SE front door flanked 9/1 windows
b.face_openings(0,1,3.15,3.85,w=1.25,arch=True)  # SW gable lunette
b.face_openings(2,1,3.15,3.85,w=1.25,arch=True)  # NE gable lunette
b.face_openings(0,2,0.9,2.45,w=0.85)             # indep: two 6/1 on SW side per text (was NW e3), below SW lunette
# shed-roofed wing on NE gable end (photo p3)
b.box("wall",3.15,3.15,0,2.3,2.0,1.7,yaw=0.95)
b.box("glass",3.95,2.35,0.95,1.95,0.75,0.14,yaw=0.95); b.box("glass",2.35,3.95,0.95,1.95,0.75,0.14,yaw=0.95)  # wing two six-light windows (text)
# sloped shed roof: high at main wall, low at outer edge (was flat slab)
_w=[(1.9,1.9),(4.4,4.4)]; _u=[0.57,0.82]; _v=[0.82,-0.57]
_c=[(3.15+_v[0]*1.15,3.15+_v[1]*1.15),(3.15-_v[0]*1.15,3.15-_v[1]*1.15)]
b.quad("roof",[ _c[0][0]-_u[0]*1.05,2.15,-(_c[0][1]-_u[1]*1.05)],[ _c[1][0]-_u[0]*1.05,2.15,-(_c[1][1]-_u[1]*1.05)],[ _c[1][0]+_u[0]*1.05,2.65,-(_c[1][1]+_u[1]*1.05)],[ _c[0][0]+_u[0]*1.05,2.65,-(_c[0][1]+_u[1]*1.05)])
# door hood + panel boards on front
a,c=b.edges()[1]; n,L=b.outward(a,c); mid=[(a[0]+c[0])/2,(a[1]+c[1])/2]
b.box("roof",mid[0]+n[0]*0.42,mid[1]+n[1]*0.42,2.40,2.60,1.5,0.95,yaw=0.95); b.box("trim",mid[0]+n[0]*0.75,mid[1]+n[1]*0.75,1.95,2.42,0.12,0.12)  # door hood + bracket post
for t in (0.02,0.34,0.66,0.98):
    x=a[0]+(c[0]-a[0])*t+n[0]*0.05; y=a[1]+(c[1]-a[1])*t+n[1]*0.05
    b.box("trim",x,y,0,EAVE,0.14,0.07,yaw=0.95)
b.box("accent",0.2,0.9,RIDGE-0.4,RIDGE+0.75,0.2,0.2)   # stovepipes (photo p3)
b.box("accent",1.15,2.15,RIDGE-0.55,RIDGE+0.6,0.2,0.2)
finish(b,["side-gabled and measures 14 feet by 18 feet with a 6-foot 6-inch by 10-foot shed roofed wing",
 "Each gable end contains a revival style lunette with a fake voussoir",
 "Centered in the middle panel on the front (southeast) facade is a door",
 "clapboards are set in panels created by corner boards and vertical boards placed at third points on the long sides"],
 ["'3 Forks' roof lettering not modeled","Wing placement on NE gable end from photo p3; footprint may already include wing, so wing may double-count area - flagged","Fanlight glazing simplified to arched glass"],
 "Footprint 8.6x8.6m/38m2 diamond vs text 4.3x5.5m + 2.0x3.0m wing (~30m2); polygon oversized/rotated SE-facing as text. Overture h1.46 rejected, ridge 4.75 from photo proportions.",
 EAVE,RIDGE+0.75,[1,3],az=35)

# --- county-package candidate (2026-12-29 redo, 98001340 Airway Radio Station): this bespoke
# script's legacy finish writes models/montana/by-gers/fa8697f8-b6d2-401f-b2b4-bbd16d58129c/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/fa8697f8-b6d2-401f-b2b4-bbd16d58129c/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
