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
 {'gersId':'a3485b8c-af2c-45da-a822-933b040c2ba4','version':1,
  'outline':[[-122.6827926,45.5192834],[-122.6834303,45.5194523],[-122.6835307,45.5192661],[-122.683651,45.5190431],[-122.6830133,45.5188742],[-122.6829403,45.5190095],[-122.682904,45.5190768],[-122.6828817,45.5191181],[-122.6827926,45.5192834]]},
]
footprints.use(FOOTPRINTS, name='Central Building, Public Library')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/multnomah/79002129/sculpt.py"}},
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

REF="79002129"; AZ=45
# Evidence: 1913 Central Library, 3 story 150x178ft full block, RC frame,
# sandstone basement, red Mission brick Flemish bond 1st/2nd, sandstone corner
# pilasters/trim/cornice/parapet. Photos: rusticated stone basement w/ small
# windows, tall round-arched windows main floor, small square upper windows,
# 3 arched east doors, deep cornice + parapet, flat roof.
# Footprint long edges 53.1m, depth ~48m, area 2588 vs 150x178ft=2480m2.
b=B(REF,wall=(0.62,0.36,0.28),roof=(0.35,0.33,0.3),trim=(0.82,0.76,0.66),accent=(0.5,0.44,0.36))
b.colors["stone"]=(0.78,0.72,0.62); b.colors["brick"]=(0.62,0.36,0.28)
t=T(b,b.cx,b.cy,(0.94,-0.36)); su,sv=52.0,47.0
t.walls(0,0,su,sv,3.4,mat="stone"); t.walls(0,0,su,sv,16.6,3.3,mat="wall")
t.band(0,0,su,sv,3.3,3.75,"trim"); t.band(0,0,su,sv,16.6,17.7,"trim"); t.band(0,0,su,sv,17.7,18.6,"wall")
t.slab(0,0,su+0.1,sv+0.1,18.62,"roof",0.22)
for cu,cv in [(-su/2,-sv/2),(su/2,-sv/2),(su/2,sv/2),(-su/2,sv/2)]: t.box(cu,cv,3.3,16.6,1.5,1.5,"trim")  # corner pilasters
# east front (+u): 9 tall arches, 3 center doors, upper squares, basement smalls
t.row("+u",0,0,su,sv,9,4.6,11.6,w=1.7,arch=True)
for v in (-4.7,0,4.7): t.panel(su/2,v,1,0,0.1,4.4,w=1.7,mat="door",arch=True)
t.row("+u",0,0,su,sv,9,13.2,15.4,w=1.15)
t.row("+u",0,0,su,sv,9,0.9,2.5,w=1.0)
for face in ("+v","-v"):
 t.row(face,0,0,su,sv,11,4.6,11.6,w=1.7,arch=True)
 t.row(face,0,0,su,sv,11,13.2,15.4,w=1.15)
 t.row(face,0,0,su,sv,11,0.9,2.5,w=1.0)
t.row("-u",0,0,su,sv,9,4.6,11.6,w=1.7,arch=True); t.row("-u",0,0,su,sv,9,13.2,15.4,w=1.15)

# Independent review fix: stone parapet/frieze (photo), east pilaster strips + entry platform
t.band(0,0,su,sv,17.7,18.62,"stone"); t.band(0,0,su,sv,15.65,16.6,"trim")
for v in (-17.5,-11.7,-5.85,5.85,11.7,17.5): t.box(su/2+0.08,v,3.75,15.65,0.3,0.85,"trim")
t.box(su/2+1.15,0,0,0.45,2.3,15.0,"stone")

finish(b,16.6,18.6,
 ["Text: 3-story 150x178ft, sandstone basement, red Mission brick upper, sandstone pilasters/trim/cornice/parapet",
  "Photos viewed: rusticated basement, tall round-arched main windows, small square upper windows, 3 arched east doors, deep cornice/parapet"],
 ["Bay counts from photos approx (9 east / 11 sides); inscription frieze not modelled; height vs Overture 21.3m - parapet modelled 18.6m from photo proportions"],
 "Footprint 53x48m/2588m2 vs text 150x178ft (45.7x54.3m/2480m2) rotated block; fit good.")
