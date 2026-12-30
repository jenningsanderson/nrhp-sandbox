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
 {'gersId':'9d090752-cfcd-41cc-9409-4613baf1fee0','version':2,
  'outline':[[-108.5536827,45.7973396],[-108.553747,45.7973397],[-108.5537476,45.7971406],[-108.5535337,45.7971403],[-108.5535339,45.7971014],[-108.5533954,45.7971012],[-108.5533954,45.797121],[-108.5532292,45.7971207],[-108.5532291,45.797138],[-108.5530189,45.7971375],[-108.5530184,45.7972525],[-108.5531064,45.7972527],[-108.553106,45.797341],[-108.5530758,45.7973409],[-108.5530753,45.7974351],[-108.55311,45.7974351],[-108.5531092,45.7976246],[-108.5537419,45.797626],[-108.5537421,45.7975756],[-108.5536936,45.7975755],[-108.5536943,45.7974082],[-108.5536825,45.7974082],[-108.5536827,45.7973396]]},
]
footprints.use(FOOTPRINTS, name='Prescott Commons')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/yellowstone/82003182/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":'2026-12-27 independent review (did not sculpt): cache text read, 4 photo pages + render2 viewed; windows huge blue slabs vs narrow 12x44in sash in text/photos, dormers boxy, chimneys floating at ridge, stone plain, viewpoint aerial rear. Fixed narrow basement/main sash, slimmer dormers, external full-height end/rear stone stacks, stone coursing bands, blind slit windows, AZ to entrance/towers; render3 viewed. Held unchanged: 2733m2 Bair Center footprint vs ~430m2 commons.'}}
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

REF="82003182"; AZ=330  # indep: camera S/SW entrance towers+steps+hall as entrance photo (render2 aerial rear)
# Evidence: randomly coursed sandstone, 1.5 stories + full daylight basement,
# cross-axial: 85x35ft main hall, 28x28ft block north, 28x15ft entrance
# portico south flanked twin 6x6ft towers 27.5ft, belt courses 5ft+20ft,
# intersecting gable asphalt roof, 10 symmetric gable dormers, exposed rafter
# ends, chimneys both hall ends + rear block rising 4ft above ridge, 6/2 sash
# symmetric, blind tower windows, steps 21ft/15ft wide/7ft rise flanked
# stone walls. Photos viewed NW + entrance: rusticated stone, crenelated
# towers, dormers, tall end chimney.
# Footprint 2733m2 named Bair Family Student Center vs described ~430m2:
# wrong/merged successor building, HELD. Sculpted at nomination dims.
b=B(REF,wall=(0.72,0.63,0.5),roof=(0.42,0.4,0.38),trim=(0.82,0.76,0.64),accent=(0.55,0.48,0.38))
b.colors["stone"]=(0.68,0.59,0.47)
t=T(b,b.cx,b.cy,(1,0))
# main hall 25.9x10.7 E-W; north block 8.5x8.5; south portico 8.5x4.6
t.walls(0,0,25.9,10.7,6.1,mat="wall"); t.gable(0,0,25.9,10.7,6.1,9.2,axis="u")
t.walls(0,8.6,8.5,8.5,6.1,mat="wall"); t.gable(0,8.6,8.5,8.5,6.1,9.2,axis="v")
t.walls(0,-7.6,8.5,4.6,6.1,mat="wall"); t.gable(0,-7.6,8.5,4.6,6.1,8.6,axis="v")
for uu in (-5.15,5.15):  # twin towers 1.83 sq, 8.38 high, crenelated
 t.box(uu,-9.2,0,8.38,1.83,1.83,"wall")
 for du,dv in [(-0.75,-0.75),(0,-0.8),(0.75,-0.75),(-0.8,0),(0.8,0),(-0.75,0.75),(0,0.8),(0.75,0.75)]:
  t.box(uu+du,-9.2+dv,8.38,8.85,0.34,0.34,"wall")
 t.panel(uu,-10.12,0,-1,3.6,5.1,0.5,mat="accent",arch=True)  # blind slit window
 t.panel(uu,-10.12,0,-1,0.7,2.0,0.65,mat="accent")
