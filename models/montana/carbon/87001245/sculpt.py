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
 {'gersId':'e4c8f929-c42a-404d-875f-68314cf1f7f4','version':4,
  'outline':[[-108.9161012,45.2941248],[-108.9160991,45.2940426],[-108.916024,45.2940435],[-108.9160246,45.2940673],[-108.9158999,45.2940689],[-108.9159014,45.2941273],[-108.9161012,45.2941248]]},
]
footprints.use(FOOTPRINTS, name='Nutting Rental')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/carbon/87001245/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":'2026-12-27 independent review (did not sculpt): cache text read, 2 photo pages + render2 viewed; porch flat floating slab/no deck, chimneys wall-cream oversize, spurious cross-gable mass, hooded pair on wrong (main) south wall. Fixed sloped porch roof/deck/turned posts/lattice frieze, slim capped brick chimneys, hip roof without cross-gable, hooded pair moved to west-ell south wall with brackets, AZ to S/SE; render3 viewed. Publishable unchanged: L footprint fits duplex+ell+porch notch.'}}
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

REF="87001245"; AZ=20  # indep: camera S/SE, porch+triple corner as looking-NW photo
# Evidence: small wood-frame gable house, gable ell west, built as duplex,
# entrances both sections from small wooden porch turned posts front (south),
# original 8-panel doors large light w/ stained edge panes, two interior
# brick chimneys centre of each section, 1/1 sash (few 2/1), three taller
# narrow 1/1 in SE corner, bracketed hood over pair south wall, novelty
# siding corner/fascia boards, small side porch west enclosed, stone
# foundation, composition shingle, 752sqft + enclosed/open porches.
# Photo viewed NW: low house, hip-like main roof, front porch lattice,
# triple corner windows, chimneys.
# Footprint L 15.6x9.1m/117m2: west ell deeper, main east, porch notch SW
# of main - fits duplex+ell+porches. Publishable.
b=B(REF,wall=(0.86,0.83,0.76),roof=(0.48,0.44,0.4),trim=(0.94,0.92,0.87),accent=(0.58,0.52,0.45))
b.colors["stone"]=(0.6,0.57,0.52); b.colors["brick"]=(0.6,0.38,0.32)  # indep: brick chimneys (was wall-cream)
t=T(b,0,0,(1,0))  # absolute plan coords
# main east x -0.2..9.5 y -1.8..4.6; west ell x -6.2..-0.2 y -4.8..4.3
t.walls(4.65,1.4,9.7,6.4,0.55,mat="stone"); t.walls(4.65,1.4,9.7,6.4,3.25,0.5)
t.hip(4.65,1.4,9.7,6.4,3.25,5.05)  # indep: hip main roof as photo; removed spurious cross-gable/dormer mass
t.walls(-3.2,-0.25,6.0,9.1,0.55,mat="stone"); t.walls(-3.2,-0.25,6.0,9.1,3.1,0.5)
t.gable(-3.2,-0.25,6.0,9.1,3.1,5.0,axis="v")  # gable ell west
# front porch in notch south of main / east of ell, turned posts + lattice frieze
# indep: sloped porch roof, raised deck, turned posts, lattice frieze slats (photo)
b.quad("roof",t.P(-0.45,-4.85,2.68),t.P(3.45,-4.85,2.68),t.P(3.45,-1.65,3.05),t.P(-0.45,-1.65,3.05))
t.box(1.5,-3.3,0,0.42,3.6,2.9,"stone")  # porch deck
t.box(1.5,-4.62,2.28,2.66,3.6,0.09,"trim")
for k in range(13): t.box(-0.15+k*3.3/12,-4.68,2.3,2.64,0.07,0.07,"accent")  # lattice frieze
for uu in (-0.15,1.5,3.15):
 t.box(uu,-4.55,0.42,2.68,0.2,0.2,"trim"); t.box(uu,-4.55,1.45,1.62,0.3,0.3,"trim")  # turned-post collar suggestion
t.panel(0.75,-1.8,0,-1,0.05,2.35,0.95,"door")   # duplex door main section
t.panel(-0.2,-3.4,1,0,0.05,2.35,0.95,"door")    # duplex door ell section
# windows: SE corner triple tall narrow, pair south w/ hood, others 1/1
for uu in (7.35,8.3,9.15): t.panel(uu,-1.8,0,-1,0.82,2.82,0.62)  # triple tall narrow SE corner
t.panel(9.5,-0.85,1,0,0.82,2.82,0.62)
for uu in (-4.85,-3.75): t.panel(uu,-4.8,0,-1,1.0,2.6,0.82)  # indep: hooded pair on west-ell south wall (photo left), was on main south
b.quad("roof",t.P(-5.6,-5.35,2.78),t.P(-3.0,-5.35,2.78),t.P(-3.0,-4.7,3.02),t.P(-5.6,-4.7,3.02))  # bracketed hood slope
for uu in (-5.35,-3.25): t.box(uu,-5.05,2.35,2.8,0.12,0.5,"accent")  # hood brackets
t.row("+v",4.65,1.4,9.7,6.4,4,1.0,2.6,w=0.85)
t.row("+v",-3.2,-0.25,6.0,9.1,2,1.0,2.6,w=0.85)
t.row("-u",-3.2,-0.25,6.0,9.1,2,1.0,2.6,w=0.85)  # enclosed west side porch windows
t.box(5.6,1.4,4.35,5.85,0.62,0.62,"brick"); t.box(5.6,1.4,5.85,6.0,0.78,0.78,"brick")
t.box(-3.2,-0.25,4.25,5.75,0.62,0.62,"brick"); t.box(-3.2,-0.25,5.75,5.9,0.78,0.78,"brick")  # indep: slim capped brick chimneys
finish(b,3.25,6.0,
 ["Text: small gable duplex + gable ell west, south porch turned posts serving both doors, 8-panel doors, two interior brick chimneys, 1/1 sash, triple tall SE corner windows, bracketed hood south pair, novelty siding, enclosed west side porch, stone foundation",
  "Photo viewed looking NW: low house, front porch with lattice frieze, triple corner windows, two chimneys"],
 ["Main roof read as hip from single photo vs text 'gable roof' - labelled inference (cross-gable removed in indep review); stained door lights simplified; enclosed west porch as window row only"],
 "Footprint L-shape 15.6x9.1m/117m2 fits main+west ell+porch notch vs 752sqft+porches documented.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/"models/montana/by-gers"/record(REF)["match"]["gers"]/"model.gltf", _Path(__file__).resolve().parent / 'candidate.gltf')
