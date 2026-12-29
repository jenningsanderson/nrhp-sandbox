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
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/madison/76001124/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"],"independentReview":'2026-12-27 independent review (did not sculpt): cache text read, 4 photo pages + render2 viewed; porch/balcony read as dangling posts under flat slabs, chinking invisible, chimney oversize grey. Fixed balcony deck/floor, sloped roof over balcony, balustrade+balusters, light chinking stripes, slim brick end chimney, AZ to front/end photo corner; render3 viewed. Held unchanged: 29m2 footprint vs 50x20ft building.'}}
 if held: meta["held"]=True; meta["heldReason"]=held; meta["provenance"]["held"]=True; meta["provenance"]["heldReason"]=held
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"HELD" if held else "publishable")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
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
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",ends=("both",)):
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  b.quad("roof",[x0-over,eave,-(y0-over)],[x1+over,eave,-(y0-over)],[x1+over,ridge,-cy],[x0-over,ridge,-cy])
  b.quad("roof",[x1+over,eave,-(y1+over)],[x0-over,eave,-(y1+over)],[x0-over,ridge,-cy],[x1+over,ridge,-cy])
  for sgn in (-1,1):
   if "both" in ends or ("west" in ends and sgn<0) or ("east" in ends and sgn>0):
    x=cx+sgn*sx/2; b.tri(gable_mat,[x,eave,-y0],[x,eave,-y1],[x,ridge,-cy])
 else:
  b.quad("roof",[x1+over,eave,-(y0-over)],[x1+over,eave,-(y1+over)],[cx,ridge,-(y1+over)],[cx,ridge,-(y0-over)])
  b.quad("roof",[x0-over,eave,-(y1+over)],[x0-over,eave,-(y0-over)],[cx,ridge,-(y0-over)],[cx,ridge,-(y1+over)])
  for sgn in (-1,1):
   if "both" in ends or ("south" in ends and sgn<0) or ("north" in ends and sgn>0):
    y=cy+sgn*sy/2; b.tri(gable_mat,[x0,eave,-y],[x1,eave,-y],[cx,ridge,-y])
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof"):
 pts=rect(cx,cy,sx,sy); hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
