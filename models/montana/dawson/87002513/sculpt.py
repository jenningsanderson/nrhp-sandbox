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
 {'gersId':'e551b3e8-ad4e-400d-8a94-a032f6847775','version':4,
  'outline':[[-104.714428,47.106239],[-104.714401,47.106274],[-104.714337,47.106251],[-104.71428,47.106325],[-104.714428,47.106378],[-104.714512,47.106269],[-104.714428,47.106239]]},
]
footprints.use(FOOTPRINTS, name='First Methodist Episcopal Church and Parsonage')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,heldReason=None,materials=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":heldReason,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/dawson/87002513/sculpt.py"}},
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
REF="87002513"; AZ=300
# Evidence: 1909 First Methodist Episcopal Glendive, English Gothic polychrome
# brick stretcher, intersecting gable parapeted roofs cedar shingle, 2-story
# bell tower battlements/crenellation buttressed supports, pointed-arch doors/
# windows keystones quoins, arched gable-end stained window 3-tier, concrete
# belt courses, stone-faced concrete base/steps, tower louvers arched, narrow
# side windows stained, 1958 1.5-story flat-roof rear brick educational
# addition. Parsonage 1913 Craftsman stucco flared gable dormer arched porch.
# Photos: brick church west front gable triplet tower south, flat addition,
# separate parsonage. Footprint irregular hexagon 17.6x15.4 area148 only:
# cannot contain church+addition+parsonage. HELD.
b=B(REF,wall=(0.58,0.44,0.36),roof=(0.38,0.34,0.3),trim=(0.8,0.77,0.7),accent=(0.5,0.38,0.3))
cx,cy=b.cx,b.cy; orig=list(b.pts)
b.walls(1.0,mat="stone"); b.walls(5.6,0.95,mat="wall")
band(b,3.1,3.35,"trim",0.1); band(b,5.6,5.95,"trim",0.14)  # belt courses/cornice
# intersecting gables: nave ridge E-W, transept front gable N-S west end
gable_prism(b,cx+1.0,cy,13.5,11.0,5.6,8.8,axis="x",over=0.25,gable_mat="wall")
gable_prism(b,cx-4.8,cy,7.5,11.5,5.6,8.6,axis="y",over=0.25,gable_mat="wall")
# gable parapets + crenellation along front (west) gable base
setpts(b,orig)
# west front arched stained triplet + door
b.box("trim",cx-6.85,cy,1.9,6.3,0.16,2.3); b.box("glass",cx-6.94,cy,2.1,6.05,0.16,1.95)
for dy in (-0.65,0,0.65): b.box("trim",cx-7.02,cy+dy,2.1,6.05,0.1,0.12)
# entry is in tower (below); no separate front door in photo
# narrow side windows N/S
for i in range(2):
 x=cx-0.5+i*2.9
 b.box("trim",x,cy-4.6,2.1,4.85,0.85,0.14); b.box("glass",x,cy-4.68,2.25,4.7,0.65,0.14)
 b.box("glass",x,cy-4.65,0.35,1.5,0.8,0.14)
for i in range(3):
 x=cx-0.5+i*2.9
 b.box("trim",x,cy+5.2,2.1,4.85,0.85,0.14); b.box("glass",x,cy+5.28,2.25,4.7,0.65,0.14)
# SW bell tower battlements, buttresses, louvers
tx,ty=cx-6.8,cy-5.2
b.box("wall",tx,ty,0,10.6,3.6,3.6)
for dx,dy in [(-1.68,-1.68),(1.68,-1.68),(-1.68,1.68)]:
 b.box("accent",tx+dx,ty+dy,0,2.6,0.78,0.78); b.box("accent",tx+dx,ty+dy,2.6,5.2,0.58,0.58); b.box("accent",tx+dx,ty+dy,5.2,7.4,0.42,0.42)
band_pts=rect(tx,ty,3.6,3.6); setpts(b,band_pts); band(b,7.8,8.05,"trim",0.12); band(b,10.6,10.95,"trim",0.16)
crenellate(b,tx,ty,3.6,3.6,10.95,mat="wall",step=0.62)
for off in (-0.42,0.42):
 b.box("door",tx-1.85,ty+off,8.5,10.1,0.14,0.48); b.box("door",tx+off,ty-1.85,8.5,10.1,0.48,0.14)
b.box("door",tx-1.85,ty,0.5,3.1,0.14,1.3)
setpts(b,orig)
finish(b,5.6,11.37,
 ["Text: 1909 English Gothic polychrome brick, intersecting parapeted gables cedar shingle, crenelated bell tower buttresses, pointed arches keystones, belt courses, stone base, tower louvers, 1958 flat rear addition, 1913 Craftsman parsonage",
  "Photos viewed: brick front gable arched triplet, tower with battlements, flat-roof addition, separate stucco parsonage"],
 ["HELD: single irregular 148m2 hexagon cannot represent church+1958 addition+parsonage (2 contributing); church form sculpted within envelope only","Parsonage and educational addition not modeled","Polychrome brick pattern not modeled"],
 "Footprint 17.6x15.4m irregular hexagon area148 far too small/merged for church+addition+parsonage; held pending rematch",
 held=True,heldReason="Single irregular 148m2 footprint cannot contain Gothic church + 1958 addition + Craftsman parsonage (2 contributing buildings); sculpted church only, held pending rematch.",
 materials=["polychrome brick","cedar shingle roof","stone-faced concrete base","concrete belt courses"])

# --- county-package candidate (2026-12-29 redo, 87002513 First Methodist Episcopal Church and Parsonage): this bespoke
# script's legacy finish writes models/montana/by-gers/e551b3e8-ad4e-400d-8a94-a032f6847775/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/e551b3e8-ad4e-400d-8a94-a032f6847775/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
