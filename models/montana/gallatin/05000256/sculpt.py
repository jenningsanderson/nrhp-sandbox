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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/gallatin/05000256/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="05000256"; AZ=125  # independent review: east facade + north elevation (Photos 1-2)
# Evidence (text+photos viewed): 1911, 25x76ft, 2-story masonry, corner Main/Cedar.
# East facade 25ft: rusticated sandstone lower, central door between 2 large plate-glass
# windows, all semicircular arches same width, 6 pilasters on 40in podium; brick upper
# (light ochre, dark purple-brown trim) 3 windows segmental arches+keystones, 3 belt
# courses, 2 galvanized cornices (lower brown, upper dentiled). North: brick, 7 lower
# fenestrations (5 win+2 doors) semicircular arches, upper tall windows (photo ~7).
# Photo 3/4: flat roof, tall chimney at west/rear, plain brick west wall 2 upper windows.
# Edges: e0 north long, e1 west, e2 south (party), e3 east facade.
b=B(REF,wall=(0.72,0.58,0.42),roof=(0.3,0.29,0.27),trim=(0.35,0.24,0.2),accent=(0.45,0.36,0.28))
b.colors["stone"]=(0.66,0.62,0.55)
_orig=list(b.pts)
_east=rect(2.15,b.cy,20.3,8.3); setpts(b,_east); b.walls(3.5,mat="wall"); b.walls(7.1,3.5,mat="wall")
_west=rect(-13.2,b.cy,10.4,8.3); setpts(b,_west); b.walls(3.5,mat="wall"); b.walls(6.35,3.5,mat="wall")  # west wall/roofline ~3ft lower (text)
setpts(b,_orig)  # lower brick N/S/W (text: north entirely brick)
b.box("stone",12.28,b.cy,0,3.5,0.20,8.3)  # rusticated sandstone ONLY east facade
band(b,3.5,3.78,"trim",0.14)        # lower cornice (brown)
b.box("accent",2.0,b.cy+4.25,6.85,7.18,22.0,0.22); b.box("accent",12.35,b.cy,6.85,7.18,0.22,8.6)  # upper cornice E + N east portion only (stops >half, text)
b.box("accent",-13.5,b.cy+4.25,6.05,6.35,9.5,0.22)  # stepped-down west cornice/roofline (1925 earthquake, ~3ft lower west)
band(b,5.55,5.72,"trim",0.05)       # belt course below upper arches
band(b,4.35,4.52,"trim",0.05)       # belt course below upper windows
b.box("roof",2.0,b.cy,7.05,7.25,22.2,8.6); b.box("roof",-13.5,b.cy,6.25,6.45,9.7,8.6)  # stepped flat roof, west lower
# east facade: 3 arched lower (door center), 3 tall upper
panels(b,3,3,0.65,2.6,w=1.5,arch=True,door_at=1)
panels(b,3,3,4.55,6.15,w=1.05,arch=True)
# pilasters on podium, east facade
a,c=b.edges()[3]; n,L=b.outward(a,c)
for t in (0.04,0.13,0.38,0.62,0.87,0.96):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.14; y=a[1]+(c[1]-a[1])*t+n[1]*0.14
 b.box("stone",x,y,0,3.5,0.26,0.26)
# north elevation: 7 arched lower (doors middle k3 + west end k6; e0 runs E->W), 7 upper
panels(b,0,7,0.8,2.5,w=1.1,arch=True,doors={3,6})
panels(b,0,7,4.55,6.15,w=1.0,arch=True)
# south = party wall to 1912 block: BLANK (sealed interior door only, text) - no invented windows
# west rear: 2 irregular upper casements, 1 lower window + small barred window S
panels(b,1,2,4.55,5.9,w=0.95,arch=True)
panels(b,1,2,0.8,2.3,w=0.85,arch=True)
# 2ft concrete-covered chimney attached to west wall near north end, ground to ~3ft above (lowered) west roofline (text+Photos 2-3)
b.box("stone",-18.15,b.cy+2.7,0,8.3,0.68,0.68)
finish(b,7.1,8.3,
 ["Text: 25x76ft 2-story; sandstone lower/brick upper east facade, 3 arched lower openings door center, 6 pilasters, 3 upper segmental-arch windows, belt courses, 2 cornices; north 7 arched lower (5 win 2 doors)",
  "Photos 1-4 viewed: symmetrical east facade, north arched row + tall upper windows, flat roof, tall west chimney, plain brick rear"],
 ["South elevation party wall to 1912 block, modeled blank","Dentils/keystones simplified to cornice/belt bands","Independent review fixed: stone lower only on east facade (north is brick), north west-end door added, invented south windows removed, stepped-down west roofline/cornice, attached narrow west chimney, panel openings"],
 "Footprint 30.7x8.3m vs text 23.2x7.6m: width matches 25ft facade; excess is E-W length, NOT the 1912 south half (that would widen N-S) - likely rear extension/merged polygon, flagged; footprint kept, bay rhythm per text/photo")

# --- county-package candidate (2026-12-29 redo, 05000256 Three Valleys State Bank): this bespoke
# script's legacy finish writes models/montana/by-gers/cd74df4f-b1a5-4027-beff-220ea6376b55/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/cd74df4f-b1a5-4027-beff-220ea6376b55/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
