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
 {'gersId':'2d119131-b707-42f1-bb55-17910cbc7d52','version':4,
  'outline':[[-108.9095747,45.3927312],[-108.9095784,45.3925844],[-108.9094095,45.3925823],[-108.9094081,45.3926369],[-108.9092756,45.3926352],[-108.9092732,45.3927275],[-108.9095747,45.3927312]]},
]
footprints.use(FOOTPRINTS, name='Fromberg Methodist--Episcopal Church')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,heldReason=None,materials=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":heldReason,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/carbon/92001781/sculpt.py"}},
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
REF="92001781"; AZ=60
# Evidence: 1908 Fromberg Methodist-Episcopal, rectangular church faces east,
# stone foundation clapboard, front-facing steep gable asphalt wide open eaves
# exposed rafters, steeple square tower center front projecting, pair doors
# 5-light transom gable hood, tower to near gable peak, open belfry 4 columns
# battered base, 6-sided spire flared apron, 3 tiers flared shingle panels,
# lancet double-hung windows: 1 either side tower, 4 N and 4 S walls, 2/2 tower
# side walls. 1921 rear (west) large addition ell plan extends south, Craftsman,
# gable wide eaves exposed rafter tails knee braces, 6/6 paired windows, north
# door, shed vestibule ell inset. Photos: white church, tall spire east front,
# lower white addition west/south.
# Footprint L 23.9x16.5: east block 10.4x10.2 (church), west block 13.2x16.2.
b=B(REF,wall=(0.93,0.92,0.89),roof=(0.32,0.3,0.29),trim=(0.85,0.83,0.78),accent=(0.5,0.48,0.45))
cx,cy=b.cx,b.cy; orig=list(b.pts)
b.walls(0.55,mat="stone"); b.walls(4.4,0.5,mat="wall")
# church east block: front gable ridge E-W; addition west lower gable ridge N-S ell
gable_prism(b,cx+6.8,cy+0.8,10.6,10.4,4.4,8.3,axis="x",over=0.5)
gable_prism(b,cx-5.8,cy-1.2,11.0,13.5,3.9,5.4,axis="y",over=0.5)
setpts(b,orig)
# lancet windows church N/S walls (east block), paired 6/6 addition west/south
for i in range(4):  # north lancets
 x=cx+4.6+i*2.0
 b.box("trim",x,cy+8.72,1.2,4.05,0.85,0.14); b.box("glass",x,cy+8.8,1.35,3.9,0.62,0.14)
for x in (cx+7.8,cx+9.7):  # south lancets (west pair covered by vestibule per text)
 b.box("trim",x,cy-1.62,1.2,4.05,0.85,0.14); b.box("glass",x,cy-1.7,1.35,3.9,0.62,0.14)
for i in range(4):
 y=cy-6.5+i*3.4
 b.box("trim",cx-12.32,y,1.2,3.1,0.14,1.5); b.box("glass",cx-12.4,y,1.35,2.95,0.14,1.28)
for i in range(3):
 x=cx-10.5+i*3.6
 b.box("trim",x,cy-7.38,1.2,3.1,1.5,0.14); b.box("glass",x,cy-7.46,1.35,2.95,1.28,0.14)
# east front tower center projecting: doors, hood, lancets either side
tx,ty=cx+11.6,cy+0.8
b.box("wall",tx,ty,0,7.6,2.6,2.6)
b.box("trim",tx,ty,7.35,7.65,3.0,3.0)
b.box("door",tx+1.35,ty-0.55,0,2.7,0.14,0.95); b.box("door",tx+1.35,ty+0.55,0,2.7,0.14,0.95)
b.box("glass",tx+1.35,ty,2.8,3.35,0.14,1.9)
gable_prism(b,tx+1.7,ty,1.1,2.6,3.45,4.15,axis="x",over=0.15)
for s in (-1,1):
 b.box("trim",tx+1.15,ty+s*3.6,1.3,4.1,0.14,0.95); b.box("glass",tx+1.23,ty+s*3.6,1.45,3.95,0.14,0.72)
 b.box("glass",tx,ty+s*1.5,3.4,5.0,0.85,0.12)  # tower side 2/2
# belfry: battered/flared tiers, 4 columns, 6-sided spire flared apron
for i,rr in enumerate([1.85,1.68,1.52]):
 prism(b,tx,ty,rr,7.65+i*0.42,8.07+i*0.42,mat="roof",n=6)
for dx in (-0.95,0.95):
 for dy in (-0.95,0.95): b.box("wall",tx+dx,ty+dy,8.9,10.35,0.34,0.34)
prism(b,tx,ty,1.52,10.35,10.8,mat="roof",n=6)  # flared apron
# hex spire manual cone 10.8->14.6
pts=[[tx+1.18*math.cos(2*math.pi*i/6),ty+1.18*math.sin(2*math.pi*i/6)] for i in range(6)]
for i in range(6): b.tri("roof",b.P(pts[i],10.8),b.P(pts[(i+1)%6],10.8),[tx,15.4,-ty])
b.box("trim",tx,ty,15.2,15.8,0.12,0.12)
finish(b,4.4,15.8,
 ["Text: 1908 gable-front church east, steep asphalt gable open eaves, center front square tower pair doors transom hood, open belfry 4 columns battered base 3 flared tiers 6-sided spire, lancets 1/side tower 4 N/S, 1921 west ell addition Craftsman paired 6/6",
  "Photos viewed: white church tall spire east front, lower addition west, lancet side windows"],
 ["Footprint west addition block larger than text ell proportions; composed church east/addition west within L envelope","Exposed rafters/knee braces simplified to eave overhang"],
 "Footprint 23.9x16.5m L-shape consistent with church+rear ell addition",
 materials=["clapboard/weatherboard","asphalt shingle roof","stone foundation"])

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/"models/montana/by-gers"/record(REF)["match"]["gers"]/"model.gltf", _Path(__file__).resolve().parent / 'candidate.gltf')
