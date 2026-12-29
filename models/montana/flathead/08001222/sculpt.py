# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,json,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _batch2_builder import B,record,render,ROOT
# Helpers copied/adapted from pipeline/manual/90001204.py pattern (finish/panels/
# rect/prism/band/logstripes) + local-frame helpers so sub-blocks root in the
# actual rotated Overture footprint. Bespoke body below from nomination text+photos.
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,held_reason=None,label=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":held_reason,
 "nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "match":rec["match"],
 "materials":{"text":rec["nominationTextUrl"],"photos":rec["nominationPhotosUrl"],"asset":rec["nrhpUrl"],"cache":[f"conflation/batch2/cache/{REF}-Text.pdf",f"conflation/batch2/cache/{REF}-Photos.pdf"],"label":label},
 "bestModel":{"kind":"manual","manualNeeded":False},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","held":held,"heldReason":held_reason,"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/08001222/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text read + photo pages viewed (pdftoppm), render-vs-photo iteration x3 incl. independent review; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","label":label,"nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"held":held,"heldReason":held_reason,"iterations":3,"independentReview":globals().get("INDEP",""),"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"]}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"held" if held else "")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step
def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,doors=None,door_h0=0.05):
 a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 dset=set(doors) if doors is not None else ({door_at} if door_at is not None else set())
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
  m="door" if k in dset else mat; hh0=door_h0 if m=="door" else h0
  b.box("trim",x+n[0]*0.05,y+n[1]*0.05,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=yaw)
  b.box(m,x+n[0]*0.10,y+n[1]*0.10,hh0,h1,w,0.14,yaw=yaw)
  if arch:
   b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.30,w*0.74,0.16,yaw=yaw)
   b.box(m,x+n[0]*0.11,y+n[1]*0.11,h1,h1+0.21,w*0.56,0.16,yaw=yaw)
# local frame: u along longest footprint edge (east-ish), v = left perp (north-ish)
def frame(b):
 es=b.edges(); a,c=max(es,key=lambda e:math.hypot(e[1][0]-e[0][0],e[1][1]-e[0][1]))
 u=[c[0]-a[0],c[1]-a[1]]; L=math.hypot(*u); u=[u[0]/L,u[1]/L]
 if u[0]<0: u=[-u[0],-u[1]]
 return u,[-u[1],u[0]]
