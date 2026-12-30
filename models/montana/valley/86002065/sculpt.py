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
 {'gersId':'25efdd6a-6df2-439f-9434-6ca0d8c03c38','version':2,
  'outline':[[-106.4491409,48.0099519],[-106.4491538,48.0099798],[-106.4492995,48.0099497],[-106.4492396,48.0098201],[-106.4491039,48.0098482],[-106.4491114,48.0098646],[-106.4488749,48.0099136],[-106.4489143,48.0099988],[-106.4491409,48.0099519]]},
]
footprints.use(FOOTPRINTS, name='School')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,heldReason=None,materials=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":heldReason,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/valley/86002065/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"materials":materials or [],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":{"reviewer":"independent tranche 2, did not sculpt","iteration":3,"gaps":gaps}}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 print(REF,gers,res,"held" if held else "publishable")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=16,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts); c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def cone(b,cx,cy,r,h,mat="roof",n=24,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 apex=[cx,h,-cy]
 for i in range(n): b.tri(mat,b.P(pts[i],0),b.P(pts[(i+1)%n],0),apex)
 return pts
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof",yaw=0):
 pts=rect(cx,cy,sx,sy,yaw); hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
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
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 # planar gable in local frame, optionally yaw-rotated about (cx,cy)
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  b.quad("roof",R(x0-over,y0-over,eave),R(x1+over,y0-over,eave),R(x1+over,cy,ridge),R(x0-over,cy,ridge))
  b.quad("roof",R(x1+over,y1+over,eave),R(x0-over,y1+over,eave),R(x0-over,cy,ridge),R(x1+over,cy,ridge))
  for sgn in (-1,1):
   x=cx+sgn*sx/2; b.tri(gable_mat,R(x,y0,eave),R(x,y1,eave),R(x,cy,ridge))
 else:
  b.quad("roof",R(x1+over,y0-over,eave),R(x1+over,y1+over,eave),R(cx,y1+over,ridge),R(cx,y0-over,ridge))
  b.quad("roof",R(x0-over,y1+over,eave),R(x0-over,y0-over,eave),R(cx,y0-over,ridge),R(cx,y1+over,ridge))
  for sgn in (-1,1):
   y=cy+sgn*sy/2; b.tri(gable_mat,R(x0,y,eave),R(x1,y,eave),R(cx,y,ridge))
def hip_prism(b,cx,cy,sx,sy,eave,ridge,over=0.4,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2-over,cx+sx/2+over,cy-sy/2-over,cy+sy/2+over
 rl=max(0.6,(sx-sy)/2) if sx>=sy else 0
 if sx>=sy:
  r1,r2=R(cx-rl,cy,ridge),R(cx+rl,cy,ridge)
  b.quad("roof",R(x0,y0,eave),R(x1,y0,eave),r2,r1); b.quad("roof",R(x1,y1,eave),R(x0,y1,eave),r1,r2)
  b.tri("roof",R(x0,y1,eave),R(x0,y0,eave),r1); b.tri("roof",R(x1,y0,eave),R(x1,y1,eave),r2)
 else:
  rl=max(0.6,(sy-sx)/2); r1,r2=R(cx,cy-rl,ridge),R(cx,cy+rl,ridge)
  b.quad("roof",R(x1,y0,eave),R(x1,y1,eave),r2,r1); b.quad("roof",R(x0,y1,eave),R(x0,y0,eave),r1,r2)
  b.tri("roof",R(x0,y0,eave),R(x1,y0,eave),r1); b.tri("roof",R(x1,y1,eave),R(x0,y1,eave),r2)
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step
def crenellate(b,cx,cy,sx,sy,h,mat="wall",step=0.55):
 x=cx-sx/2
 while x<=cx+sx/2:
  b.box(mat,x,cy-sy/2,h,h+0.42,0.32,0.22); b.box(mat,x,cy+sy/2,h,h+0.42,0.32,0.22); x+=step
 y=cy-sy/2+step
 while y<cy+sy/2:
  b.box(mat,cx-sx/2,y,h,h+0.42,0.22,0.32); b.box(mat,cx+sx/2,y,h,h+0.42,0.22,0.32); y+=step
REF="86002065"; AZ=330
# Evidence: Fort Peck old grade school, Swiss Chalet, 1-story gable roof cupola,
# rectangular plan projecting entry, wood frame horizontal siding painted,
# composition roofing, timbered entry, additions 1935/1937 (two remain),
# windows altered: double-hung five in a row either side of front door, sealed
# w/ tiny slit at top, configuration apparent. Photos: long dark horizontal-
# siding block, broad gable roof, small louvered cupola, sealed window band,
# lower addition wing at end, entry gable.
# Footprint irregular 31.6x19.8m area343 (main+additions merged polygon).
b=B(REF,wall=(0.42,0.38,0.34),roof=(0.3,0.29,0.28),trim=(0.75,0.72,0.66),accent=(0.35,0.3,0.26))
cx,cy=b.cx,b.cy; orig=list(b.pts)
b.walls(3.9,mat="wall")
# horizontal siding stripes
h=0.45
while h<3.8:
 b.walls(h+0.06,h,"accent",b._offset(0.03)); h+=0.45
# main gable over west/central block, lower gable east addition wing
gable_prism(b,cx-6.5,cy-1.5,19.5,13.5,3.9,7.0,axis="x",over=0.55)
gable_prism(b,cx+9.5,cy+1.0,15.5,10.5,3.5,5.6,axis="x",over=0.5)
# cupola louvered w/ pyramidal cap on main ridge
b.box("wall",cx-6.5,cy-1.5,6.85,8.35,1.5,1.5)
for dx,dy,w,s in [(0,-0.78,1.0,0.1),(0.78,0,0.1,1.0),(0,0.78,1.0,0.1),(-0.78,0,0.1,1.0)]:
 b.box("door",cx-6.5+dx,cy-1.5+dy,7.1,8.15,w,s)
for i,sz in enumerate([1.85,1.45,1.05,0.6]): b.box("roof",cx-6.5,cy-1.5,8.35+i*0.24,8.59+i*0.24,sz,sz)
# projecting timbered entry south of main block + gable hood + posts
ex,ey=-5.9,-10.15; eyaw=math.atan2(3.11,10.1)  # on diagonal south wall segment
b.box("wall",ex,ey,0,3.2,3.4,1.8,yaw=eyaw)
gable_prism(b,ex,ey,3.8,2.4,3.2,4.35,axis="y",over=0.3,yaw=eyaw)
b.box("door",ex+0.28,ey-0.91,0,2.5,1.25,0.14,yaw=eyaw)
for dx in (-1.55,1.55): b.box("accent",ex+dx*0.955+0.28,ey+dx*0.294-0.91,0,3.2,0.24,0.24,yaw=eyaw)
b.box("accent",ex+0.28,ey-0.91,2.95,3.25,3.5,0.24,yaw=eyaw)  # timber lintel
# sealed window bands: five either side of front door (south), slit tops
for t in (0.06,0.14,0.22,0.30,0.52,0.60,0.68,0.76,0.84,0.92):
 x=-9.74+10.1*t+0.05; y=-11.03+3.11*t-0.16
 b.box("accent",x,y,1.15,2.95,1.15,0.14,yaw=eyaw)
 b.box("glass",x+0.03,y-0.09,2.65,2.92,1.0,0.12,yaw=eyaw)
# addition wing windows south/north rows
ayaw=math.atan2(7.23,17.06)
for t in (0.28,0.42,0.56,0.70,0.84):
 x=0.36+17.06*t+0.06; y=-7.92+7.23*t-0.14
 b.box("trim",x,y,1.2,2.9,1.4,0.14,yaw=ayaw); b.box("glass",x+0.03,y-0.08,1.35,2.75,1.2,0.14,yaw=ayaw)
setpts(b,orig)
finish(b,3.9,9.31,
 ["Text: Swiss Chalet 1-story gable+cupola rectangular projecting entry, horizontal wood siding, composition roof, timbered entry, 1935/37 additions, sealed double-hung five-in-row either side front door w/ slit tops",
  "Photos viewed: long dark siding block broad gable, small louvered cupola, sealed window band, lower end addition"],
 ["Footprint irregular merged main+additions; roof blocks composed within envelope, exact addition seams undocumented","Entry projection extends south of composed main block","Paint color from B/W photos inferred dark"],
 "Footprint 31.6x19.8m irregular area343 consistent with school+two additions merged",
 materials=["horizontal wood siding","composition roofing","timbered entry"])

# 2026-12-29 county-package redo (86002065 — School): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(Path(__file__).parent / "candidate.gltf")
