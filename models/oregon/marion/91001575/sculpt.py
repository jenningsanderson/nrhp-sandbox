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
 {'gersId':'26832b7e-2137-4c57-89da-779287863dcd','version':1,
  'outline':[[-123.0367926,44.9386784],[-123.0366504,44.9389632],[-123.0369011,44.9390239],[-123.0369495,44.9389262],[-123.0369578,44.9389251],[-123.0373018,44.9390105],[-123.0373925,44.9388274],[-123.0370322,44.938738],[-123.0367926,44.9386784]]},
]
footprints.use(FOOTPRINTS, name='Elsinore Theater')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/marion/91001575/sculpt.py"}},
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

REF="91001575"; AZ=225
# Evidence: 1926 Elsinore, Tudor Gothic stucco, rectangular, flat built-up roof,
# west facade central parapeted 4-story tower, 2.5-story side towers, 2-story
# corners, auditorium parapet + buttresses behind, belt courses, deep Tudor
# arch recess 3 trefoil windows x2 levels, side tower long trefoil, corner
# Gothic pairs, marquee, 3 double doors, brown stucco grey stone outlines.
# Footprint west edge 21.5m vs text frontage little over 70ft (21.3m).
b=B(REF,wall=(0.72,0.64,0.55),roof=(0.42,0.4,0.38),trim=(0.84,0.8,0.72),accent=(0.52,0.46,0.4))
b.colors["stone"]=(0.66,0.62,0.56)
t=T(b,b.cx,b.cy,(0.945,-0.326)); su,sv=40.0,21.5
t.walls(2.5,0,su,sv,13.2); t.band(2.5,0,su,sv,13.2,13.85,"accent"); t.slab(2.5,0,su-0.8,sv-0.8,13.6,"roof",0.3)
# west front composition (-u): corners 2-story, side towers, central tower
fx=-su/2+2.5
t.walls(fx-0.6,0,3.2,sv,8.2,0.0)
for v in (-7.6,7.6): t.walls(fx-1.0,v,4.0,4.6,11.0,0.0); t.band(fx-1.0,v,4.0,4.6,11.0,11.55,"accent")
t.walls(fx-1.3,0,4.6,7.4,17.6,0.0); t.band(fx-1.3,0,4.6,7.4,17.6,18.25,"accent")
for v in (-2.9,-1.45,0,1.45,2.9): t.box(fx-3.65,v,18.25,19.15,0.35,0.5,"trim")  # parapet trefoil railing suggestion
t.box(fx-3.72,0,6.1,14.9,0.22,4.7,"accent")  # Tudor arch recess field
for v in (-1.55,0,1.55):
 t.panel(fx-3.6,v,-1,0,7.1,10.6,w=0.85,arch=True)
 t.panel(fx-3.6,v,-1,0,11.6,14.35,w=0.8,arch=True)
 t.panel(fx-3.6,v*0.55,-1,0,15.55,16.9,w=0.55)
for v in (-7.6,7.6): t.panel(fx-3.0,v,-1,0,6.4,10.1,w=0.9,arch=True)
for v in (-10.0,-8.9,8.9,10.0): t.panel(fx-2.2,v,-1,0,5.4,7.6,w=0.75,arch=True)
# marquee + doors
t.box(fx-3.8,0,3.15,4.25,3.8,sv+1.0,"accent"); t.box(fx-5.75,0,3.0,4.65,0.4,7.5,"trim")
t.band(fx-0.6,0,3.2,sv,5.05,5.4,"trim"); t.band(fx-1.3,0,4.6,7.4,10.85,11.2,"trim")
for v in (-2.4,0,2.4): t.panel(fx-2.2,v,-1,0,0.1,3.0,w=1.7,mat="door")
t.row("+v",2.5,0,su,sv,6,5.5,9.5,w=1.1,arch=True); t.row("-v",2.5,0,su,sv,6,5.5,9.5,w=1.1,arch=True)

# Independent review fix: stepped central parapet shoulders, taller marquee fascia/sign band, side-tower belts
for v in (-4.35,4.35): t.box(fx-1.3,v,15.9,17.15,4.4,1.25,"wall"); t.box(fx-1.3,v,17.15,17.55,4.5,1.35,"accent")
t.box(fx-5.85,0,2.95,4.85,0.45,10.5,"trim"); t.box(fx-6.12,0,3.35,4.45,0.22,8.6,"accent")
for v in (-7.6,7.6): t.band(fx-1.0,v,4.0,4.6,8.15,8.5,"trim")

finish(b,13.2,19.15,
 ["Text: Tudor Gothic stucco, flat roof, central 4-story parapeted tower, 2.5-story side towers, 2-story corners, Tudor arch recess 3+3 trefoil windows, side/corner Gothic windows, marquee, 3 double doors",
  "Photos viewed: west front tower composition, arched windows, ELSINORE marquee, stepped parapets"],
 ["Trefoil/art-glass detail simplified to arched panels; vertical sign removed in 1962 storm not modelled; depth composed within footprint"],
 "Footprint west edge 21.5m vs text frontage >70ft (21.3m); depth ~40m auditorium. Fit good.")