def LP(b,u,v,x,y): return [b.cx0+u[0]*x+v[0]*y, b.cy0+u[1]*x+v[1]*y]
def lrect(b,u,v,cx,cy,sx,sy): return [LP(b,u,v,cx+dx*sx/2,cy+dy*sy/2) for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def lbox(b,u,v,mat,cx,cy,h0,h,sx,sy):
 pts=lrect(b,u,v,cx,cy,sx,sy); b.walls(h,h0,mat,pts)
 c=LP(b,u,v,cx,cy)
 for i in range(4): b.tri(mat,[c[0],h,-c[1]],b.P(pts[(i+1)%4],h),b.P(pts[i],h))
 return pts
def lgable(b,u,v,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall"):
 # axis x: ridge along local x, gable ends at +-x; axis y: ridge along local y
 def Q(mat,pts3): b.quad(mat,*[[LP(b,u,v,x,y)[0],h,-LP(b,u,v,x,y)[1]] for x,y,h in pts3])
 def T(mat,pts3): b.tri(mat,*[[LP(b,u,v,x,y)[0],h,-LP(b,u,v,x,y)[1]] for x,y,h in pts3])
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  Q("roof",[(x0-over,y0-over,eave),(x1+over,y0-over,eave),(x1+over,cy,ridge),(x0-over,cy,ridge)])
  Q("roof",[(x1+over,y1+over,eave),(x0-over,y1+over,eave),(x0-over,cy,ridge),(x1+over,cy,ridge)])
  T(gable_mat,[(x0,y0,eave),(x0,y1,eave),(x0,cy,ridge)]); T(gable_mat,[(x1,y1,eave),(x1,y0,eave),(x1,cy,ridge)])
 else:
  Q("roof",[(x1+over,y0-over,eave),(x1+over,y1+over,eave),(cx,y1+over,ridge),(cx,y0-over,ridge)])
  Q("roof",[(x0-over,y1+over,eave),(x0-over,y0-over,eave),(cx,y0-over,ridge),(cx,y1+over,ridge)])
  T(gable_mat,[(x0,y0,eave),(x1,y0,eave),(cx,y0,ridge)]); T(gable_mat,[(x1,y1,eave),(x0,y1,eave),(cx,y1,ridge)])
def dims_local(b,u,v):
 xs=[(p[0]-b.cx0)*u[0]+(p[1]-b.cy0)*u[1] for p in b.pts]; ys=[(p[0]-b.cx0)*v[0]+(p[1]-b.cy0)*v[1] for p in b.pts]
 return max(xs)-min(xs),max(ys)-min(ys)

REF="08001222"; AZ=215
INDEP='Cobblestone chimney oversized/above eave and porch was slab; chimney slimmed to eave + stovepipe, main roof extended over screened porch with posts/knee wall, added back porch and SE cinderblock chimney per text.'  # independent review tranche 3, reviewer did not sculpt
# Greve's: 7 contributing of 8 buildings; footprint = Dora Crump main cabin
# (largest): 1.5-story frontal-gable unpeeled cedar log, clay daub, banked
# log pier found., full-width pole screened porch lake side, shingled gable
# ends w/ sliding 6-light pairs, cobblestone chimney N wall to eave, shake/
# asphalt roof. Photos: log cabins in trees, porches, raised piers, stairs.
# Footprint 15.6x7.1m.
b=B(REF,wall=(0.45,0.35,0.25),roof=(0.36,0.32,0.28),trim=(0.60,0.50,0.38),accent=(0.32,0.24,0.17))
b.cx0,b.cy0=b.cx,b.cy; u,v=frame(b); LX,LY=dims_local(b,u,v)
for dx in (-LX/2+1.2,0,LX/2-1.2):                       # banked log piers
 for dy in (-LY/2+0.8,LY/2-0.8): lbox(b,u,v,"accent",dx,dy,0,0.7,0.5,0.5)
b.walls(3.6,0.65,mat="wall"); logstripes(b,3.6,step=0.34)
lgable(b,u,v,-0.8,0,LX+1.7,LY,3.6,6.2,axis="x",over=0.55,gable_mat="trim")  # INDEP: main roof extended over front porch
for _dy in (-LY/2+0.7,0,LY/2-0.7): lbox(b,u,v,"trim",-LX/2-1.45,_dy,0,3.15,0.2,0.2)  # pole porch posts
lbox(b,u,v,"accent",-LX/2-1.45,0,0,0.9,0.3,LY-1.4)  # screened porch knee wall
b.porch(2,width_frac=0.8,h=2.9,depth=1.4)  # shallower back/east porch (text)
lbox(b,u,v,"stone",0,LY/2-0.18,0,3.6,0.95,0.72)  # INDEP: cobblestone chimney to eave only
lbox(b,u,v,"accent",0,LY/2-0.18,3.6,5.05,0.34,0.34)  # stovepipe lengths
lbox(b,u,v,"stone",LX*0.32,-LY*0.20,4.7,6.05,0.52,0.52)  # SE cinderblock roof chimney (text)
panels(b,0,3,1.35,2.85,w=1.0,door_at=1)                 # front door+6-light
panels(b,0,2,4.15,5.15,w=0.85)                          # gable sliding pair
panels(b,1,5,1.5,2.8,w=0.95); panels(b,3,5,1.5,2.8,w=0.95)
panels(b,2,2,1.5,2.8,w=0.95,door_at=0); panels(b,2,2,4.15,5.15,w=0.85)
finish(b,3.6,6.2,["Text: Dora Crump main cabin 1.5-story frontal-gable cedar log, clay daub, log piers, full-width screened porch, shingled gables, cobblestone N chimney","Photos viewed: main + guest log cabins, porches, piers/stairs in forest"],
["Only matched main cabin modeled of 7 contributing buildings","Screening as open porch; shake/asphalt roof split not shown"],
"Complex: footprint 15.6x7.1m single cabin; other 6 contributing not in footprint")

# --- county-package candidate (2026-12-29 redo, 08001222 Greve's Tourist Cabins): this bespoke
# script's legacy finish writes models/montana/by-gers/ebca07e5-7d95-48ad-a725-593e5ea2d060/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/ebca07e5-7d95-48ad-a725-593e5ea2d060/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
