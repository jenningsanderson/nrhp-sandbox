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
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'bbefa7db-0d00-4ab1-b37b-f113137c61b4','version':2,
  'outline':[[-123.0214503,43.9162165],[-123.0212041,43.9162121],[-123.0212016,43.9162853],[-123.0213569,43.9162881],[-123.0213558,43.9163191],[-123.0214467,43.9163207],[-123.0214503,43.9162165]]},
]
footprints.use(FOOTPRINTS, name='Creswell Public Library and Civic Improvement Club Clubhouse')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/lane/07001508/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"confidence":rec.get("confidence"),"distanceM":rec.get("distanceM"),"areaM2":rec.get("areaM2"),"heightM":rec.get("heightM"),"evidence":rec.get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3}}
 if held: meta["held"]=True; meta["heldReason"]=held; meta["provenance"]["held"]=True; meta["provenance"]["heldReason"]=held
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 print(REF,gers,res,"HELD" if held else "publishable")
class T:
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
  s.box(cu+nu*0.05,cv+nv*0.05,h0-0.09,h1+0.09,w+0.22 if nv else 0.14,0.14 if nv else w+0.22,"trim")
  s.box(cu+nu*0.10,cv+nv*0.10,h0,h1,w if nv else 0.14,0.14 if nv else w,mat)
  if arch:
   s.box(cu+nu*0.08,cv+nv*0.08,h1,h1+0.30,w*0.74 if nv else 0.16,0.16 if nv else w*0.74,"trim")
   s.box(cu+nu*0.11,cv+nv*0.11,h1,h1+0.21,w*0.56 if nv else 0.16,0.16 if nv else w*0.56,mat)
 def row(s,face,cu,cv,su,sv,count,h0,h1,w=0.9,mat="glass",arch=False,doors=()):
  for k in range(count):
   t=(k+1)/(count+1)-0.5; m="door" if k in doors else mat; hh0=0.05 if m=="door" else h0
   if face=="+u": s.panel(cu+su/2,cv+t*sv,1,0,hh0,h1,w,m,arch)
   elif face=="-u": s.panel(cu-su/2,cv+t*sv,-1,0,hh0,h1,w,m,arch)
   elif face=="+v": s.panel(cu+t*su,cv+sv/2,0,1,hh0,h1,w,m,arch)
   else: s.panel(cu+t*su,cv-sv/2,0,-1,hh0,h1,w,m,arch)
 def gable(s,cu,cv,su,sv,eave,ridge,axis="u",over=0.35,gable_mat="wall"):
  u0,u1,v0,v1=cu-su/2,cu+su/2,cv-sv/2,cv+sv/2; b=s.b
  if axis=="u":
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
  r=[(cu-su/2+inset,cv),(cu+su/2-inset,cv)] if su>=sv else [(cu,cv-sv/2+inset),(cu,cv+sv/2-inset)]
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
 def slab(s,cu,cv,su,sv,h,mat="roof",thick=0.16): s.box(cu,cv,h-thick,h,su,sv,mat)
 def band(s,cu,cv,su,sv,h0,h,mat="trim"): s.walls(cu,cv,su+0.18,sv+0.18,h,h0,mat)

REF="07001508"; AZ=45
# Evidence: 1874 front-gable schoolhouse/clubhouse, 1.5 story, 25x40ft,
# wood frame white siding, medium gable asphalt, stone pier foundation,
# east front towering gable + c1927 full-width hipped porch 25x8ft on 4
# battered posts, open railing, steps, 4-panel central door, louvered vent
# under gable, rear west kitchen gable + woodshed shed additions.
# Footprint 19.7m E-W incl additions, east edge 8.1m (~25ft+porch).
b=B(REF,wall=(0.9,0.88,0.84),roof=(0.4,0.38,0.36),trim=(0.85,0.83,0.78),accent=(0.55,0.52,0.48))
b.colors["stone"]=(0.6,0.58,0.54)
t=T(b,b.cx,b.cy,(1,0))
# main east block
t.walls(3.4,0,12.2,7.6,0.55,mat="stone"); t.walls(3.4,0,12.2,7.6,3.7,0.5)
t.gable(3.4,0,12.2,7.6,3.7,6.55,axis="u",over=0.4)
t.panel(9.5,0,1,0,0.55,2.75,w=1.05,mat="door")
t.panel(9.5,2.2,1,0,1.25,2.75,w=0.9); t.panel(9.5,-2.2,1,0,1.25,2.75,w=0.9)
t.box(9.62,0,5.15,5.75,0.18,0.6,"accent")  # gable louver vent
t.row("+v",3.4,0,12.2,7.6,3,1.25,2.85,w=0.9); t.row("-v",3.4,0,12.2,7.6,3,1.25,2.85,w=0.9)
# front porch east, hipped roof on battered posts
t.box(10.75,0,0.35,0.6,2.5,7.6,"stone")
for v in (-3.5,-1.2,1.2,3.5): t.box(11.75,v,0.55,2.95,0.24,0.24,"trim")
t.hip(10.75,0,2.7,7.9,2.95,3.62,over=0.25)
t.box(11.85,0,0,0.4,0.9,2.2,"stone")  # steps
# rear kitchen gable + woodshed shed west
t.walls(-5.2,0.6,5.0,6.2,3.15,0.4); t.gable(-5.2,0.6,5.0,6.2,3.15,5.15,axis="u",over=0.3)
t.row("+v",-5.2,0.6,5.0,6.2,2,1.2,2.6,w=0.85); t.row("-v",-5.2,0.6,5.0,6.2,2,1.2,2.6,w=0.85)
t.walls(-9.2,0.9,3.2,5.4,2.55,0.35)
b.quad("roof",t.P(-10.95,-2.0,2.55),t.P(-7.45,-2.0,3.25),t.P(-7.45,3.8,3.25),t.P(-10.95,3.8,2.55))
t.panel(-10.8,0.9,-1,0,0.4,2.2,w=0.95,mat="door")

# Independent review fix: porch railing rails + round gable vent frame (photo #2)
for h_ in (0.95,1.45): t.box(11.75,0,h_,h_+0.12,0.14,7.1,"trim")
t.box(9.66,0,5.08,5.82,0.2,0.78,"trim"); t.box(9.72,0,5.2,5.7,0.2,0.52,"accent")
t.box(11.9,0,0,0.28,1.25,3.0,"stone")

finish(b,3.7,6.55,
 ["Text: 1.5-story front-gable 25x40ft white wood, stone piers, east full-width hipped porch on 4 battered posts, central door, gable vent, rear kitchen gable + woodshed shed",
  "Photos viewed: white gable front, wide hipped porch, side 3 windows, steep main roof"],
 ["Porch railing simplified; bell tower removed (not modelled, per text); additions sized to footprint"],
 "Footprint 19.7m incl rear additions, east 8.1m vs 25ft main width; fit good.")
