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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/park/05001177/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="05001177"; AZ=30
# Evidence: John Hepburn Place, 1935 Rustic residence (F-1) 1-story T-plan
# intersecting gables asphalt shingles, half-log veneer (vertical gable ends,
# diagonal west), half-log corner boards, overhanging eaves boxed rafters,
# extended purlins, diamond gable windows N/S, 3/1 windows, full-width screened
# porch east facade roof extended, half-log lower porch, central entry paired
# windows, rear north porch, brick/block chimneys, concrete foundation w/
# obsidian cobbles. Complex: windmill 50ft, garages, sheds, trailer (not in
# footprint). Photos: low dark log house, gable, screened porch, windmill apart.
# Footprint rotated rect 10.3x5.9m long axis NE-SW; assumed residence.
b=B(REF,wall=(0.45,0.36,0.28),roof=(0.32,0.3,0.28),trim=(0.6,0.5,0.4),accent=(0.35,0.28,0.22))
cx,cy=b.cx,b.cy; yaw=math.atan2(b.pts[1][1]-b.pts[0][1],b.pts[1][0]-b.pts[0][0])
b.walls(0.4,mat="stone"); b.walls(3.1,0.35,mat="wall"); logstripes(b,3.1,step=0.38)
# main gable along long axis (local x=yaw), cross gable rear
gable_prism(b,cx,cy,10.3,5.9,3.1,5.0,axis="x",over=0.45,yaw=yaw,gable_mat="wall")
u=[math.cos(yaw),math.sin(yaw)]; v=[-math.sin(yaw),math.cos(yaw)]
rx,ry=cx-u[0]*2.6,cy-u[1]*2.6
gable_prism(b,rx,ry,5.6,5.9,3.1,4.8,axis="y",over=0.4,yaw=yaw,gable_mat="wall")
# extended purlin ends at gable peaks
for s in (-1,1):
 b.box("trim",cx+u[0]*5.35*s,cy+u[1]*5.35*s,4.88,5.02,0.55,0.15,yaw=yaw)
# screened porch along SE long edge (local -v side): posts, screen band, shed roof
for d in (-4.2,-2.1,0,2.1,4.2):
 x,y=cx+u[0]*d-v[0]*3.85,cy+u[1]*d-v[1]*3.85
 b.box("trim",x,y,0,2.55,0.18,0.18,yaw=yaw)
px,py=cx-v[0]*3.5,cy-v[1]*3.5
b.box("accent",px,py,0,0.95,9.6,0.14,yaw=yaw)      # half-log lower porch
b.colors["screen"]=(0.56,0.52,0.44); b.box("screen",px,py,1.0,2.45,9.6,0.1,yaw=yaw)  # screens (not glass)
for d in (-4.8,-3.6,-2.4,-1.2,0,1.2,2.4,3.6,4.8): b.box("accent",px+u[0]*d-v[0]*0.08,py+u[1]*d-v[1]*0.08,0.95,2.5,0.09,0.09,yaw=yaw)
b.box("accent",px-v[0]*0.08,py-v[1]*0.08,1.68,1.78,9.6,0.08,yaw=yaw)
shed(b,px,py,9.9,1.7,3.08,2.62,-v[0],-v[1],yaw=yaw)
# windows/door on long edges e0/e2, diamond gable windows ends
panels(b,2,2,1.15,2.55,w=0.95)  # rear only; porch-side openings are behind screens
for s in (-1,1):
 b.box("glass",cx+u[0]*5.22*s,cy+u[1]*5.22*s,3.85,4.35,0.5,0.12,yaw=yaw+math.pi/2)
# chimneys
b.box("accent",cx+u[0]*1.8,cy+u[1]*1.8,4.8,5.55,0.65,0.65,yaw=yaw)
b.box("stone",cx-u[0]*3.4,cy-u[1]*3.4,4.65,5.3,0.58,0.58,yaw=yaw)
finish(b,3.1,5.55,
 ["Text: 1935 Rustic 1-story T-plan intersecting gables, half-log veneer/corner boards, diamond gable windows, 3/1 sash, full-width screened east porch half-log lower zone, extended purlins, chimneys, cobble concrete foundation",
  "Photos viewed: low dark half-log house, gable roof, screened porch; windmill/outbuildings separate in overview"],
 ["Complex of 11 features; footprint assumed residence only, windmill/garages/sheds/trailer not modeled (separate footprints)","T-plan compressed into rotated rectangle footprint; porch extends beyond footprint SE edge"],
 "Footprint 10.3x5.9m rotated rectangle plausible for residence within 5-building complex; other contributing buildings not in this polygon",
 materials=["half-log veneer","asphalt shingle roof","concrete/cobble foundation"])

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/012d5230-449c-4a2f-bc68-035c49d10472/model.gltf",
        _here.parent / "models-by-gers/012d5230-449c-4a2f-bc68-035c49d10472.gltf",
        _repo / "public/models/montana/05001177.gltf",
        _here / "model.gltf",
        _here / "05001177.gltf",
        _here / "012d5230-449c-4a2f-bc68-035c49d10472.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 05001177 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 05001177 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
