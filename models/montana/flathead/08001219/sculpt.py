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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","held":held,"heldReason":held_reason,"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/08001219/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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

REF="08001219"; AZ=215
INDEP='Single roof over whole 19.1m envelope erased main/addition split; split main frontal gable (porch under extended roof, knee wall/posts, no slab porch) from lower back addition, kept S cross gable.'  # independent review tranche 3, reviewer did not sculpt
# c1910 1.5-story frontal-gable log cabin, peeled notched logs clay daub,
# screened porch log knee walls under extended gable front (lake/W), multi-
# light double-hung N/W, corrugated aluminum roof, S cross-gabled board-
# batten addition 1965, back clapboard addition c1975. Photo SW from lake:
# steep gable, dark logs, porch, garage separate R (non-contributing).
# Footprint 19.1x9.1m incl additions.
b=B(REF,wall=(0.42,0.32,0.22),roof=(0.50,0.50,0.49),trim=(0.55,0.44,0.32),accent=(0.30,0.22,0.15))
b.cx0,b.cy0=b.cx,b.cy; u,v=frame(b); LX,LY=dims_local(b,u,v)
b.walls(3.1,mat="wall"); logstripes(b,3.1,step=0.34)
lgable(b,u,v,-LX*0.20,0,LX*0.66,LY,3.1,6.3,axis="x",over=0.55)  # INDEP: main frontal gable only
lgable(b,u,v,LX*0.34,0,LX*0.38,LY-0.7,3.05,5.35,axis="x",over=0.35,gable_mat="trim")  # lower back addition roofline
for _dy in (-LY/2+0.7,0,LY/2-0.7): lbox(b,u,v,"trim",-LX/2-0.55,_dy,0,2.85,0.2,0.2)  # porch posts under extended gable
lbox(b,u,v,"accent",-LX/2-0.55,0,0,0.95,0.35,LY-1.4)  # log knee wall, screened porch recessed
lbox(b,u,v,"trim",2.5,-LY/2+1.15,0,3.0,6.5,2.3)         # S board-batten addition (inset)
lgable(b,u,v,2.5,-LY/2+1.15,6.5,2.6,3.0,4.5,axis="y",over=0.3,gable_mat="trim")  # its cross gable
lbox(b,u,v,"accent",LX/2-2.6,0,0,3.05,5.2,LY-1.2)       # back clapboard addition mass
panels(b,0,3,1.0,2.45,w=0.95,door_at=1)                 # front door+multi-light
panels(b,1,6,1.0,2.4,w=0.9); panels(b,3,6,1.0,2.4,w=0.9)  # long sides
panels(b,2,2,1.0,2.4,w=0.9)
b.chimney(LX/4,0,h=6.7)
finish(b,3.1,6.7,["Text: 1.5-story frontal-gable notched-log cabin, screened porch log knee walls under extended roof, multi-light sash, corrugated aluminum roof, S cross-gabled board-batten + back clapboard additions","Photo viewed: SW lake elevation, steep gable dark log cabin + porch; garage separate non-contributing, not modeled"],
["Screening rendered as open porch; log notching via stripes","19.1m footprint includes additions; main/addition split inferred"],
"Footprint 19.1x9.1m rect = cabin+additions envelope; garage excluded")

# --- county-package candidate (2026-12-29 redo, 08001219 Beck, Alice, Cabin): this bespoke
# script's legacy finish writes models/montana/by-gers/ebbdab5f-6a69-4e33-9613-c4f05aed09fd/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/ebbdab5f-6a69-4e33-9613-c4f05aed09fd/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
