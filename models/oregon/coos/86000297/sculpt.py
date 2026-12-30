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
 {'gersId':'382dbca6-62cb-4c89-847a-f620be48fd6e','version':2,
  'outline':[[-124.2173615,43.3692507],[-124.2174487,43.3692507],[-124.2174487,43.3691366],[-124.2171832,43.3691366],[-124.2171832,43.3692507],[-124.2172744,43.3692507],[-124.2172744,43.3692721],[-124.2173615,43.3692721],[-124.2173615,43.3692507]]},
]
footprints.use(FOOTPRINTS, name='Coos Bay Carnegie Library')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/coos/86000297/sculpt.py"}},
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

REF="86000297"; AZ=135
# Evidence: 1914 Carnegie, 1 story atop part-above-grade basement, rectangular,
# projecting central pedimented portico Doric entablature, concrete/stucco,
# rough basement to water table, smooth upper to string course + sheet-metal
# dentil cornice, low hipped wood-shingle roof, paired/tripartite round-arch
# windows, colossal round-arch portal double door. North front.
# Footprint 21.5x12.6 main + 7x2.4 north portico bump.
b=B(REF,wall=(0.84,0.8,0.72),roof=(0.42,0.38,0.34),trim=(0.9,0.87,0.8),accent=(0.55,0.5,0.44))
b.colors["stone"]=(0.66,0.62,0.56); b.colors["brick"]=(0.6,0.4,0.34)
t=T(b,b.cx+0.1,b.cy-3.7,(1,0)); su,sv,eave=21.5,12.6,6.3
t.walls(0,0,su,sv,1.7,mat="stone"); t.walls(0,0,su,sv,eave,1.6)
t.band(0,0,su,sv,1.6,1.95,"trim"); t.band(0,0,su,sv,eave-0.45,eave+0.05,"trim")
t.hip(0,0,su,sv,eave,8.15,over=0.55)
# portico north
t.walls(0,sv/2+1.1,7.0,2.4,eave,0.0); t.band(0,sv/2+1.1,7.0,2.4,eave-0.45,eave+0.05,"trim")
t.gable(0,sv/2+1.1,7.0,2.6,eave,8.35,axis="v",over=0.4)  # pediment, ridge N-S
t.panel(0,sv/2+2.3,0,1,0.35,4.9,w=2.5,mat="door",arch=True)
t.box(0,sv/2+3.0,0,0.35,3.6,1.2,"stone")  # steps
for cx in (-7.2,7.2):
 for dx in (-1.25,0,1.25): t.panel(cx+dx,sv/2,0,1,3.1,5.35,w=0.95,arch=True)  # tripartite arches
 t.panel(cx,sv/2,0,1,0.35,1.45,w=2.6)  # basement bank
for face in ("+u","-u"):
 t.row(face,0,0,su,sv,2,3.0,5.5,w=1.15,arch=True)
 t.row(face,0,0,su,sv,2,0.35,1.45,w=1.4)
t.row("-v",0,0,su,sv,5,3.1,5.35,w=1.0,arch=True)
t.box(7.8,-2.5,7.0,8.28,0.85,0.85,"brick")

# Independent review fix: dark arched portal, Doric columns, wider entablature; chimney lowered below pediment
t.panel(0,sv/2+2.42,0,1,0.35,5.15,w=2.35,mat="glass",arch=True)
for dx in (-2.85,2.85): t.box(dx,sv/2+2.35,0.35,5.85,0.55,0.55,"trim")
t.box(0,sv/2+1.55,5.8,6.35,7.9,2.9,"trim")

finish(b,eave,8.35,
 ["Text: 1 story + raised basement, rectangular, central pedimented Doric portico, stucco, water table, dentil cornice, low hip shingle roof, tripartite round-arch windows, colossal arched portal",
  "Photos viewed: north front portico+pediment, arched portal, tripartite arches flanking, raised basement, low hip roof"],
 ["Dentils/portal grille simplified; chimney in photo modelled small"],
 "Footprint main 21.5x12.6m + north portico bump 7x2.4m matches text/photo; fit good.")
# small chimney (photo)
