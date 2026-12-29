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
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,heldReason=None,materials=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":heldReason,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/big_horn/91000377/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"materials":materials or [],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":{"reviewer":"independent tranche 2, did not sculpt","iteration":3,"gaps":gaps},"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"]}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"held" if held else "publishable")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=16,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts); c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def cone(b,cx,cy,r,h,mat="roof",n=24,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 apex=[cx,h,-cy]
 for i in range(n): b.tri(mat,b.P(pts[i],0),b.P(pts[(i+1)%n],0),apex)
 return pts
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof",yaw=0):
 pts=rect(cx,cy,sx,sy,yaw); hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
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
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 # planar gable in local frame, optionally yaw-rotated about (cx,cy)
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  b.quad("roof",R(x0-over,y0-over,eave),R(x1+over,y0-over,eave),R(x1+over,cy,ridge),R(x0-over,cy,ridge))
  b.quad("roof",R(x1+over,y1+over,eave),R(x0-over,y1+over,eave),R(x0-over,cy,ridge),R(x1+over,cy,ridge))
  for sgn in (-1,1):
   x=cx+sgn*sx/2; b.tri(gable_mat,R(x,y0,eave),R(x,y1,eave),R(x,cy,ridge))
 else:
  b.quad("roof",R(x1+over,y0-over,eave),R(x1+over,y1+over,eave),R(cx,y1+over,ridge),R(cx,y0-over,ridge))
  b.quad("roof",R(x0-over,y1+over,eave),R(x0-over,y0-over,eave),R(cx,y0-over,ridge),R(cx,y1+over,ridge))
  for sgn in (-1,1):
   y=cy+sgn*sy/2; b.tri(gable_mat,R(x0,y,eave),R(x1,y,eave),R(cx,y,ridge))
def hip_prism(b,cx,cy,sx,sy,eave,ridge,over=0.4,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2-over,cx+sx/2+over,cy-sy/2-over,cy+sy/2+over
 rl=max(0.6,(sx-sy)/2) if sx>=sy else 0
 if sx>=sy:
  r1,r2=R(cx-rl,cy,ridge),R(cx+rl,cy,ridge)
  b.quad("roof",R(x0,y0,eave),R(x1,y0,eave),r2,r1); b.quad("roof",R(x1,y1,eave),R(x0,y1,eave),r1,r2)
  b.tri("roof",R(x0,y1,eave),R(x0,y0,eave),r1); b.tri("roof",R(x1,y0,eave),R(x1,y1,eave),r2)
 else:
  rl=max(0.6,(sy-sx)/2); r1,r2=R(cx,cy-rl,ridge),R(cx,cy+rl,ridge)
  b.quad("roof",R(x1,y0,eave),R(x1,y1,eave),r2,r1); b.quad("roof",R(x0,y1,eave),R(x0,y0,eave),r1,r2)
  b.tri("roof",R(x0,y0,eave),R(x1,y0,eave),r1); b.tri("roof",R(x1,y1,eave),R(x0,y1,eave),r2)
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step
def crenellate(b,cx,cy,sx,sy,h,mat="wall",step=0.55):
 x=cx-sx/2
 while x<=cx+sx/2:
  b.box(mat,x,cy-sy/2,h,h+0.42,0.32,0.22); b.box(mat,x,cy+sy/2,h,h+0.42,0.32,0.22); x+=step
 y=cy-sy/2+step
 while y<cy+sy/2:
  b.box(mat,cx-sx/2,y,h,h+0.42,0.22,0.32); b.box(mat,cx+sx/2,y,h,h+0.42,0.22,0.32); y+=step
REF="91000377"; AZ=60
# Evidence: 1917 Francis Kopriva House, 1.5-story Craftsman wood frame, poured
# concrete foundation, gabled wood-shingle roof dormers north+south each 3/1
# window, front entry porch off-center east broad gable now glassed 3/1 sash,
# small south window bay, 1st beveled lap siding 2nd wood shingle siding,
# central brick chimney corbelled cap, exposed rafter eaves knee brackets,
# concrete stoop wrought-iron railing. Photos: dark shingle upper/light lower,
# east glassed porch, N/S dormers, low broad roof.
# Footprint 14.2x9.0m rect long E-W, front east short edge.
b=B(REF,wall=(0.78,0.74,0.66),roof=(0.38,0.34,0.3),trim=(0.88,0.85,0.78),accent=(0.45,0.4,0.36))
b.colors["shingle"]=(0.42,0.36,0.3); b.colors["brick"]=(0.52,0.33,0.27)
cx,cy=b.cx,b.cy; orig=list(b.pts)
b.walls(0.55,mat="stone"); b.walls(2.95,0.5,mat="wall")          # lap siding 1st
b.walls(4.15,2.95,mat="shingle")                                  # shingle 2nd/gable zone
gable_prism(b,cx,cy,14.2,9.0,4.15,6.25,axis="x",over=0.65,gable_mat="shingle")
setpts(b,orig)
# windows: south e0, north e2, west e3, east e1 (pts e0 north? order (5.7,3.5),(-8.4,3.7),(-8.6,-5.3),(5.6,-5.5): e0 north,e1 west,e2 south,e3 east)
panels(b,0,3,1.15,2.75,w=0.95); panels(b,2,3,1.15,2.75,w=0.95)
panels(b,1,2,1.15,2.75,w=0.95); panels(b,1,2,3.3,3.95,w=0.7)
panels(b,3,2,3.3,3.95,w=0.7)
# dormers north+south: gabled, 3/1 window
for s in (-1,1):
 dy=s*3.3
 b.box("shingle",cx-1.0,cy+dy,4.3,5.5,1.6,1.35)
 gable_prism(b,cx-1.0,cy+dy,1.9,1.65,5.5,6.15,axis="y",over=0.22,gable_mat="shingle")
 b.box("trim",cx-1.0,cy+dy+s*0.72,4.55,5.5,0.95,0.14)
 b.box("glass",cx-1.0,cy+dy+s*0.8,4.7,5.35,0.72,0.14)
# east glassed entry porch off-center (south of center), broad gable, stoop
px,py=cx+7.85,cy-1.6
b.box("wall",px,py,0,2.75,1.9,4.6)
for _dy in (-1.3,0,1.3): b.box("glass",px+0.98,py+_dy,0.8,2.45,0.14,1.15)
b.box("trim",px+1.02,py,1.55,1.68,0.12,4.4)
for _dy in (-1.95,-0.65,0.65,1.95): b.box("trim",px+1.0,py+_dy,0.5,2.7,0.16,0.16)
b.box("glass",px,py-2.33,0.65,2.55,1.6,0.14); b.box("glass",px,py+2.33,0.65,2.55,1.6,0.14)
gable_prism(b,px,py,2.3,5.2,2.75,3.85,axis="x",over=0.35,gable_mat="shingle")
b.box("stone",px+1.35,py,0,0.32,0.9,2.2)
# small south window bay
b.box("wall",cx+3.4,cy-4.85,0.5,2.95,2.6,0.95)
b.box("glass",cx+3.4,cy-5.36,1.15,2.7,1.9,0.14)
shed(b,cx+3.4,cy-4.85,2.9,1.25,3.35,3.05,0,1)
# central brick chimney corbelled cap + knee brackets eaves
b.box("brick",cx+0.6,cy,5.65,7.1,0.65,0.65); b.box("brick",cx+0.6,cy,7.1,7.38,0.88,0.88)
for s in (-1,1):
 for i in range(6):
  b.box("accent",cx-6+i*2.4,cy+s*4.45,3.9,4.12,0.13,0.26)
finish(b,4.15,7.38,
 ["Text: 1917 1.5-story Craftsman, concrete foundation, gabled wood-shingle roof N/S dormers 3/1, east off-center glassed porch broad gable, south bay, lap 1st/shingle 2nd siding, central brick chimney corbelled, exposed rafters knee brackets, concrete stoop",
  "Photos viewed: shingled upper gables/dormers, east glassed porch, broad low roof, south bay"],
 ["Siding/shingle texture suggested by color bands only","Porch extends east beyond footprint; rear balcony in photo not in text, not modeled"],
 "Footprint 14.2x9.0m rectangle long E-W consistent with east-front house",
 materials=["weatherboard lap siding","wood shingle siding+roof","concrete foundation","brick chimney"])

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/"models/montana/by-gers"/record(REF)["match"]["gers"]/"model.gltf", _Path(__file__).resolve().parent / 'candidate.gltf')
