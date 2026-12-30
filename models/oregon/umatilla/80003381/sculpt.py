# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'68740935-092f-4cad-bbde-fd6bc23ddf58','version':2,
  'outline':[[-118.786433,45.6700244],[-118.7864147,45.6699949],[-118.7864717,45.6699776],[-118.7864901,45.6700071],[-118.7868313,45.6699035],[-118.7867579,45.6697855],[-118.7860292,45.6700031],[-118.7861082,45.670123],[-118.786433,45.6700244]]},
]
footprints.use(FOOTPRINTS, name='Bowman Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="80003381"; AZ=20  # render1 showed north; flip to south principal facade
# INDEPENDENT REVIEW: nomination Text+Photos cache read/viewed. Was substitute:
# not opened). Substitute: Pendleton tour/Wikipedia + snippet facts - 1906
# 3-story 50x200ft red pressed-brick, American Renaissance/Richardsonian
# Romanesque centre: south long facade, central bay strip pilasters +
# triangular parapet crest, tripartite centre windows (2nd trabeated, 3rd
# arcuated), arched Romanesque entry portal, belt course/hood mouldings,
# classical sheet-metal cornice, plain attic parapet mission-tile cap,
# segmental-arch ground openings, porte-cochere gone (omitted).
# NOT photo-reviewed.
b=B(REF,wall=(0.60,0.31,0.23),roof=(0.40,0.34,0.30),trim=(0.78,0.70,0.58),accent=(0.55,0.42,0.30))
b.walls(11.4)
# flat roof triangulated to ACTUAL polygon (ear-clip) - fan roof covered the
# north lightwell notch in render2
_pts=list(b.pts)
_area=sum(_pts[i][0]*_pts[(i+1)%len(_pts)][1]-_pts[(i+1)%len(_pts)][0]*_pts[i][1] for i in range(len(_pts)))
if _area<0: _pts=_pts[::-1]
def _cross(o,a,c): return (a[0]-o[0])*(c[1]-o[1])-(a[1]-o[1])*(c[0]-o[0])
_idx=list(range(len(_pts))); _guard=0
while len(_idx)>3 and _guard<500:
    _guard+=1; _done=False
    for _k in range(len(_idx)):
        _i0,_i1,_i2=_idx[_k-1],_idx[_k],_idx[(_k+1)%len(_idx)]
        _a,_bb,_c=_pts[_i0],_pts[_i1],_pts[_i2]
        if _cross(_a,_bb,_c)<=0: continue
        if any(_j not in (_i0,_i1,_i2) and _cross(_a,_bb,_pts[_j])>=0 and _cross(_bb,_c,_pts[_j])>=0 and _cross(_c,_a,_pts[_j])>=0 for _j in _idx): continue
        b.tri("roof",b.P(_a,11.4),b.P(_bb,11.4),b.P(_c,11.4)); del _idx[_k]; _done=True; break
    if not _done: break
if len(_idx)==3: b.tri("roof",*[b.P(_pts[_j],11.4) for _j in _idx])
band(b,3.85,4.15,"trim",0.12); band(b,7.55,7.85,"trim",0.12)   # belt courses
band(b,10.85,11.45,"trim",0.28)                               # classical cornice
band(b,11.45,12.15,"wall",0.05)                               # attic parapet
band(b,12.15,12.38,"accent",0.16)                             # mission-tile cap
# south facade edge5 (61.6m): regular bays, centre tripartite + crest + portal
panels(b,5,33,4.55,7.25,w=0.72)   # photo-counted ~33 bays (was 17, half density)
panels(b,5,33,8.25,10.55,w=0.72,arch=True)
panels(b,5,15,0.75,3.35,w=1.25,arch=True)
a,c=b.edges()[5]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
for dt in (-3.4,3.4):  # wide strip pilasters flanking centre bay
    b.box("wall",mx+math.cos(yaw)*dt+n[0]*0.18,my+math.sin(yaw)*dt+n[1]*0.18,0,11.4,1.15,0.36,yaw=yaw)
b.box("trim",mx+n[0]*0.02,my+n[1]*0.02,0,3.9,3.1,0.10,yaw=yaw)  # render2 portal trim covered door      # portal surround
b.box("door",mx+n[0]*0.34,my+n[1]*0.34,0,3.45,2.15,0.30,yaw=yaw, ) if False else None
panels(b,5,1,0,3.45,w=2.15,arch=True,doors=(0,))
# triangular parapet crest over centre
cs,sn=math.cos(yaw),math.sin(yaw)
p=lambda dx,h:[mx+dx*cs+n[0]*0.15,h,-(my+dx*sn+n[1]*0.15)]
b.tri("wall",p(-2.6,12.15),p(2.6,12.15),p(0,13.15))  # low crest in photos (was 13.9)
b.tri("trim",p(-1.7,12.4),p(1.7,12.4),p(0,12.95))
# ends + north elevations: plainer window rows
for idx,cnt in [(4,6),(6,6),(3,13),(7,12)]:  # east end 6 bays in photos (was 3)
    panels(b,idx,cnt,4.55,7.25,w=0.8); panels(b,idx,cnt,8.25,10.55,w=0.8,arch=True)
    panels(b,idx,max(3,cnt//2),0.75,3.35,w=1.15,arch=True)
# strip pilasters between south bays (two-story arcade, nomination/photos)
for k in range(1,33):
    t=k/33; x=a[0]+(c[0]-a[0])*t+n[0]*0.10; y=a[1]+(c[1]-a[1])*t+n[1]*0.10
    b.box("wall",x,y,3.85,11.4,0.34,0.20,yaw=yaw)
# centre tripartite emphasis: grouped tall windows both upper floors
for dt in (-1.15,0,1.15):
    for h0,h1 in [(4.55,7.25),(8.25,10.55)]:
        b.box("glass",mx+math.cos(yaw)*dt+n[0]*0.22,my+math.sin(yaw)*dt+n[1]*0.22,h0,h1,0.85,0.16,yaw=yaw)
finish(b,11.4,13.15,
 ["Nomination Text+Photos read/viewed in independent review: 1906 3-story 50x200ft red pressed brick, south facade two-story arcade of strip pilasters (~33 narrow bays photo-counted, 3rd arcuated/2nd trabeated), central pilastered section tripartite windows + low triangular crest, Richardsonian portal, belt courses, classical sheet-metal cornice, attic parapet mission-tile cap, east end 6 bays",
  "Footprint 61.6x~14.4m matches 200x50ft; south edge5 is principal facade"],
 ["Bay count photo-counted approx 33 south/6 east (perspective); porte-cochere omitted as documented gone; heights estimated; independent review doubled bay density, added pilasters/tripartite centre, lowered crest, ear-clipped roof so north notch is open",
  "Render1/2 iteration in README.md"],
 materials=[{"kind":"nominationText","cache":"conflation/oregon/cache/80003381-Text.pdf"},{"kind":"nominationPhotos","cache":"conflation/oregon/cache/80003381-Photos.pdf"}],
 az=AZ,height_note="Estimated 3-story eave/cornice 11.4m, crest 13.15m; no Overture height, floors=3")
