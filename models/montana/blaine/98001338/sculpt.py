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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/blaine/98001338/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="98001338"; AZ=50
# Evidence: 1913 homestead shack 14.5ft square woodframe, gable roof (metal standing
# seam 1994, orig silver-painted shingles), clapboard+corner boards, imitation-brick
# asphalt siding in gable ends, 1-over-1 window E/W/S walls, stone foundation,
# 4ft-square shed vestibule (summer kitchen, door east side), north lean-to shed
# (door east, 4-light window, 2 windows north wall). Complex: outhouse/storage/well
# NOT modeled (matched building only). Photos: looking west gable end+lean-to right,
# looking north slope+vestibule; weathered grey-brown siding, bright metal roof.
# Footprint 5.3(EW)x7.7(NS): main square south, lean-to north strip, vestibule SE.
b=B(REF,wall=(0.58,0.5,0.42),roof=(0.72,0.73,0.74),trim=(0.85,0.82,0.75),accent=(0.45,0.3,0.24))
cx,cy=b.cx,b.cy
main=rect(cx,cy-1.35,4.5,4.5); setpts(b,main)
b.walls(0.35,mat="stone")           # dry-laid stone foundation
b.walls(2.75,0.3,mat="wall")        # clapboard
gable_prism(b,cx,cy-1.35,4.5,4.5,2.75,4.55,axis="x",over=0.35,gable_mat="accent")  # planar ridge E-W, imitation-brick gable ends E/W
b.box("glass",cx+2.28,cy-1.35,3.35,3.85,0.10,0.5)  # small east gable window (Photo house looking west)
for _sx in (-1,1):
 for _sy in (-1,1): b.box("trim",cx+_sx*2.25,cy-1.35+_sy*2.25,0.3,2.75,0.18,0.18)  # corner boards (text)
# windows E/W/S (edges of main rect: e0 south,e1 east,e2 north,e3 west)
panels(b,0,1,1.0,2.3,w=0.75)
panels(b,1,1,1.0,2.3,w=0.75)
panels(b,3,1,1.0,2.3,w=0.75)
# north lean-to storage shed
lean=rect(cx,cy+2.05,4.5,2.3); setpts(b,lean)
b.walls(2.15,mat="wall"); shed(b,cx,cy+2.05,4.8,2.6,2.75,2.15,0,-1)
panels(b,2,2,1.0,2.0,w=0.7)          # north wall 2 windows
panels(b,1,2,0.9,1.9,w=0.65,doors={0}) # east: door S + 4-light window N of it (text)
# SE vestibule 4ft square, shed roof, door east
ves=rect(cx+1.55,cy-3.35,1.35,1.35); setpts(b,ves)
b.walls(2.2,mat="wall"); shed(b,cx+1.55,cy-3.35,1.6,1.6,2.55,2.2,0,1)
panels(b,1,1,0.9,2.0,w=0.8,door_at=0)
finish(b,2.75,4.55,
 ["Text: 14.5ft square, gable metal roof, clapboard, imitation-brick gable ends, windows E/W/S, stone foundation, 4ft shed vestibule, north lean-to with 2 north windows",
  "Photos viewed: house looking west (gable+lean-to) and north (slope+vestibule), bright standing-seam roof, weathered siding"],
 ["Complex of 3 contributing buildings+well: only matched shack modeled","Siding color weathered grey-brown from B&W photo, inferred","Independent review fixed: planar gable (was hip-like fan), panel openings, east gable window, corner boards, lean-to door+4-light window"],
 "Footprint 5.3x7.7m vs 4.4m square shack: consistent with shack+lean-to+vestibule envelope; composed within footprint")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/"models/montana/by-gers"/record(REF)["match"]["gers"]/"model.gltf", _Path(__file__).resolve().parent / 'candidate.gltf')
