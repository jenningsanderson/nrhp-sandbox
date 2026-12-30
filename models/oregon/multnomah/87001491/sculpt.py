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
 {'gersId':'54b2036f-2b32-44b1-9d31-9e312149b9c7','version':1,
  'outline':[[-122.6545288,45.517677],[-122.6545112,45.5176768],[-122.6545098,45.517589],[-122.654264,45.5175907],[-122.654186,45.5175911],[-122.654187,45.5176684],[-122.6541753,45.5176687],[-122.6541763,45.5177988],[-122.6542894,45.5177977],[-122.6542897,45.5178056],[-122.6543951,45.5178055],[-122.6543949,45.5177986],[-122.6545275,45.5177975],[-122.6545288,45.517677]]},
]
footprints.use(FOOTPRINTS, name='East Portland Branch, Public Library of Multnomah County')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/multnomah/87001491/sculpt.py"}},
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

REF="87001491"; AZ=180
# Evidence: 1911 East Portland Branch, brick, low hip roof orig green tile,
# north Italian portico triangular gable + raking corbel arcades, terra-cotta
# entry entablature/round-arch pediment, central north projection parapet
# pediment shape, elongated windows w/ terra flower boxes, terra belt cornice
# 1st floor, wood cornice lookout rafters, gabled chimneys arched openings,
# north rectangular + 3-part south section, basement. Photos: 2-story brick
# north/west, hip roof, chimney, entry stairs.
# Footprint 27.6x23.9, north entry bump center.
b=B(REF,wall=(0.58,0.36,0.3),roof=(0.34,0.42,0.38),trim=(0.85,0.78,0.68),accent=(0.72,0.58,0.44))
b.colors["stone"]=(0.8,0.75,0.66); b.colors["brick"]=(0.58,0.36,0.3)
t=T(b,b.cx,b.cy-1.45,(1,0)); su,sv,eave=27.6,23.9,8.7
t.walls(0,0,su,sv,2.2,mat="stone"); t.walls(0,0,su,sv,eave,2.1)
t.band(0,0,su,sv,4.35,4.8,"accent"); t.band(0,0,su,sv,eave-0.4,eave+0.05,"trim")
t.hip(0,1.5,su,sv-3.0,eave,11.35,over=0.6)
t.hip(0,-8.6,16.0,7.0,eave-0.5,10.35,over=0.5)  # south central section hip intersect
# central north entry projection + pediment parapet
t.walls(0,sv/2+0.55,8.3,1.3,9.9,0.0); t.gable(0,sv/2+0.55,8.3,1.5,9.9,11.15,axis="v",over=0.25,gable_mat="accent")
t.panel(0,sv/2+1.2,0,1,1.0,4.15,w=1.9,mat="door",arch=True)
t.box(0,sv/2+2.15,0,1.0,4.4,1.9,"stone")  # entry stairs block
for cx in (-8.6,8.6):
 for dx in (-2.1,0,2.1):
  t.panel(cx+dx,sv/2,0,1,5.15,7.95,w=1.05)
  t.box(cx+dx,sv/2+0.22,4.72,5.05,1.35,0.4,"accent")  # flower boxes
 t.panel(cx,sv/2,0,1,0.65,1.95,w=2.4)
for cx in (-8.6,8.6):
 for dx in (-2.1,0,2.1): t.panel(cx+dx,sv/2,0,1,2.55,4.1,w=1.0)
for face in ("+u","-u"):
 t.row(face,0,0,su,sv,5,5.15,7.95,w=1.05); t.row(face,0,0,su,sv,5,2.55,4.1,w=0.95)
t.row("-v",0,0,su,sv,7,5.0,7.7,w=1.0); t.row("-v",0,0,su,sv,7,2.5,4.0,w=0.95)
t.box(-9.5,4.5,9.2,12.15,1.15,1.15,"brick"); t.pyramid(-9.5,4.5,1.5,1.5,12.15,12.75,over=0.15,mat="brick")
t.box(9.5,-4.0,9.0,11.7,1.15,1.15,"brick")

# Independent review fix: terra entry surround + larger arched door + arch window above, corbel band
t.box(0,sv/2+1.28,0.85,5.35,3.5,0.3,"accent")
t.panel(0,sv/2+1.45,0,1,1.0,4.55,w=2.25,mat="door",arch=True)
t.panel(0,sv/2+1.45,0,1,5.65,7.85,w=1.55,arch=True)
t.box(0,sv/2+1.05,9.15,9.6,8.7,0.45,"trim")

finish(b,eave,12.75,
 ["Text: brick low hip tile roof, north portico pediment parapet + terra entry, elongated windows flower boxes, terra belt cornice, lookout rafters, gabled chimneys, north + 3-part south volumes",
  "Photos viewed: north entry stairs/terra surround, 2-story brick, hip roof, tall chimney, west windows"],
 ["Corbel arcades/flower-box relief simplified; roof colour green tile per text (metal replacement noted)"],
 "Footprint 27.6x23.9m with central north entry bump; Overture height 11.4m vs modelled hip 11.35m. Fit good.")
