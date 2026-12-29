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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/86003688/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="86003688"; AZ=140
# Evidence: 1945 Heaven's Peak lookout, stone+wood. Rough-coursed stone foundation
# raised one story, steps to lookout+vestibule/storage in foundation; foundation
# larger than frame/glass cab, solid stone parapet rail around walkway; flat roof
# anchored to stone corners; Z-braced wooden shutters over double-pane windows.
# Photo 1: dark wood cab inset on stone base, wide flat overhanging roof, anchor
# cables at corners, small 4-light window, stone parapet. Footprint 4.1x4.4m.
b=B(REF,wall=(0.42,0.34,0.26),roof=(0.25,0.23,0.2),trim=(0.55,0.48,0.4),accent=(0.3,0.26,0.22))
b.colors["stone"]=(0.52,0.5,0.46)
cx,cy=b.cx,b.cy
b.walls(1.55,mat="stone")
for _h in (0.4,0.8,1.2): b.walls(_h+0.06,_h,"accent",b._offset(0.03))                    # raised stone foundation
band(b,1.55,2.0,"stone",0.06)                # stone parapet rail around walkway
# walkway slab inside parapet
b.box("stone",cx,cy,1.5,1.62,3.9,4.2)
# inset frame/glass cab
cab=rect(cx,cy,3.1,3.3); setpts(b,cab)
b.walls(3.48,1.55,mat="wall")                # dark wood cab; Photo 1 shows Z-braced shutters CLOSED over windows, not a glass band
# shutter panels with rails/stiles on all faces (text: Z-braced shutters over double-pane windows)
for _e in range(4):
 a,c=b.edges()[_e]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 for _t in (0.28,0.72):
  _x,_y=a[0]+(c[0]-a[0])*_t,a[1]+(c[1]-a[1])*_t
  b.box("accent",_x+n[0]*0.06,_y+n[1]*0.06,2.2,3.3,1.05,0.10,yaw=yaw)
  b.box("trim",_x+n[0]*0.12,_y+n[1]*0.12,2.2,2.34,1.05,0.06,yaw=yaw)
  b.box("trim",_x+n[0]*0.12,_y+n[1]*0.12,3.16,3.3,1.05,0.06,yaw=yaw)
# small 4-light window, south face center (Photo 1), with cross mullion
b.box("glass",cx,cy-1.72,2.45,3.05,0.55,0.10); b.box("trim",cx,cy-1.78,2.45,3.05,0.07,0.05); b.box("trim",cx,cy-1.78,2.72,2.79,0.55,0.05)
panels(b,0,1,1.6,2.15,w=0.7,door_at=0,door_h0=1.58)  # cab door south, from walkway level
# wide flat roof anchored to corners, strong overhang (photo)
b.colors["glass"]=(0.2,0.26,0.3)
b.box("roof",cx,cy,3.48,3.62,4.7,5.0)  # thin wide flat roof (Photo 1)
# corner anchor cables: diagonal strips roof corner -> stone parapet corner (text+Photo 1)
for sx in (-1,1):
 for sy in (-1,1):
  b.quad("accent",[cx+sx*2.3,3.55,-(cy+sy*2.45)],[cx+sx*2.38,3.55,-(cy+sy*2.45)],[cx+sx*2.0,2.0,-(cy+sy*2.15)],[cx+sx*1.92,2.0,-(cy+sy*2.15)])
# steps up south side
for i in range(3):
 b.box("stone",cx-1.2,cy-2.45-i*0.32,0,0.5+i*0.5,1.0,0.34)
finish(b,3.48,3.62,
 ["Text: rough-coursed stone foundation raised one story, foundation larger than frame/glass cab, solid stone parapet walkway rail, flat roof anchored to stone corners, Z-braced shutters over double-pane windows",
  "Photo 1 viewed: dark inset cab, glazed band, wide flat overhang roof, corner anchor cables, stone parapet base on summit"],
 ["Shutter Z-braces simplified to railed shutter panels; shutters modeled closed as in Photo 1","Steps placement inferred (text: steps to lookout/vestibule)","Independent review fixed: full glass band replaced by shuttered dark wood cab + small 4-light window, thinner roof, diagonal anchor cables"],
 None)

# --- county-package candidate (2026-12-29 redo, 86003688 Heaven's Peak Fire Lookout): this bespoke
# script's legacy finish writes models/montana/by-gers/583221d5-78f5-4024-9bf0-72e45c6f2c7a/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/583221d5-78f5-4024-9bf0-72e45c6f2c7a/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