class T:
 """Local uv frame: u along U, v along CCW perp; origin (ox,oy) in plan metres."""
 def __init__(s,b,ox,oy,U):
  s.b=b; s.ox,s.oy=ox,oy; L=math.hypot(*U); s.U=(U[0]/L,U[1]/L); s.V=(-s.U[1],s.U[0]); s.yaw=math.atan2(s.U[1],s.U[0])
 def pt(s,u,v): return [s.ox+u*s.U[0]+v*s.V[0], s.oy+u*s.U[1]+v*s.V[1]]
 def P(s,u,v,h): p=s.pt(u,v); return [p[0],h,-p[1]]
 def corners(s,cu,cv,su,sv): return [s.pt(cu+du,cv+dv) for du,dv in [(-su/2,-sv/2),(su/2,-sv/2),(su/2,sv/2),(-su/2,sv/2)]]
 def walls(s,cu,cv,su,sv,h,h0=0.0,mat="wall"):
  pts=s.corners(cu,cv,su,sv); s.b.walls(h,h0,mat,pts); return pts
 def box(s,cu,cv,h0,h,su,sv,mat="wall"):
  p=s.pt(cu,cv); s.b.box(mat,p[0],p[1],h0,h,su,sv,yaw=s.yaw)
 def panel(s,cu,cv,nu,nv,h0,h1,w=0.9,mat="glass",arch=False):
  # panel centred (cu,cv) on face with uv outward normal (nu,nv)
  s.box(cu+nu*0.05,cv+nv*0.05,h0-0.09,h1+0.09,w+0.22 if nv else 0.14,0.14 if nv else w+0.22,"trim")
  s.box(cu+nu*0.10,cv+nv*0.10,h0,h1,w if nv else 0.14,0.14 if nv else w,mat)
  if arch:
   s.box(cu+nu*0.08,cv+nv*0.08,h1,h1+0.30,w*0.74 if nv else 0.16,0.16 if nv else w*0.74,"trim")
   s.box(cu+nu*0.11,cv+nv*0.11,h1,h1+0.21,w*0.56 if nv else 0.16,0.16 if nv else w*0.56,mat)
 def row(s,face,cu,cv,su,sv,count,h0,h1,w=0.9,mat="glass",arch=False,doors=()):
  # face: '+u','-u','+v','-v' of rect cu,cv,su,sv
  for k in range(count):
   t=(k+1)/(count+1)-0.5; m="door" if k in doors else mat; hh0=0.05 if m=="door" else h0
   if face=="+u": s.panel(cu+su/2,cv+t*sv,1,0,hh0,h1,w,m,arch)
   elif face=="-u": s.panel(cu-su/2,cv+t*sv,-1,0,hh0,h1,w,m,arch)
   elif face=="+v": s.panel(cu+t*su,cv+sv/2,0,1,hh0,h1,w,m,arch)
   else: s.panel(cu+t*su,cv-sv/2,0,-1,hh0,h1,w,m,arch)
 def gable(s,cu,cv,su,sv,eave,ridge,axis="u",over=0.35,gable_mat="wall"):
  u0,u1,v0,v1=cu-su/2,cu+su/2,cv-sv/2,cv+sv/2; b=s.b
  if axis=="u":  # ridge along u, slopes +-v, gable ends +-u
   b.quad("roof",s.P(u0-over,v0-over,eave),s.P(u1+over,v0-over,eave),s.P(u1+over,cv,ridge),s.P(u0-over,cv,ridge))
   b.quad("roof",s.P(u1+over,v1+over,eave),s.P(u0-over,v1+over,eave),s.P(u0-over,cv,ridge),s.P(u1+over,cv,ridge))
   for u in (u0,u1): b.tri(gable_mat,s.P(u,v0,eave),s.P(u,v1,eave),s.P(u,cv,ridge))
  else:
   b.quad("roof",s.P(u1+over,v0-over,eave),s.P(u1+over,v1+over,eave),s.P(cu,v1+over,ridge),s.P(cu,v0-over,ridge))
   b.quad("roof",s.P(u0-over,v1+over,eave),s.P(u0-over,v0-over,eave),s.P(cu,v0-over,ridge),s.P(cu,v1+over,ridge))
   for v in (v0,v1): b.tri(gable_mat,s.P(u0,v,eave),s.P(u1,v,eave),s.P(cu,v,ridge))
 def hip(s,cu,cv,su,sv,eave,ridge,over=0.35):
  u0,u1,v0,v1=cu-su/2-over,cu+su/2+over,cv-sv/2-over,cv+sv/2+over; b=s.b
  inset=min(su,sv)/2
  if su>=sv: r=[(cu-su/2+inset,cv),(cu+su/2-inset,cv)]
  else: r=[(cu,cv-sv/2+inset),(cu,cv+sv/2-inset)]
  cs=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
  for i in range(4):
   a,c=cs[i],cs[(i+1)%4]
   ra=min(r,key=lambda p:(p[0]-a[0])**2+(p[1]-a[1])**2); rb=min(r,key=lambda p:(p[0]-c[0])**2+(p[1]-c[1])**2)
   if ra==rb: b.tri("roof",s.P(a[0],a[1],eave),s.P(c[0],c[1],eave),s.P(ra[0],ra[1],ridge))
   else: b.quad("roof",s.P(a[0],a[1],eave),s.P(c[0],c[1],eave),s.P(rb[0],rb[1],ridge),s.P(ra[0],ra[1],ridge))
 def pyramid(s,cu,cv,su,sv,eave,apex_h,over=0.3,mat="roof"):
  cs=[(cu-su/2-over,cv-sv/2-over),(cu+su/2+over,cv-sv/2-over),(cu+su/2+over,cv+sv/2+over),(cu-su/2-over,cv+sv/2+over)]
  for i in range(4):
   a,c=cs[i],cs[(i+1)%4]; s.b.tri(mat,s.P(a[0],a[1],eave),s.P(c[0],c[1],eave),s.P(cu,cv,apex_h))
 def slab(s,cu,cv,su,sv,h,mat="roof",thick=0.16):
  s.box(cu,cv,h-thick,h,su,sv,mat)

