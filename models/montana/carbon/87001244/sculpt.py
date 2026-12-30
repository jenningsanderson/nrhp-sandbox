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
 {'gersId':'2fac5921-9178-4029-b227-bba260437af8','version':4,
  'outline':[[-108.9167139,45.2953396],[-108.9167144,45.2954076],[-108.9166944,45.2954076],[-108.9166957,45.2955823],[-108.9168807,45.2955817],[-108.9168789,45.295339],[-108.9167139,45.2953396]]},
]
footprints.use(FOOTPRINTS, name='Methodist Episcopal Church and Parsonage')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/carbon/87001244/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":'2026-12-27 independent review (did not sculpt): cache text read, 8 photo pages + render2 viewed; spire short vs photos, east triplet offset from transept gable centre, hall windows tall singles vs paired 6/6 bands, ramp floating slab, viewpoint cropped. Fixed taller tower/belfry/steep spire/finial, east triplet centred -6.2, paired hall windows, sloped ramp+posts/rail, gable shingle panels, AZ to SE; render3 viewed. Publishable unchanged: footprint fits church+parish hall, parsonage separate/unmodelled.'}}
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

REF="87001244"; AZ=325  # indep: camera S/SE tower+south gable+hall as SE photo (render2 cropped hall side)
# Evidence: wood-frame church cross-gable plan, tall bell tower above entry
# vestibule at juncture of ells, large gable parish hall appended rear 1947,
# novelty siding, scalloped/diamond shingles gable ends, tall narrow 1/1
# triplet in three gable ends centre stained glass E/W, green asphalt roofs,
# high concrete foundation, basement entry east, ramp west, parish hall 6/6
# band windows, small covered entry west hall. Parsonage (2nd contributing):
# 1.5-story gable, enclosed front porch north, 896sqft - separate building.
# Photos viewed: white church, spired tower, cross gables, long hall; parsonage.
# Footprint 14.5x26.9m/377m2 fits church+parish hall (front south, hall rear
# north); parsonage not in matched footprint. Model matched building only.
b=B(REF,wall=(0.93,0.92,0.88),roof=(0.3,0.42,0.34),trim=(0.97,0.96,0.93),accent=(0.6,0.55,0.48))
b.colors["stained"]=(0.35,0.45,0.62); b.colors["stone"]=(0.62,0.6,0.56)
t=T(b,0,0,(1,0))  # absolute plan coords of footprint
# church south block x -9.6..3.3, y -9.9..3.0; parish hall north y 3..17 x -9.6..4.7
t.walls(-3.15,-3.45,12.9,12.9,1.1,mat="stone"); t.walls(-3.15,-3.45,12.9,12.9,5.2,1.05)
t.gable(-3.15,-3.45,12.9,12.9,5.2,8.9,axis="v")   # main ridge N-S
t.gable(-3.15,-6.2,12.9,7.4,5.2,8.55,axis="u")    # transept cross gable
t.walls(-2.45,10.0,14.3,14.0,1.0,mat="stone"); t.walls(-2.45,10.0,14.3,14.0,4.6,0.95)
t.gable(-2.45,10.0,14.3,14.0,4.6,7.9,axis="v")    # parish hall
# bell tower at SE juncture of ells + spire + belfry openings
t.box(2.35,-8.6,0,10.15,2.5,2.5,"wall"); t.box(2.35,-8.6,7.35,7.6,2.72,2.72,"trim")  # indep: taller tower + belfry band (photos)
t.pyramid(2.35,-8.6,2.75,2.75,10.15,14.15,over=0.18)  # steep spire well above ridge
t.panel(2.35,-9.85,0,-1,7.85,9.75,1.0,mat="accent",arch=True)
t.panel(3.6,-8.6,1,0,7.85,9.75,1.0,mat="accent",arch=True)
t.panel(2.35,-9.85,0,-1,3.2,5.6,0.62,arch=True)  # tall tower window (photo)
t.box(2.35,-8.6,14.1,14.85,0.13,0.13,"accent")  # finial
# entry vestibule south + doors + ramp west
t.walls(-1.2,-10.35,3.4,0.9,3.4); t.gable(-1.2,-10.35,3.4,0.9,3.4,4.35,axis="v",over=0.15)
t.panel(-1.2,-10.8,0,-1,0.05,2.6,1.15,"door")
b.quad("accent",t.P(-9.75,-9.9,0.15),t.P(-8.35,-9.9,0.15),t.P(-8.35,-3.2,1.15),t.P(-9.75,-3.2,1.15))  # indep: sloped west ramp (text/photo), was floating slab
for vv in (-9.6,-7.6,-5.6,-3.6): t.box(-9.7,vv,0,0.35+(vv+9.9)*0.15+0.85,0.09,0.09,"accent")
t.box(-9.7,-6.55,1.55,1.68,0.09,6.7,"accent")  # ramp rail (approx level)
# triplet tall windows gable ends S/E/W, centre stained
for du in (-1.25,0,1.25):
 t.panel(-3.15+du,-9.9,0,-1,2.2,5.0,0.72,mat="stained" if du==0 else "glass",arch=True)
for dv in (-1.25,0,1.25):
 t.panel(-9.6,-6.2+dv,-1,0,2.2,5.0,0.72,mat="stained" if dv==0 else "glass",arch=True)
 t.panel(3.3,-6.2+dv,1,0,2.2,5.0,0.72,mat="stained" if dv==0 else "glass",arch=True)  # indep: east triplet centred on transept gable (was offset to -3.0)
t.panel(-3.15,-9.9,0,-1,6.1,7.5,1.5,mat="accent",arch=True)  # scalloped gable shingles
t.panel(-9.6,-6.2,-1,0,6.0,7.3,1.4,mat="accent",arch=True); t.panel(3.3,-6.2,1,0,6.0,7.3,1.4,mat="accent",arch=True)
# parish hall band windows 6/6 east/west/north + covered entry west
for vv in (5.2,6.15,8.7,9.65,12.2,13.15,15.4):  # indep: paired 6/6 band windows, east hall (photo)
 t.panel(4.7,vv,1,0,1.8,3.45,0.68)
for vv in (6.0,9.5,13.0,15.8): t.panel(-9.6,vv,-1,0,1.8,3.45,0.8)
t.row("+v",-2.45,10.0,14.3,14.0,3,1.8,3.45,w=0.8)
t.walls(-10.15,5.5,1.1,2.6,2.7); t.slab(-10.2,5.5,1.5,3.0,2.95)
t.panel(-10.7,5.5,-1,0,0.05,2.3,0.95,"door")
t.row("-v",-3.15,-3.45,12.9,12.9,2,0.25,0.95,w=0.8)  # basement windows
finish(b,5.2,14.85,
 ["Text: cross-gable wood church, tall bell tower at ell juncture, 1947 rear parish hall, novelty siding, scalloped/diamond gable shingles, triplet tall 1/1 gable ends centre stained, green asphalt roofs, high concrete foundation, ramp west, hall 6/6 bands",
  "Photos viewed: white church spired tower cross gables, long parish hall; parsonage separate photo"],
 ["Parsonage (2nd contributing building, 896sqft enclosed-porch house) not in matched footprint, not modelled - complex flagged, matched building only; tower exact corner inferred from photos/footprint notch; ramp rail approximated level"],
 "Footprint 14.5x26.9m/377m2 fits church (south) + 1947 parish hall (rear north); parsonage separate and unmatched.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/"models/montana/by-gers"/record(REF)["match"]["gers"]/"model.gltf", _Path(__file__).resolve().parent / 'candidate.gltf')
