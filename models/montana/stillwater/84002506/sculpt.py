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
from _batch2_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'cc71b80d-7e78-4b19-94f3-12eafefbe879','version':2,
  'outline':[[-109.440331,45.521764],[-109.440201,45.521712],[-109.440152,45.521773],[-109.440384,45.521864],[-109.440416,45.521824],[-109.440315,45.521784],[-109.440331,45.521764]]},
]
footprints.use(FOOTPRINTS, name='Hovda, Oliver H., House')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/stillwater/84002506/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":'2026-12-27 independent review (did not sculpt): cache text read, 14 photo pages + render2 viewed; render2 viewpoint hid wrap porch, porch roofs were flat slabs. Fixed sloped porch roofs/deck/rails/steps, brick chimney colour, AZ to W/SW photo viewpoint; render3 viewed. Held unchanged: 21m elongated footprint vs basically-square house.'}}
 if held: meta["held"]=True; meta["heldReason"]=held; meta["provenance"]["held"]=True; meta["provenance"]["heldReason"]=held
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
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

REF="84002506"; AZ=235  # indep: camera W/SW, wrap porch + west gable as 1983/1921 photos (render2 hid porch)
# Evidence: large 2-story frame, basically square, cross-axial gable roof,
# 1-story rear kitchen projection, cedar bevel siding originally soft yellow/
# white trim (asbestos hardboard at nomination), asphalt over cedar shingle,
# granite foundation, wide porch Doric columns wrapping west + part south,
# corner entry SW w/ pediment+garland, west entry flanked large fixed windows,
# 1/1 sash, tripart window + half-circle above in west gable, fanlight south
# gable, interior chimney centre ridgeline. Photos 1983/1921 viewed: white
# cross-gabled house, wrap porch, steep roofs.
# Footprint: 21.0x8.3m elongated L in its own axis (136m2) vs basically
# square house + small rear kitchen -> merged/oversize, HELD. Sculpted at
# evidence scale in the SE block of the footprint, axis-rooted.
b=B(REF,wall=(0.93,0.87,0.68),roof=(0.34,0.31,0.28),trim=(0.96,0.95,0.92),accent=(0.5,0.47,0.42))
b.colors["stone"]=(0.52,0.5,0.47); b.colors["brick"]=(0.58,0.42,0.36)  # indep: chimney was wall-coloured
t=T(b,b.cx,b.cy,(0.84,-0.54))  # u=SE along footprint, v=NE
cu,cv,su,sv=4.6,0.6,9.0,8.3
t.walls(cu,cv,su,sv,0.7,mat="stone"); t.walls(cu,cv,su,sv,6.0,0.65)
t.gable(cu,cv,su,sv,6.0,8.7,axis="u"); t.gable(cu,cv,su,sv,6.0,8.55,axis="v")
# rear kitchen 1-story projection (+u)
t.walls(cu+5.6,cv,2.4,4.6,3.0); t.gable(cu+5.6,cv,2.4,4.6,3.0,4.1,axis="u")
t.row("+u",cu+5.6,cv,2.4,4.6,1,0.05,2.2,w=0.95,doors=(0,))
# wrap porch west (-u) + south (-v): slabs, Doric columns, pediment at corner
# indep: sloped shed porch roofs (was flat slabs), raised deck, balustrade
b.quad("roof",t.P(cu-su/2,cv-sv/2-1.9,3.35),t.P(cu-su/2,cv+sv/2,3.35),t.P(cu-su/2-2.05,cv+sv/2,2.95),t.P(cu-su/2-2.05,cv-sv/2-1.9,2.95))
b.quad("roof",t.P(cu-su/2-2.05,cv-sv/2-1.9,2.95),t.P(cu+su/2,cv-sv/2-1.9,2.95),t.P(cu+su/2,cv-sv/2,3.35),t.P(cu-su/2,cv-sv/2,3.35))
t.box(cu-su/2-0.95,cv-0.95,0,0.42,1.9,sv+1.9,"stone"); t.box(cu,cv-sv/2-0.95,0,0.42,su,1.9,"stone")  # porch deck
for vv in (-4.9,-2.4,0.1,2.6,4.9): t.box(cu-su/2-1.75,cv+vv,0.42,2.95,0.24,0.24,"trim")
for uu in (-3.2,-0.6,2.0,4.2): t.box(cu+uu,cv-sv/2-1.75,0.42,2.95,0.24,0.24,"trim")
t.box(cu-su/2-1.75,cv+1.2,0.95,1.08,0.09,7.6,"trim"); t.box(cu+0.5,cv-sv/2-1.75,0.95,1.08,7.4,0.09,"trim")  # porch rails (1921 photo)
t.box(cu-su/2-1.6,cv-sv/2-2.35,0,0.28,1.7,0.9,"stone")  # corner-entry steps
t.gable(cu-su/2-1.0,cv-sv/2-1.0,2.2,2.2,3.0,3.8,axis="v")  # corner-entry pediment
# entries + windows
t.row("-u",cu,cv,su,sv,3,0.9,2.6,w=1.15,doors=(1,))       # west entry flanked fixed
t.row("-u",cu,cv,su,sv,3,3.7,5.4,w=0.85)
t.panel(cu-su/2,cv-3.4,-1,0,0.05,2.3,0.95,"door")          # SW corner entry
t.row("-v",cu,cv,su,sv,3,0.9,2.6,w=0.9); t.row("-v",cu,cv,su,sv,3,3.7,5.4,w=0.85)
t.row("+v",cu,cv,su,sv,3,0.9,2.6,w=0.9); t.row("+v",cu,cv,su,sv,3,3.7,5.4,w=0.85)
t.row("+u",cu,cv,su,sv,2,3.7,5.4,w=0.85)
for dv in (-1.05,0,1.05): t.panel(cu-su/2,cv+dv,-1,0,6.35,7.35,0.7)  # tripart west gable
t.panel(cu-su/2,cv,-1,0,7.6,8.05,0.8,arch=True)             # half-circle above
t.panel(cu,cv-sv/2,0,-1,6.5,7.3,0.75,arch=True)             # south fanlight
t.box(cu,cv,7.6,9.35,0.75,0.75,"brick")
finish(b,6.0,9.35,
 ["Text: 2-story basically-square frame, cross-axial gable, rear 1-story kitchen, soft yellow/white trim originally, granite foundation, Doric wrap porch W+S, SW corner entry pediment, tripart+half-circle west gable, south fanlight, centre chimney",
  "Photos viewed (1983, 1921): white cross-gabled house, wrap porch with columns, steep dark roofs, corner entry"],
 ["Footprint merged/elongated (see mismatch) - held unchanged; porch garland relief, return eaves simplified; siding pale yellow (original) vs white in 1983 photo/asbestos hardboard - labelled inference"],
 "Footprint 21.0x8.3m elongated L (136m2) vs basically square house + small rear kitchen projection: clearly merged/oversize length. Model sculpted at evidence scale axis-rooted in SE block; held pending rematch.",
 held="Tier B sculpt: footprint 21m elongated L vs basically-square house+small kitchen; merged/oversize, held from manifest/map pending rematch.")

# 2026-12-29 county-package redo (84002506 — Hovda, Oliver H., House): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(Path(__file__).parent / "candidate.gltf")
