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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","held":held,"heldReason":held_reason,"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/94000906/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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

REF="94000906"; AZ=215
INDEP='S elevation had 9 invented rectangular windows vs photo/text 3 arched (one door) + upper door; corrected S fenestration and shifted/narrowed rear gable north with brick build-up on S per text.'  # independent review tranche 3, reviewer did not sculpt
# 2-story brick western commercial, flat asphalt roof, corbelled cornice,
# concrete sills/keystones, 2-story gabled rear wing, remodeled stucco
# storefront, fluted pilaster bases, upper paired double-hung in relieving
# arches. Footprint 19.9 deep x 8.1 wide, front short E edge e3.
b=B(REF,wall=(0.60,0.38,0.30),roof=(0.32,0.30,0.28),trim=(0.82,0.78,0.70),accent=(0.75,0.70,0.62))
b.cx0,b.cy0=b.cx,b.cy; u,v=frame(b); LX,LY=dims_local(b,u,v)
b.walls(0.7,mat="stone"); b.walls(6.9,0.6,mat="wall")
band(b,6.35,6.95,"wall",0.16); band(b,6.95,7.25,"trim",0.10)  # corbelled cornice+cap
lbox(b,u,v,"roof",0,0,6.9,7.2,LX+0.4,LY+0.4)  # flat slab (fan flat_roof rendered sloped)
lgable(b,u,v,-LX*0.30,LY*0.15,LX*0.40,LY*0.66,6.9,8.5,axis="x",over=0.25,gable_mat="wall")  # INDEP: rear gable shifted N
lbox(b,u,v,"wall",-LX*0.30,-LY/2+0.32,6.9,7.32,LX*0.40,0.62)  # S side built up brick to flat-roof line (text)
panels(b,3,3,0.2,3.0,w=1.55,mat="accent",door_at=1,door_h0=0.05)  # stucco storefront
panels(b,3,2,4.15,6.15,w=1.15,arch=True)                # paired upper, relieving arches
for dy in (-LY/2+0.35,LY/2-0.35): lbox(b,u,v,"trim",LX/2-0.1,dy,0,3.3,0.55,0.55)  # pilaster bases
panels(b,0,1,4.0,6.2,w=0.8)  # INDEP: S upper door (ex-connection)
panels(b,0,3,1.0,2.8,w=0.9,arch=True)  # S 3 arched windows, one converted to door (text/photo)
panels(b,2,5,4.15,6.0,w=0.85); panels(b,2,3,1.1,2.7,w=0.85)   # N side (orig brick)
panels(b,1,2,4.0,5.8,w=0.85)                            # rear wing
b.chimney(-LX*0.30,0,h=9.2)
finish(b,6.9,9.2,["Text: 2-story brick, flat roof, corbelled cornice, concrete keystones/sills, rear 2-story gabled wing, stucco storefront, pilaster bases, paired upper windows in relieving arches","Photos viewed: brick block, arched upper front pair, plain S wall w/ painted sign, storefront"],
["Painted wall sign not reproduced (no textures)","Rear wing gable sits over rear third per text; exact junction inferred"],None)

# --- county-package candidate (2026-12-29 redo, 94000906 O'Neil Lumber Company Office): this bespoke
# script's legacy finish writes models/montana/by-gers/0287a486-937a-4422-a96f-a59a178b7785/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/0287a486-937a-4422-a96f-a59a178b7785/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
