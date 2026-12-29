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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/gallatin/91000217/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"],"independentReview":'2026-12-27 independent review (did not sculpt): cache text read, 10 photo pages + render2 viewed; render2 SW hid NE pavilion porch, pyramid shallow, shingle/lap contrast weak, chimneys wall-coloured, SW bay missing. Fixed AZ to NE elevation, steeper pyramid/gables, dark shingle upper story, brick corbelled chimneys, metal cap/balls, balcony balusters/deck, SW bay, stained upper-light bands; render3 viewed. Held unchanged: 271m2 rectangle 16.5m off, address mismatch.'}}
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

REF="91000217"; AZ=180  # indep: camera NE pavilion + NW side as NE elevation photo
# Evidence: 2.5-story Queen Anne/Eastlake wood frame, irregular massing, lap
# siding 1st, wood shingle 2nd skirting out, steep complex roof central
# pyramidal + gables projecting each side, scrolling metal cap, metal balls
# gable peaks, 2 chimneys (corbelled cap), numerous double-hung w/ stained-
# glass upper lights, paired small windows under gable peaks, NE 2-story
# gabled pavilion porch+balcony square posts (rebuilt c1930), SE formal
# entrance corner under shed ell, SW main gable + square bay shed extension.
# Photos viewed all elevations: tall shingled house, cross gables, pavilion.
# Footprint perfect 19.7x13.7m rectangle 271m2, 16.5m away, address number
# 91 vs 5 Central: oversize/simplified, likely wrong, HELD. Evidence scale.
b=B(REF,wall=(0.88,0.84,0.76),roof=(0.4,0.36,0.32),trim=(0.95,0.93,0.88),accent=(0.62,0.56,0.48))
b.colors["shingle"]=(0.56,0.5,0.44); b.colors["stone"]=(0.62,0.56,0.48); b.colors["brick"]=(0.58,0.4,0.34); b.colors["stained"]=(0.45,0.5,0.55)  # indep: dark shingle 2nd vs pale lap 1st (photos), brick chimneys
t=T(b,b.cx,b.cy,(0.59,0.81))  # u NE, v NW; -v SE, -u SW
cu,cv,su,sv=0,0,12.5,10.0
t.walls(cu,cv,su,sv,0.7,mat="stone"); t.walls(cu,cv,su,sv,3.4,0.65)
t.walls(cu,cv,su+0.25,sv+0.25,6.3,3.35,mat="shingle")  # shingle 2nd skirts out
t.pyramid(cu,cv,su,sv,6.3,10.25)                      # indep: steeper central pyramid (photos)
t.gable(cu+3.4,cv,5.6,6.4,6.3,8.85,axis="u")          # NE projecting gable
t.gable(cu-3.6,cv,5.2,6.8,6.3,8.95,axis="u")          # SW main gable
t.gable(cu,cv-2.8,6.4,4.6,6.3,8.4,axis="v")           # SE gable
t.gable(cu,cv+2.8,6.4,4.6,6.3,8.4,axis="v")           # NW gable
t.box(cu,cv,10.2,10.65,0.3,0.3,"accent")               # scrolling metal cap
for uu,vv in [(cu+6.1,cv),(cu-6.1,cv),(cu,cv-5.0),(cu,cv+5.0)]: t.box(uu,vv,8.7,9.05,0.22,0.22,"accent")  # indep: metal balls at gable peaks (text)
# NE pavilion porch + balcony (+u)
t.slab(cu+su/2+0.95,cv,1.9,5.6,3.05); t.slab(cu+su/2+0.95,cv,1.9,5.6,5.75)
for vv in (-2.6,-0.9,0.9,2.6):
 t.box(cu+su/2+1.75,cv+vv,0,2.95,0.2,0.2,"trim"); t.box(cu+su/2+1.75,cv+vv,3.05,5.65,0.18,0.18,"trim")
t.box(cu+su/2+1.78,cv,3.85,4.05,0.1,5.6,"trim"); t.box(cu+su/2+1.78,cv,3.12,3.28,0.09,5.6,"trim")
for k in range(13): t.box(cu+su/2+1.78,cv-2.6+k*5.2/12,3.28,3.85,0.07,0.07,"trim")  # indep: balcony balusters
t.box(cu+su/2+0.95,cv,0,0.35,1.9,5.6,"stone")  # pavilion porch deck/steps base
# SE formal entrance shed ell (-v, toward +u corner)
t.walls(cu+4.4,cv-sv/2-0.8,3.2,1.6,2.7); t.slab(cu+4.4,cv-sv/2-0.85,3.5,1.9,2.95)
t.panel(cu+4.4,cv-sv/2-1.6,0,-1,0.05,2.25,0.95,"door")
# windows both floors, paired under gables
for face in ("+u","-u"):
 t.row(face,cu,cv,su,sv,3,1.0,2.75,w=0.9); t.row(face,cu,cv,su,sv,3,3.9,5.65,w=0.85)
for face in ("+v","-v"):
 t.row(face,cu,cv,su,sv,4,1.0,2.75,w=0.9); t.row(face,cu,cv,su,sv,4,3.9,5.65,w=0.85)
for dv in (-0.55,0.55):
 t.panel(cu+su/2,cv+dv,1,0,6.7,7.55,0.62); t.panel(cu-su/2,cv+dv,-1,0,6.7,7.55,0.62)
# indep: SW square bay (text/photo SW) + stained-glass upper-light bands, NE/SE faces
t.walls(cu-su/2-0.55,cv-1.8,1.1,3.4,3.35); t.slab(cu-su/2-0.6,cv-1.8,1.5,3.8,3.6)
t.panel(cu-su/2-1.1,cv-1.8,-1,0,1.0,2.75,1.1)
for vv in (-3.3,0,3.3): t.panel(cu+su/2+0.13,cv+vv,1,0,5.3,5.68,0.85,mat="stained")
t.box(cu-2.8,cv+2.2,7.4,10.05,0.72,0.72,"brick"); t.box(cu-2.8,cv+2.2,10.05,10.28,0.9,0.9,"brick")  # corbelled cap
t.box(cu+3.2,cv-2.4,7.2,9.7,0.68,0.68,"brick"); t.box(cu+3.2,cv-2.4,9.7,9.9,0.85,0.85,"brick")
finish(b,6.3,10.65,
 ["Text: 2.5-story Queen Anne, lap 1st/shingle 2nd skirting, central pyramidal roof+gables each side, metal cap/balls, NE 2-story pavilion porch+balcony, SE shed-ell formal entrance, SW main gable+bay, stained-glass upper lights, 2 chimneys",
  "Photos viewed NE/E/SE/NW/SW: tall cross-gabled shingled house, pavilion porch, steep roofs, chimneys"],
 ["Footprint oversize rectangle (see mismatch) - held unchanged; Eastlake spindlework/scalloped metalwork simplified, stained glass as upper-light bands; house dims not in text, scale from photo bay rhythm"],
 "Footprint perfect 19.7x13.7m/271m2 rectangle 16.5m from point, address 91 vs 5 Central Ave, vs irregular-massed house with ~4-bay facades: oversize/likely wrong. Model at evidence scale axis-rooted; held pending rematch.",
 held="Tier B sculpt: 271m2 rectangle, 16.5m off, address-number mismatch vs irregular Queen Anne; held pending rematch.")

# --- county-package candidate (2026-12-29 redo, 91000217 Quaw, Thomas, House): this bespoke
# script's legacy finish writes models/montana/by-gers/ed3367dc-1e6f-42da-ab9c-22197069d8cc/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/ed3367dc-1e6f-42da-ab9c-22197069d8cc/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
