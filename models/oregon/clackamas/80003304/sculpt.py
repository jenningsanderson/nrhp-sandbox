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
 {'gersId':'cd3e85c4-8aff-44b4-bc51-02e0b9cb48a9','version':2,
  'outline':[[-122.4587481,45.4160808],[-122.4589922,45.4160714],[-122.4589841,45.4159772],[-122.4589171,45.4159791],[-122.458909,45.4159188],[-122.4588071,45.4159207],[-122.4588151,45.4159734],[-122.4587347,45.4159753],[-122.4587481,45.4160808]]},
]
footprints.use(FOOTPRINTS, name='Damascus School')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["gers"]
 out=ROOT/"models/oregon/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/oregon/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/oregon/clackamas/80003304/sculpt.py"}},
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

REF="80003304"; AZ=45
# Evidence: 1876 1-story frame school 24x36ft S-N, cedar shingle gable,
# square louvered belfry pyramidal roof straddling south front gable,
# 3 bays side walls, facade bay each side of entry; 1902-11 offset east
# vestibule 11ft deep + perpendicular gable classroom wing 24x28ft east =
# L plan, paired west windows. Photos: white siding, belfry, wing east.
# Footprint L 19.1x17.9m/265m2 larger than text volumes (~150m2): composed
# within footprint envelope, mismatch noted.
b=B(REF,wall=(0.9,0.88,0.83),roof=(0.42,0.39,0.35),trim=(0.86,0.84,0.79),accent=(0.55,0.5,0.44))
b.colors["stone"]=(0.62,0.6,0.56)
t=T(b,b.cx,b.cy,(1,0))
t.walls(-5.0,1.2,9.5,14.0,0.5,mat="stone"); t.walls(-5.0,1.2,9.5,14.0,3.9,0.45)
t.gable(-5.0,1.2,9.5,14.0,3.9,7.15,axis="v",over=0.4)
t.walls(3.6,4.2,11.5,9.2,3.7,0.45); t.gable(3.6,4.2,11.5,9.2,3.7,6.6,axis="u",over=0.4)
# offset vestibule south
t.walls(-0.6,-7.0,5.2,3.6,3.0,0.4); t.hip(-0.6,-7.0,5.2,3.6,3.0,3.85,over=0.3)
t.panel(-0.6,-8.8,0,-1,0.45,2.6,w=1.05,mat="door")
t.panel(-2.5,-8.8,0,-1,1.2,2.6,w=0.85); t.panel(1.3,-8.8,0,-1,1.2,2.6,w=0.85)
# belfry at south gable of main
for du,dv in [(-0.75,-0.75),(0.75,-0.75),(0.75,0.75),(-0.75,0.75)]: t.box(-5.0+du,-5.2+dv,6.55,8.35,0.24,0.24,"trim")
t.box(-5.0,-5.2,7.15,8.3,1.35,1.35,"accent")  # louvered core
t.pyramid(-5.0,-5.2,2.5,2.5,8.35,9.85,over=0.3)
# windows: main west paired bays, east side, wing south/north, facade pair
t.row("-u",-5.0,1.2,9.5,14.0,3,1.35,3.15,w=1.15)
t.row("-v",3.6,4.2,11.5,9.2,3,1.3,3.0,w=0.95); t.row("+v",3.6,4.2,11.5,9.2,3,1.3,3.0,w=0.95)
t.panel(-7.6,-5.8,0,-1,1.35,3.15,w=0.95); t.panel(-2.6,-5.8,0,-1,1.35,3.15,w=0.95)

# Independent review fix: open louvered belfry (light core + louver bands), larger pyramidal cap, eave trim
t.box(-5.0,-5.2,7.15,8.3,1.42,1.42,"trim")
for h_ in (7.45,7.85,8.2): t.box(-5.0,-5.2,h_,h_+0.16,1.5,1.5,"accent")
t.pyramid(-5.0,-5.2,3.05,3.05,8.35,10.05,over=0.35)
t.band(-5.0,1.2,9.5,14.0,3.62,3.92,"trim"); t.band(3.6,4.2,11.5,9.2,3.42,3.72,"trim")

finish(b,3.9,10.05,
 ["Text: 1876 24x36ft frame gable school, louvered belfry pyramidal roof at south gable, 3 side bays, offset vestibule, perpendicular 24x28ft east wing L-plan",
  "Photos viewed: white school, open belfry, east wing, vestibule, tall side windows"],
 ["Footprint oversize vs text dims (see mismatch); volumes scaled to footprint envelope; porch aedicula superseded by vestibule per text"],
 "Footprint L 19.1x17.9m/265m2 vs text volumes ~150m2: shape/orientation match, scale ~1.3x linear. Publishable with mismatch labelled.")
