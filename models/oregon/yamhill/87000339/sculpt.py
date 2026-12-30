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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'7e9a8eb1-7304-47a5-81cc-876b138fe7c3','version':3,
  'outline':[[-123.0843472,45.216262],[-123.0840572,45.2164183],[-123.0841179,45.2164742],[-123.084023,45.2165244],[-123.0843468,45.2168283],[-123.0847773,45.2166006],[-123.0845346,45.2163728],[-123.0846508,45.2163067],[-123.0849115,45.2165326],[-123.0851024,45.216433],[-123.08469,45.2160681],[-123.0844929,45.2161783],[-123.0843472,45.216262]]},
]
footprints.use(FOOTPRINTS, name='Dayton High School')
from _oregon_tranche1_helpers import panels, band
from _oregon_finish import finish
REF="87000339"; AZ=340
# Evidence (text read, photo viewed): Dayton High School 1935-37, PWA,
# Modernistic/Art Deco. Long one-story rectangular plan, separate wing
# houses stage+gymnasium, concrete foundation, red brick header bond,
# gable roof partially hidden by stepped brick parapet on south facade,
# rowlock/soldier cornice coursing, 1/1 double-hung sash, double entry
# door w/ 3 lights + multi-paned transom, additions north+west, faces SE
# onto Ferry St. Photo: central stepped parapet pavilion lettered
# DAYTON HIGH SCHOOL, chevron entry surround, flanking wings w/ tall
# grouped windows + narrow slits near pavilion, flagpole.
# Footprint (3235m2) is whole current complex incl. additions/gym.
b=B(REF, wall=(0.52,0.27,0.21), roof=(0.34,0.30,0.28), trim=(0.78,0.72,0.62), accent=(0.38,0.20,0.16))
b.colors["stone"]=(0.60,0.58,0.54); b.colors["glass"]=(0.24,0.30,0.34)
EAVE=5.1
b.walls(0.7, mat="stone")              # concrete foundation
b.walls(EAVE, 0.65, mat="wall")        # red brick, footprint-rooted
band(b, EAVE-0.45, EAVE-0.05, "accent", 0.12)   # soldier/rowlock cornice
b.flat_roof(EAVE, overhang=0.05)       # base roof plane for additions/gym massing
# Independent review: text says a GABLE roof partially hidden by the stepped
# south parapet -- render2 was a flat slab. Add the pitched roof over the
# SE historic front strip (ridge parallel to front, inferred orientation,
# labelled in gaps), rising behind the parapet to 7.3m.
front=[b.pts[10],b.pts[11],b.pts[0],b.pts[1]]  # SE front polyline edges 10,11,0
inw=(-0.62,0.79)  # inward normal of SE front
def offpt(p,d): return [p[0]+inw[0]*d,p[1]+inw[1]*d]
for i in range(len(front)-1):
    a,c=front[i],front[i+1]
    ra,rc=offpt(a,13.0),offpt(c,13.0); ba,bc=offpt(a,25.0),offpt(c,25.0)
    b.quad("roof",b.P(a,EAVE+0.3),b.P(c,EAVE+0.3),b.P(rc,7.3),b.P(ra,7.3))
    b.quad("roof",b.P(rc,7.3),b.P(bc,EAVE+0.3),b.P(ba,EAVE+0.3),b.P(ra,7.3))
# SE front edges 10,11,0: tall grouped windows
for idx,cnt in ((10,6),(11,4),(0,8)):
    panels(b, idx, cnt, 1.15, 3.95, w=1.25)
# other elevations: regular sash (gym/addition walls plainer)
for idx in (3,4,5,7,9):
    panels(b, idx, max(3,int(math.hypot(b.edges()[idx][1][0]-b.edges()[idx][0][0],
              b.edges()[idx][1][1]-b.edges()[idx][0][1])//7)), 1.5, 3.6, w=1.1)
# central stepped-parapet entrance pavilion on SE front (edge0, photo)
a,c=b.edges()[0]; n,L=b.outward(a,c)
mx=a[0]+(c[0]-a[0])*0.42; my=a[1]+(c[1]-a[1])*0.42
yaw=math.atan2(c[1]-a[1], c[0]-a[0])
for i,(w,h) in enumerate(((15.0,6.4),(11.5,7.6),(8.0,8.8))):   # Art Deco steps (photo proportion)
    b.box("wall", mx+n[0]*(0.55-i*0.12), my+n[1]*(0.55-i*0.12), 0, h, w, 1.1, yaw=yaw)
    b.box("trim", mx+n[0]*(0.62-i*0.12), my+n[1]*(0.62-i*0.12), h-0.28, h, w+0.25, 1.15, yaw=yaw)
# lettering band (DAYTON HIGH SCHOOL in photo; band only, no textures) + slit windows flanking pavilion
b.box("trim", mx+n[0]*1.02, my+n[1]*1.02, 7.55, 8.15, 7.6, 0.22, yaw=yaw)
for s in (-1,1):
    sx=mx+math.cos(yaw)*s*6.4+n[0]*0.25; sy=my+math.sin(yaw)*s*6.4+n[1]*0.25
    b.box("glass", sx, sy, 1.6, 4.3, 0.55, 0.2, yaw=yaw)   # narrow slit windows (photo)
# chevron canopy over entry (photo, abstracted as angled slab)
b.box("accent", mx+n[0]*1.75, my+n[1]*1.75, 4.55, 4.85, 4.6, 1.5, yaw=yaw)
# entry: double door + transom + chevron surround (abstracted)
b.box("accent", mx+n[0]*1.15, my+n[1]*1.15, 0, 4.5, 3.4, 0.25, yaw=yaw)
b.box("door",   mx+n[0]*1.30, my+n[1]*1.30, 0.05, 2.7, 2.2, 0.18, yaw=yaw)
b.box("glass",  mx+n[0]*1.30, my+n[1]*1.30, 2.85, 4.1, 2.4, 0.18, yaw=yaw)
# flagpole in front (photo)
fx,fy=mx+n[0]*7.0,my+n[1]*7.0
b.box("trim", fx, fy, 0, 9.5, 0.12, 0.12)
finish(b, EAVE, 8.8,
 ["Text: long 1-story rectangular, gym/stage wing, concrete foundation, red brick header bond, gable roof hidden by stepped brick south parapet, rowlock/soldier cornice, 1/1 sash, double entry w/ transom, additions N+W, faces SE",
  "Photo viewed: central stepped Art Deco parapet pavilion lettered DAYTON HIGH SCHOOL, chevron entry, tall grouped windows, slit windows, flagpole"],
 ["Footprint is whole current complex incl. non-historic additions/gym (3235m2); historic SE front + pavilion modelled in detail, rear/addition massing at uniform 1-story eave - gym volume not distinguished in queue data",
  "Overture heightM 5.44 approx eave+parapet, consistent; pavilion 8.8m + gable ridge 7.3m from photo proportion/text gable roof, ridge orientation inferred parallel to SE front",
  "Lettering not modelled (no textures)"],
 az=AZ, mismatch="footprint includes additions/gym beyond historic core; SE historic front identified by text facing + photo",
 height_note="1 story + stepped parapet; Overture 5.44 consistent")
