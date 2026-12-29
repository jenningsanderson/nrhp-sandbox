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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/90001204/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="90001204"; AZ=45
# Evidence: 1929-31 Ray E. Taylor House 'The Castle', 2.5-story Tudor Revival,
# brick covered stucco, decorative stone veneer base/skirting, irregular shape,
# crenelated parapets, rounded flat-roofed SE corner turret, battered 2.5-3 story
# chimney tower east elevation w/ crenellation, steep cross-gabled wood-shingle
# roof, large end-wall parapets, crenelated dormers, east arched wing wall + 7ft
# arched door, Prairie casement windows singly/pairs, attached 2-car garage west
# c.1940 sloping roof behind parapet, stucco. Photos: white stucco, dark steep
# roofs, round turret right (SE), tall chimney tower, garage left (west).
# Footprint 12.8x9.9m; edges e0 north,e1 west,e2 south,e3 east.
b=B(REF,wall=(0.9,0.88,0.83),roof=(0.36,0.32,0.29),trim=(0.75,0.7,0.62),accent=(0.45,0.4,0.35))
b.colors["stone"]=(0.55,0.5,0.45)
cx,cy=b.cx,b.cy
# main block east 2/3 (garage west portion)
main=rect(cx+1.7,cy,9.2,9.5); setpts(b,main)
b.walls(1.0,mat="stone")            # stone skirting
b.walls(5.7,0.95,mat="wall")        # white stucco
gable_prism(b,cx+1.7,cy,9.2,9.5,5.7,8.7,axis="x",over=0.35)    # planar steep main gable E-W
# cross gable over east part (ridge N-S), large end-wall parapets N/S
gable_prism(b,cx+3.6,cy,4.6,9.5,5.7,8.45,axis="y",over=0.3)
for _sy in (-1,1): crenellate(b,cx+3.6,cy+_sy*4.72,4.4,0.3,6.15,mat="wall",step=0.62)  # crenelated end parapets (text/photos)
setpts(b,main)
# windows: east facade arched door + casements; north/south pairs, 2 floors
panels(b,3,3,0.6,2.7,w=1.0,arch=True,door_at=1)  # east arched 7ft door center
panels(b,3,2,3.6,5.2,w=0.9)
panels(b,0,4,1.2,2.7,w=0.85); panels(b,0,4,3.6,5.2,w=0.85)
panels(b,2,4,1.2,2.7,w=0.85); panels(b,2,3,3.6,5.2,w=0.85)
# arched wing wall, east facade S of door (text character-defining feature)
b.box("wall",cx+6.42,cy-2.6,0,2.3,0.22,2.4); b.box("wall",cx+6.42,cy-2.6,2.3,2.62,0.22,1.5)
# dormers on south slope w/ crenellation suggestion
for dx in (-1.5,2.2):
 b.box("wall",cx+dx,cy-3.4,5.9,7.15,1.25,1.3)
 b.box("roof",cx+dx,cy-3.4,7.15,7.4,1.5,1.55)
 b.box("glass",cx+dx,cy-4.08,6.15,7.0,0.75,0.1)
# SE round turret, flat crenelated top - pulled inside footprint envelope
# (was center cx+5.9 r1.65: eastmost cx+7.55, ~1.15m beyond footprint east edge cx+6.4)
prism(b,cx+4.95,cy-3.85,1.45,0,6.3,mat="wall")
prism(b,cx+4.95,cy-3.85,1.5,0,1.0,mat="stone")
for i in range(10):
 ang=2*math.pi*i/10
 b.box("wall",cx+4.95+1.4*math.cos(ang),cy-3.85+1.4*math.sin(ang),6.3,6.75,0.34,0.34)
for ang in (-0.7,0,0.7):  # turret windows SE
 b.box("glass",cx+4.95+1.46*math.sin(ang+0.8),cy-3.85-1.46*math.cos(ang+0.8),2.2,4.6,0.55,0.12)
# east chimney tower: battered base + tall shaft + crenellation, inside footprint
b.box("stone",cx+5.35,cy+1.6,0,2.2,2.0,2.6)
b.box("wall",cx+5.35,cy+1.6,2.2,10.1,1.7,2.15)
crenellate(b,cx+5.35,cy+1.6,1.7,2.15,10.1,mat="wall",step=0.62)
b.box("glass",cx+6.25,cy+1.6,6.4,8.2,0.1,0.8)   # tower window east
# west garage c.1940: stucco, sloping roof behind parapet, 2 bays west
gar=rect(cx-4.85,cy-0.6,3.6,6.8); setpts(b,gar)
b.walls(3.05,mat="wall"); band(b,3.05,3.5,"wall",0.08)
shed(b,cx-4.85,cy-0.6,3.4,6.6,3.45,3.1,1,0)
panels(b,2,2,0.1,2.45,w=1.35,mat="accent",doors={0,1},door_h0=0.1)  # garage doors SOUTH face (south-exposure photo), was west
crenellate(b,cx-4.85,cy-0.6,3.6,6.8,3.5,mat="wall",step=0.62)  # garage parapet crenellation
finish(b,5.7,10.52,
 ["Text: 2.5-story stucco-over-brick, stone base, crenelated parapets, rounded flat-roof SE turret, battered 3-story east chimney tower, steep cross gables, arched east door, Prairie casements, west 2-car garage w/ parapet",
  "Photos viewed: white castle massing, SE round turret, tall crenelated chimney tower, steep dark roofs, low west garage"],
 ["Crenelated dormers simplified","Independent review fixed: planar cross gables, turret/tower pulled inside footprint (protruded ~1.15m), garage doors to south face + parapet crenellation, east wing wall, end parapets, panel openings"],
 "Footprint 12.8x9.9m single polygon; composed main+turret+tower+garage within envelope after independent-review pull-in")

# --- county-package candidate (2026-12-29 redo, 90001204 Taylor, Ray E., House): this bespoke
# script's legacy finish writes models/montana/by-gers/5c31398a-7451-4915-a3b5-13d1d0d79e2b/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/5c31398a-7451-4915-a3b5-13d1d0d79e2b/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
