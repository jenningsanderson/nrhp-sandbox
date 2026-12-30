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
 {'gersId':'7a2f403a-5416-42f8-8139-5369367b43a6','version':3,
  'outline':[[-121.3173947,44.0564077],[-121.3176187,44.0565337],[-121.3178577,44.0563141],[-121.3177318,44.0562433],[-121.317773,44.0562054],[-121.3176945,44.0561612],[-121.317666,44.0561874],[-121.3175727,44.056135],[-121.3173957,44.0562976],[-121.3174694,44.0563391],[-121.3173947,44.0564077]]},
]
footprints.use(FOOTPRINTS, name='Deschutes County Library')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/deschutes/93000914/sculpt.py"}},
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

REF="93000914"; AZ=45
# Evidence: 1939 Deschutes County Library, 1-story modified I-plan, brisk
# side-gabled volumes joined by perpendicular section, Arts&Crafts close
# verges, small pedimented portico center east front on square posts +
# curvilinear corbels, round-head louver slits gable peaks, 2 dormer vents
# front slope, Dolly Varden / board-batten siding, north addition 1957,
# standing-seam metal roof (orig shingle). Photos: steep metal roof east,
# portico, horizontal siding, dark window band.
# Footprint rotated 52deg complex 924m2 incl addition.
b=B(REF,wall=(0.78,0.72,0.64),roof=(0.48,0.5,0.52),trim=(0.6,0.54,0.46),accent=(0.42,0.38,0.33))
b.colors["stone"]=(0.58,0.55,0.5)
t=T(b,b.cx,b.cy,(0.62,0.79))
# east front volume (-v face), west volume, connector; side gables axis u
for cv,svv in [(-6.2,10.5),(6.8,10.0)]:
 t.walls(0,cv,21.0,svv,3.55); t.gable(0,cv,21.0,svv,3.55,7.45,axis="u",over=0.3)
 t.band(0,cv,21.0,svv,2.75,3.55,"accent")  # board-batten band sill-to-eave
t.walls(0,0.2,9.0,8.5,3.35); t.gable(0,0.2,9.0,8.5,3.35,6.35,axis="v",over=0.3)
# north addition lower (+u end)
t.walls(12.6,1.5,5.5,13.0,3.15); t.gable(12.6,1.5,5.5,13.0,3.15,5.9,axis="v",over=0.3)
# east portico center front (-v)
t.box(0,-12.15,0,0.35,4.6,1.9,"stone")
for du in (-1.9,1.9): t.box(du,-12.75,0.3,2.95,0.32,0.32,"trim")
t.gable(0,-12.15,5.6,2.4,2.95,4.45,axis="v",over=0.3)
t.panel(0,-11.45,0,-1,0.35,2.7,w=1.35,mat="door")
t.row("-v",0,-6.2,21.0,10.5,7,1.05,2.7,w=1.35)
t.row("+v",0,6.8,21.0,10.0,7,1.05,2.7,w=1.2)
for face in ("+u","-u"):
 t.row(face,0,-6.2,21.0,10.5,2,1.1,2.7,w=1.0)
 t.panel(10.5 if face=="+u" else -10.5,-6.2,1 if face=="+u" else -1,0,5.5,6.5,w=0.4,mat="accent",arch=True)
for du in (-5.5,5.5): t.box(du,-10.15,5.15,5.95,0.85,0.7,"accent")  # dormer vents front slope

# Independent review fix: larger east portico pediment/posts, dark window band, eave fascia (photo 1-2)
for du in (-2.35,2.35): t.box(du,-12.85,0.3,3.05,0.42,0.42,"trim")
t.gable(0,-12.25,6.9,2.9,3.05,4.75,axis="v",over=0.35)
t.box(0,-11.62,0.92,2.82,19.6,0.22,"accent")
t.box(0,-11.55,3.28,3.62,21.4,0.35,"trim")

finish(b,3.55,7.45,
 ["Text: 1-story modified I-plan side-gabled volumes + perpendicular connector, pedimented east portico on square posts, gable louver slits, 2 dormer vents, board-batten band, north addition, metal roof",
  "Photos viewed: steep standing-seam east roof, central portico, horizontal siding, window band"],
 ["I-plan volumes composed within rotated footprint; siding texture not modelled; addition massing approx"],
 "Footprint 924m2 rotated complex incl 1957 north addition; east front edge matches photo orientation. Fit acceptable, addition labelled.")
