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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/gallatin/11000541/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="11000541"; AZ=35  # independent review: east screened porch + south gable
# Evidence: c.1919 cabin 39x34ft, 1.5-story frame, wide lap siding 9in reveal,
# steep asphalt gable roof extending over gable ends (N/S), 2-over-2 window each
# gable, west shed-roof bedroom wing off high on west slope, east+north wrap-around
# screened porch 1931-32 (slab railing w/ lap siding, log posts/rafters, shed roof,
# screen doors N+E), SE 1973 shed addition, N bath shed addition, concrete block
# foundation. Photos (in Text PDF; Photos PDF not digitized - placeholder image):
# steep roof dominates, screened porch east, dark weathered siding, stovepipes.
# Complex w/ outhouse+boathouse: matched cabin only. Footprint 11.2x12.0m.
b=B(REF,wall=(0.42,0.33,0.25),roof=(0.38,0.35,0.32),trim=(0.7,0.64,0.55),accent=(0.3,0.24,0.18))
cx,cy=b.cx,b.cy
b.colors["glass"]=(0.24,0.26,0.24)  # dark screen, not blue glass (photos)
# main block: ridge N-S, gable ends N/S
main=rect(cx-0.4,cy,6.2,11.4); setpts(b,main)
b.walls(0.35,mat="stone")
b.walls(2.9,0.3,mat="wall")
gable_prism(b,cx-0.4,cy,6.2,11.4,2.9,6.1,axis="y",over=0.45)  # planar steep gable, ridge N-S, overhangs gable ends
panels(b,0,2,1.0,2.2,w=0.8)   # south end windows (large+small, text)
panels(b,0,1,3.6,4.7,w=0.7)   # south gable 2-over-2
panels(b,2,1,1.0,2.2,w=0.8)   # north exposed 6-over-6
panels(b,2,1,3.6,4.7,w=0.7)   # north gable window
# west shed bedroom wing
west=rect(cx-4.35,cy,2.6,8.5); setpts(b,west)
b.walls(2.5,mat="wall"); shed(b,cx-4.35,cy,2.9,8.8,4.3,2.7,1,0)
panels(b,3,2,1.0,2.0,w=0.8)
panels(b,0,1,1.0,2.0,w=0.7); panels(b,2,1,1.0,2.0,w=0.7)
# east screened porch (N portion): siding railing lower, dark screen upper, log posts, shed roof
porch=rect(cx+3.85,cy+1.75,2.3,7.1); setpts(b,porch)
b.walls(1.2,mat="wall"); b.walls(2.45,1.2,mat="glass")
shed(b,cx+3.85,cy+0.6,2.7,10.6,3.15,2.55,-1,0)  # continuous shed roof over porch + SE addition
# SE 1973 addition: SOLID lap siding completing east wall (text), not screen
se=rect(cx+3.85,cy-3.75,2.3,3.1); setpts(b,se); b.walls(2.45,mat="wall")
panels(b,1,1,1.0,2.0,w=0.8)  # SE addition 1x1 slider east
setpts(b,porch)
for dy in (-4.6,-2.3,0,2.3,4.6):
 b.box("accent",cx+4.95,cy+0.6+dy,0,2.55,0.18,0.18)
panels(b,1,3,0.9,2.1,w=0.85,door_at=1)  # east screen door
# propped-open plywood porch shutters on poles (distinctive in east photo)
for _dy in (-1.2,1.4,4.0):
 b.quad("accent",[cx+5.0,2.45,-(cy+_dy-1.0)],[cx+5.0,2.45,-(cy+_dy+1.0)],[cx+6.05,2.05,-(cy+_dy+1.0)],[cx+6.05,2.05,-(cy+_dy-1.0)])
 b.box("accent",cx+6.0,cy+_dy,0,2.05,0.09,0.09)
# north porch wrap strip
np=rect(cx+1.8,cy+5.15,6.4,1.7); setpts(b,np)
b.walls(1.05,mat="wall"); b.walls(2.45,1.05,mat="glass")
shed(b,cx+1.8,cy+5.15,6.7,2.0,3.0,2.55,0,-1)
for _dy in (-4.6,-2.3,0,2.3,4.6): b.box("accent",cx+5.02,cy+0.6+_dy,1.2,2.45,0.1,0.1)  # screen mullions
# stovepipes (photos)
b.box("accent",cx-0.4,cy+2.5,5.2,6.7,0.2,0.2)
b.box("accent",cx-0.4,cy-3.0,5.2,6.6,0.2,0.2)
finish(b,2.9,6.7,
 ["Text: 39x34ft 1.5-story, wide lap siding, steep asphalt gable over N/S gable ends w/ 2-over-2 windows, west shed bedroom wing, E+N screened wrap porch w/ log posts+shed roof, concrete block foundation",
  "Photos in Text PDF viewed (Photos PDF is placeholder/not digitized): steep roof dominates, screened east porch, dark siding, stovepipes"],
 ["Photos PDF not digitized (placeholder); photos in Text PDF viewed, cited as substitute location","Complex: outhouse+boathouse not modeled","Independent review fixed: planar steep gable, dark screen (was blue glass band), solid SE 1973 addition (was screened), propped plywood shutters, panel openings"],
 "Footprint 11.2x12.0m vs text 10.4x11.9m: good agreement")

# --- county-package candidate (2026-12-29 redo, 11000541 Lonesomehurst Cabin): this bespoke
# script's legacy finish writes models/montana/by-gers/53fc9d47-32c9-4b97-9a47-7e7f76239215/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/53fc9d47-32c9-4b97-9a47-7e7f76239215/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
