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
from _batch2_builder import B,record,render,ROOT
def finish(b,eave,total,evidence,gaps,mismatch=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/86000376/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"],"independentReview":"2026-12-24 independent review: nomination cache text read, photo pages + render2 viewed, largest discrepancies fixed, render3 viewed/iterated"}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res)
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=14):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts)
 c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def band(b,h0,h,mat,off=0.09):
 b.walls(h,h0,mat,b._offset(off))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof"):
 # single-slope roof slab over rect, high side toward (dirx,diry)
 pts=rect(cx,cy,sx,sy)
 hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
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

def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,doors=None,door_h0=0.05):
 # Independent review 2026-12-24: box panels replace fan-triangulated
 # face_openings, which rendered as bowties/hidden in render2 painter sort.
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
 # Planar gable roof; builder gable_roof fan read hip/twisted in render2.
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":  # ridge E-W, slopes N/S, gable ends E/W
  b.quad("roof",[x0-over,eave,-(y0-over)],[x1+over,eave,-(y0-over)],[x1+over,ridge,-cy],[x0-over,ridge,-cy])
  b.quad("roof",[x1+over,eave,-(y1+over)],[x0-over,eave,-(y1+over)],[x0-over,ridge,-cy],[x1+over,ridge,-cy])
  for sgn in (-1,1):
   if "both" in ends or ("west" in ends and sgn<0) or ("east" in ends and sgn>0):
    x=cx+sgn*sx/2; b.tri(gable_mat,[x,eave,-y0],[x,eave,-y1],[x,ridge,-cy])
 else:  # ridge N-S, slopes E/W, gable ends N/S
  b.quad("roof",[x1+over,eave,-(y0-over)],[x1+over,eave,-(y1+over)],[cx,ridge,-(y1+over)],[cx,ridge,-(y0-over)])
  b.quad("roof",[x0-over,eave,-(y1+over)],[x0-over,eave,-(y0-over)],[cx,ridge,-(y0-over)],[cx,ridge,-(y1+over)])
  for sgn in (-1,1):
   if "both" in ends or ("south" in ends and sgn<0) or ("north" in ends and sgn>0):
    y=cy+sgn*sy/2; b.tri(gable_mat,[x0,eave,-y],[x1,eave,-y],[cx,ridge,-y])
REF="86000376"; AZ=55  # independent review: front gable porch + side (Photo 1)
# Evidence: 1925 Upper Logging Lake snowshoe cabin, one-story lap-notched log,
# sapling chinking, square-cut crowns, rock alignment foundation, metal-clad gable
# roof extending to porch on posts with tie beam+vertical supports under purlin
# ends, three 4-light windows, cinderblock chimney c.1965. Photo 1: log cabin,
# front porch posts, low-pitch metal gable roof, light chimney near ridge rear,
# small window side wall. Standard snowshoe plan ~15x19ft assumed from type text.
b=B(REF,wall=(0.47,0.36,0.26),roof=(0.55,0.54,0.5),trim=(0.62,0.52,0.4),accent=(0.34,0.26,0.19))
cx,cy=b.cx,b.cy
main=rect(cx-1.1,cy,5.6,4.5); setpts(b,main)
b.walls(0.3,mat="stone")            # rock alignment foundation
b.walls(2.55,0.25,mat="wall"); logstripes(b,2.55)
gable_prism(b,cx-1.1,cy,5.6,4.5,2.55,4.05,axis="x",over=0.4)  # planar low-pitch gable
panels(b,1,2,0.9,1.95,w=0.85,door_at=1)  # east gable door+window
panels(b,0,1,1.15,1.95,w=0.65)            # three 4-light windows total
panels(b,2,1,1.15,1.95,w=0.65)
# porch east: posts, tie beam, center post (text notes added center post), roof ext
px=cx+1.7+2.3
for sy in (-1,1):
 b.box("accent",px,cy+sy*1.95,0,2.55,0.26,0.26)
 b.box("accent",px,cy+sy*0.95,2.55,3.3,0.16,0.16)
b.box("accent",px,cy,2.5,2.72,0.2,4.3)
b.box("accent",px,cy,2.72,4.0,0.18,0.18)
for sy in (-1,1):
 b.quad("roof",[cx+1.65,2.55,-(cy+sy*2.4)],[px+0.3,2.55,-(cy+sy*2.4)],[px+0.3,4.05,-cy],[cx+1.65,4.05,-cy]); b.quad("roof",[px+0.3,2.55,-(cy+sy*2.4)],[cx+1.65,2.55,-(cy+sy*2.4)],[cx+1.65,4.05,-cy],[px+0.3,4.05,-cy])
for sy in (-1,1):  # porch roof underside layer + front fascia (render visibility)
 b.quad("accent",[cx+1.55,2.55-0.14,-(cy+sy*2.45)],[px+0.35,2.55-0.14,-(cy+sy*2.45)],[px+0.35,4.05-0.14,-cy],[cx+1.55,4.05-0.14,-cy])
 b.box("accent",px+0.32,cy+sy*1.22,2.55+0.55,2.55+0.78,0.14,2.7)
# cinderblock chimney near ridge (photo, light block)
b.colors["brick"]=(0.68,0.66,0.62)
b.box("brick",cx-2.2,cy,3.2,4.6,0.55,0.55)
for _h in (3.65,4.05,4.4): b.box("accent",cx-2.2,cy,_h,_h+0.05,0.58,0.58)  # cinderblock coursing
finish(b,2.55,4.6,
 ["Text: lap-notched log, rock foundation, metal gable roof extending to porch on posts w/ tie beam, three 4-light windows, cinderblock chimney c.1965",
  "Photo 1 viewed: log walls, porch posts, low metal gable roof, light chimney at ridge"],
 ["Exact plan dims not in text; standard snowshoe-cabin size from type description","Door position on gable end inferred from type/photo","Independent review fixed: planar gable, panel openings, smaller coursed cinderblock chimney"],
 "Footprint 8.7x7.7m/62m2 vs cabin+porch ~7.9x4.5m: length consistent, width over; composed within footprint envelope")

# --- county-package candidate (2026-12-29 redo, 86000376 Upper Logging Lake Snowshoe Cabin): this bespoke
# script's legacy finish writes models/montana/by-gers/976c4efb-8db9-4211-bae3-a6f146bb83d6/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/976c4efb-8db9-4211-bae3-a6f146bb83d6/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