REF="76001124"; AZ=15  # indep: camera front(-v), porch+balcony as looking-north photo
# Evidence: 2-story square-hewn log roadhouse, approx 50x20 ft (15.2x6.1m),
# porch + second-story balcony across front facing southwest, barroom ground,
# dance hall upper, logs local sawmill, reroofed 1970s. Photos viewed:
# long log facade, full porch/balcony, gable roof, end chimney.
# Footprint 7.0x4.2m (29m2) vs described 93m2: fragment/wrong, HELD.
# Sculpted at nomination scale, axis-rooted (u NE, front -v SE/SW-facing side).
b=B(REF,wall=(0.55,0.42,0.3),roof=(0.42,0.36,0.3),trim=(0.78,0.7,0.58),accent=(0.38,0.29,0.2)); b.colors["brick"]=(0.6,0.44,0.38)
t=T(b,b.cx,b.cy,(0.67,0.74))
cu,cv,su,sv=0,0,15.2,6.1
pts=t.walls(cu,cv,su,sv,5.6)
setpts(b,pts); logstripes(b,5.6,mat="trim",step=0.36)  # indep: light chinking between square-hewn logs (photo)
t.gable(cu,cv,su,sv,5.6,7.5,axis="u")
# front porch + balcony (-v)
# indep: balcony deck + sloped roof over balcony (was flat slabs, read as dangling posts in render2)
t.box(cu,cv-sv/2-0.95,2.78,2.98,su,1.9,"accent"); t.box(cu,cv-sv/2-0.95,0,0.3,su,1.9,"accent")  # balcony deck + porch floor
b.quad("roof",t.P(cu-su/2-0.2,cv-sv/2-2.05,5.25),t.P(cu+su/2+0.2,cv-sv/2-2.05,5.25),t.P(cu+su/2+0.2,cv-sv/2+0.4,6.05),t.P(cu-su/2-0.2,cv-sv/2+0.4,6.05))
for uu in (-7.2,-4.8,-2.4,0,2.4,4.8,7.2):
 t.box(uu,cv-sv/2-1.75,0.3,2.8,0.24,0.24,"accent"); t.box(uu,cv-sv/2-1.75,2.98,5.28,0.2,0.2,"accent")
t.box(cu,cv-sv/2-1.78,3.82,3.98,su,0.1,"accent"); t.box(cu,cv-sv/2-1.78,3.05,3.18,su,0.09,"accent")  # balcony rails
for k in range(25): t.box(cu-su/2+0.4+k*(su-0.8)/24,cv-sv/2-1.78,3.18,3.82,0.07,0.07,"accent")  # balusters (photo)
t.row("-v",cu,cv,su,sv,5,0.95,2.5,w=0.95,doors=(2,))
t.row("-v",cu,cv,su,sv,5,3.6,5.15,w=0.9,doors=(2,))
t.row("+v",cu,cv,su,sv,4,1.0,2.5,w=0.85); t.row("+v",cu,cv,su,sv,4,3.7,5.15,w=0.85)
t.row("+u",cu,cv,su,sv,1,3.7,5.0,w=0.8); t.row("-u",cu,cv,su,sv,1,1.0,2.4,w=0.8)
t.box(cu+6.9,cv,5.6,7.95,0.62,0.62,"brick")  # indep: slim end chimney (photo)
finish(b,5.6,7.95,
 ["Text: 2-story square-hewn log, approx 50x20ft, porch+2nd-story balcony across front facing SW, barroom/dance hall",
  "Photos viewed: long log facade with full-width porch and balcony, gable roof, end chimney"],
 ["Footprint fragment (see mismatch) - held unchanged; log notching simplified, chinking as light stripes; balcony door/window rhythm inferred from photo; front orientation SW per text vs axis-rooted model"],
 "Footprint 7.0x4.2m/29m2 vs nomination approx 50x20ft/93m2: clearly a fragment or wrong building. Model at nomination scale axis-rooted; held pending rematch.",
 held="Tier B sculpt: footprint 29m2 vs described 50x20ft (93m2) log roadhouse; fragment/wrong, held pending rematch.")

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
        _repo / "models/montana/by-gers/1ea34d5c-e23e-411f-9dcf-07ccaef46271/model.gltf",
        _here.parent / "models-by-gers/1ea34d5c-e23e-411f-9dcf-07ccaef46271.gltf",
        _repo / "public/models/montana/76001124.gltf",
        _here / "model.gltf",
        _here / "76001124.gltf",
        _here / "1ea34d5c-e23e-411f-9dcf-07ccaef46271.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 76001124 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 76001124 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
