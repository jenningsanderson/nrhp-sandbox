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
 {'gersId':'c779e4a8-3dc4-456a-b3d2-e06291ed291e','version':2,
  'outline':[[-122.9766426,45.3002026],[-122.976843,45.3002037],[-122.9768451,45.3000126],[-122.9768462,45.2999224],[-122.9766458,45.2999213],[-122.9766455,45.2999497],[-122.9766426,45.3002026]]},
]
footprints.use(FOOTPRINTS, name='Cameo Theatre')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/yamhill/100003055/sculpt.py"}},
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

REF="100003055"; AZ=180
# Evidence: 1937 2.5-story board-formed concrete Art Deco/Streamline Moderne,
# smooth walls, asymmetrical north facade, recessed entry west under trapezoid
# marquee, recessed storefront east, projecting west bay w/ stepped vertical
# spans + black glass + vertical CAMEO sign, east bay 3 five-light vertical
# windows, grooved cornice, flat TPO roof w/ parapet, utilitarian sides/rear.
# Photos (Text figs12-16): cream facade, marquee w/ round cameo medallion,
# vertical sign. Facade 50ft5in=15.4m vs footprint north edge 15.7m.
b=B(REF,wall=(0.88,0.84,0.76),roof=(0.45,0.44,0.42),trim=(0.72,0.68,0.6),accent=(0.12,0.12,0.13))
b.colors["stone"]=(0.6,0.57,0.52)
t=T(b,b.cx,b.cy,(1,0)); su,sv,eave=15.7,31.0,8.4
t.walls(0,0,su,sv,eave); t.band(0,0,su,sv,eave,eave+0.55,"wall"); t.slab(0,0,su-0.4,sv-0.4,eave+0.25,"roof",0.2)
# north front (+v): west projecting bay + stepped spans, east bay
t.box(-3.6,sv/2+0.18,0,9.3,6.4,0.5,"wall")
for i,dx in enumerate((-5.6,-3.6,-1.6)): t.box(dx,sv/2+0.45,4.6,9.55-i*0.0,0.85,0.35,"trim")
t.box(-3.6,sv/2+0.5,5.0,8.9,1.15,0.3,"accent")  # black Carrara glass / vertical sign field
t.band(0,sv/2-0.1,su,0.5,7.85,8.4,"trim")        # grooved cornice suggestion
for u in (2.2,4.3,6.4): t.panel(u,sv/2,0,1,4.9,7.7,w=0.85)  # east 3 five-light verticals
for u in (-6.3,-5.0): t.panel(u,sv/2+0.35,0,1,5.0,7.6,w=0.6)
# marquee trapezoid slab west + medallion + recessed entry; storefront east
t.box(-3.6,sv/2+1.5,2.65,3.75,8.6,3.0,"trim"); t.box(-3.6,sv/2+2.75,2.6,4.15,1.7,0.35,"trim")
t.panel(-4.6,sv/2,0,1,0.05,2.6,w=1.5,mat="door"); t.panel(-2.4,sv/2,0,1,0.05,2.6,w=1.5,mat="door")
t.panel(3.4,sv/2,0,1,0.4,2.7,w=2.2); t.panel(6.1,sv/2,0,1,0.4,2.7,w=2.0); t.panel(4.75,sv/2,0,1,0.05,2.6,w=1.0,mat="door")
# rear south exits/freight, sides blank (text)
t.row("-v",0,0,su,sv,3,0.05,2.4,w=1.1,mat="door")

# Independent review fix: cameo medallion + light marquee fascia (figs14-16), taller sign fin, black storefront base
for w_,h0_,h1_ in [(1.5,3.85,5.35),(1.9,4.05,5.15),(1.15,3.7,5.5)]: t.box(-3.6,sv/2+3.05,h0_,h1_,w_,0.28,"trim")
t.box(-3.6,sv/2+3.22,4.25,4.95,0.95,0.16,"accent")
t.box(-3.6,sv/2+1.5,3.55,3.95,8.8,3.15,"wall")
t.box(-3.6,sv/2+0.55,8.9,10.15,0.85,0.32,"accent")
t.box(4.75,sv/2+0.12,0,0.42,6.4,0.24,"accent")

finish(b,eave,10.15,
 ["Text: 2.5-story concrete Art Deco/Streamline, asymmetrical north facade, recessed west entry under trapezoid marquee, east storefront, projecting west bay w/ stepped spans+black glass+vertical sign, east 3 five-light vertical windows, grooved cornice, flat roof parapet, blank sides, rear exits",
  "Photos viewed (Text figs 12-16, 1937): cream facade, marquee with round cameo medallion, vertical CAMEO sign, storefront east"],
 ["Sign lettering/medallion portrait not modelled (no textures); marquee trapezoid simplified to slab; height inferred from 2.5 stories (no Overture height)"],
 "Footprint 15.7m north edge vs text facade 50ft5in (15.4m); depth 31m auditorium volume. Fit good.")