for hh in (0.9,2.4,3.9,5.4):  # indep: rusticated stone coursing suggestion, hall S/N
 t.box(0,-5.4,hh,hh+0.14,26.0,0.12,"accent"); t.box(0,5.4,hh,hh+0.14,26.0,0.12,"accent")
# belt courses (bands on hall)
for hh in (1.52,6.0):
 t.box(0,-5.42,hh,hh+0.22,26.1,0.18,"trim"); t.box(0,5.42,hh,hh+0.22,26.1,0.18,"trim")
# entrance: double doors + transom, steps, flanking walls
t.panel(-0.55,-9.9,0,-1,2.15,4.6,1.0,"door"); t.panel(0.55,-9.9,0,-1,2.15,4.6,1.0,"door")
t.panel(0,-9.9,0,-1,4.75,5.45,2.2)
for i in range(4): t.box(0,-10.6-i*1.15,0,2.1-i*0.52,4.57,1.2,"stone")
for uu in (-2.55,2.55): t.box(uu,-12.2,0,2.75,0.45,5.6,"stone")
# windows: basement + main symmetric on hall south/north wings, ends
for face in ("-v","+v"):
 for sgn in (-1,1):
  for k in range(4):
   uu=sgn*(6.2+k*2.05)
   t.panel(uu,face=="-v" and -5.35 or 5.35,0,-1 if face=="-v" else 1,0.8,1.95,0.55)
   t.panel(uu,face=="-v" and -5.35 or 5.35,0,-1 if face=="-v" else 1,3.45,5.3,0.58)  # indep: narrow sash (text 12x44in/photo), was huge blue slabs
for face,uu in (("-u",-12.95),("+u",12.95)):
 for dv in (-2.6,2.6):
  t.panel(uu,dv,-1 if uu<0 else 1,0,0.8,1.95,0.55); t.panel(uu,dv,-1 if uu<0 else 1,0,3.45,5.3,0.58)
t.row("+v",0,8.6,8.5,8.5,4,3.6,4.6,w=0.62)  # north band of square windows
# dormers: 5 each hall slope
for sgn in (-1,1):
 for k in range(5):
  uu=-9.6+k*4.8; t.box(uu,sgn*3.7,6.45,7.65,0.9,1.25,"wall"); t.gable(uu,sgn*3.7,0.9,1.25,7.65,8.2,axis="v",over=0.1)
  t.panel(uu,sgn*4.35,0,sgn,6.65,7.5,0.52)  # indep: small gable dormers (photo)
# chimneys hall ends + rear block
t.box(-13.35,0,0,10.4,0.85,1.6,"stone"); t.box(13.35,0,0,10.4,0.85,1.6,"stone")  # indep: external end stacks full height (photo NW)
t.box(0,12.9,0,10.4,1.1,0.85,"stone")  # rear block chimney external
finish(b,6.1,10.4,
 ["Text: sandstone cross-axial 85x35ft hall + 28x28ft north block + 28x15ft south portico, twin 6x6ft towers 27.5ft, belt courses, intersecting gables, 10 dormers, end+rear chimneys, symmetric 6/2 sash, blind tower windows, monumental steps",
  "Photos viewed: rusticated sandstone, crenelated twin towers, dormered steep roof, tall end chimney, raised entrance"],
 ["Footprint wrong building (see mismatch) - held unchanged; random coursing as horizontal bands only, scissor trusses interior, bell (removed) not modelled"],
 "Footprint 2733m2 named Bair Family Student Center vs described cross-axial commons ~430m2: clearly wrong/merged successor. Model at nomination dims; held pending rematch.",
 held="Tier B sculpt: footprint 2733m2 Bair Family Student Center vs ~430m2 Prescott Commons; wrong/merged, held pending rematch.")

# 2026-12-29 county-package redo (82003182 — Prescott Commons): the write above puts this
# building at a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(_Path(__file__).parent / "candidate.gltf")
