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
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/gallatin/86002957/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":IR,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"],"materialsNote":"Palette inferred from B&W nomination photos + text materials; no color photo consulted"}}
 if held: meta["held"]=True; meta["heldReason"]=held
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res,"held" if held else "")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,doors=None):
 a,c=b.edges()[edge_idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 dset=set(doors) if doors is not None else ({door_at} if door_at is not None else set())
 for k in range(count):
  t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
  m="door" if k in dset else mat; hh0=0.05 if m=="door" else h0
  b.box("trim",x+n[0]*0.05,y+n[1]*0.05,hh0-0.09,h1+0.09,w+0.22,0.14,yaw=yaw)
  b.box(m,x+n[0]*0.10,y+n[1]*0.10,hh0,h1,w,0.14,yaw=yaw)
  if arch:
   b.box("trim",x+n[0]*0.08,y+n[1]*0.08,h1,h1+0.32,w*0.74,0.16,yaw=yaw)
   b.box(m,x+n[0]*0.11,y+n[1]*0.11,h1,h1+0.23,w*0.56,0.16,yaw=yaw)
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 # axis-aligned in local frame, then rotate points by yaw about (cx,cy)
 def R(x,y):
  cs,sn=math.cos(yaw),math.sin(yaw); dx,dy=x-cx,y-cy
  return [cx+dx*cs-dy*sn,cy+dx*sn+dy*cs]
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 def P(x,y,h): p=R(x,y); return [p[0],h,-p[1]]
 if axis=="x":
  b.quad("roof",P(x0-over,y0-over,eave),P(x1+over,y0-over,eave),P(x1+over,cy,ridge),P(x0-over,cy,ridge))
  b.quad("roof",P(x1+over,y1+over,eave),P(x0-over,y1+over,eave),P(x0-over,cy,ridge),P(x1+over,cy,ridge))
  for x in (x0,x1): b.tri(gable_mat,P(x,y0,eave),P(x,y1,eave),P(x,cy,ridge))
 else:
  b.quad("roof",P(x1+over,y0-over,eave),P(x1+over,y1+over,eave),P(cx,y1+over,ridge),P(cx,y0-over,ridge))
  b.quad("roof",P(x0-over,y1+over,eave),P(x0-over,y0-over,eave),P(cx,y0-over,ridge),P(cx,y1+over,ridge))
  for y in (y0,y1): b.tri(gable_mat,P(x0,y,eave),P(x1,y,eave),P(cx,y,ridge))
def hip_prism(b,cx,cy,sx,sy,eave,ridge,yaw=0,over=0.4):
 def R(x,y):
  cs,sn=math.cos(yaw),math.sin(yaw); dx,dy=x-cx,y-cy
  return [cx+dx*cs-dy*sn,cy+dx*sn+dy*cs]
 def P(x,y,h): p=R(x,y); return [p[0],h,-p[1]]
 x0,x1,y0,y1=cx-sx/2-over,cx+sx/2+over,cy-sy/2-over,cy+sy/2+over
 if sx>=sy:
  inset=sy/2; r=[(cx-sx/2+inset,cy),(cx+sx/2-inset,cy)]
  b.quad("roof",P(x0,y0,eave),P(x1,y0,eave),P(r[1][0],r[1][1],ridge),P(r[0][0],r[0][1],ridge))
  b.quad("roof",P(x1,y1,eave),P(x0,y1,eave),P(r[0][0],r[0][1],ridge),P(r[1][0],r[1][1],ridge))
  b.tri("roof",P(x0,y1,eave),P(x0,y0,eave),P(r[0][0],r[0][1],ridge))
  b.tri("roof",P(x1,y0,eave),P(x1,y1,eave),P(r[1][0],r[1][1],ridge))
 else:
  inset=sx/2; r=[(cx,cy-sy/2+inset),(cx,cy+sy/2-inset)]
  b.quad("roof",P(x1,y0,eave),P(x1,y1,eave),P(r[1][0],r[1][1],ridge),P(r[0][0],r[0][1],ridge))
  b.quad("roof",P(x0,y1,eave),P(x0,y0,eave),P(r[0][0],r[0][1],ridge),P(r[1][0],r[1][1],ridge))
  b.tri("roof",P(x0,y0,eave),P(x1,y0,eave),P(r[0][0],r[0][1],ridge))
  b.tri("roof",P(x1,y1,eave),P(x0,y1,eave),P(r[1][0],r[1][1],ridge))
def dormer(b,x,y,yaw,h0=3.4,w=1.15):
 # independent review: gabled cap (was flat slab), width param for wide/shed dormers
 b.box("wall",x,y,h0,h0+1.15,w,1.1,yaw=yaw)
 gable_prism(b,x,y,w+0.25,1.35,h0+1.15,h0+1.55,axis="y",over=0.12,gable_mat="wall",yaw=yaw)
 n=[-math.sin(yaw),math.cos(yaw)]
 b.box("glass",x+n[0]*0.58,y+n[1]*0.58,h0+0.18,h0+0.95,w*0.55,0.1,yaw=yaw)
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step

REF="86002957"; AZ=305  # indep: SW camera, canopy + gable ends
IR={"date":"2026-12-27","verdict":"HELD - footprint mismatch stands","render":"pipeline/manual-review/86002957-render3.png","changes":"Camera to SW viewpoint, gas canopy attached in front of central section on 4 columns (was detached), mansard addition shrunk, wide triple dormers, balcony doors narrowed"}  # independent review tranche 5, reviewer did not sculpt
# Eagle's Store: 1927 west wing 1.5-story unhewn log+shingle, gable end recessed
# entry flanked plate glass+transoms, balcony above under wide bracketed eaves,
# large gable dormers N+S tripled 6/6; 1928 central 2-story steep gable+dormer,
# SW entry; 1929-30 south wing duplicates west; 1961 gas canopy on 4 log columns;
# 1965 NW 1-story mansard addition. Footprint 41m2 4.8x8.5 clearly wrong: HELD,
# sculpt ~30m three-section store at centroid.
b=B(REF,wall=(0.4,0.31,0.22),roof=(0.3,0.26,0.22),trim=(0.72,0.62,0.48),accent=(0.52,0.42,0.3))
cx,cy=b.cx,b.cy
def wing(x,y,sx,sy,eave,ridge,axis):
 r=rect(x,y,sx,sy); setpts(b,r)
 b.walls(0.6,mat="stone"); b.walls(eave,0.55,mat="wall"); logstripes(b,eave,step=0.45)
 gable_prism(b,x,y,sx,sy,eave,ridge,axis=axis,over=0.8,gable_mat="accent")
 return r
west=wing(cx-9.5,cy+2.5,11,9,4.2,7.6,"x")     # gable end west
panels(b,3,3,0.3,3.0,w=1.7,door_at=1)          # west plate glass+entry
panels(b,3,1,4.5,6.2,w=1.1,doors={0})          # balcony doors
b.box("accent",cx-15.6,cy+2.5,4.25,4.5,1.4,4.6) # balcony
panels(b,0,3,0.8,2.9,w=1.2); panels(b,2,3,0.8,2.9,w=1.2)
dormer(b,cx-9.5,cy-0.6,math.pi,h0=4.6,w=2.6); dormer(b,cx-9.5,cy+5.6,0,h0=4.6,w=2.6)  # large tripled dormers
cent=wing(cx+1.5,cy-1.0,12,11,6.4,10.2,"y")    # central 2-story steep gable
panels(b,2,4,0.3,3.2,w=1.6,door_at=1); panels(b,2,3,4.2,6.0,w=1.0)
panels(b,3,3,0.8,3.0,w=1.2); panels(b,1,3,0.8,3.0,w=1.2)
dormer(b,cx+1.5,cy-5.2,math.pi,h0=6.8,w=2.0)
south=wing(cx+10.5,cy-6.5,9,10,4.2,7.6,"y")    # south wing duplicate
panels(b,2,3,0.3,3.0,w=1.6,door_at=1); panels(b,2,1,4.5,6.2,w=1.1,doors={0})
b.box("accent",cx+10.5,cy-12.1,4.25,4.5,4.4,1.4)
# 1965 NW mansard addition + 1961 gas canopy SW front
b.box("accent",cx-14.5,cy+8.5,0,3.0,5.5,4.2); b.box("roof",cx-14.5,cy+8.5,3.0,4.1,6.1,4.8)  # 1965 mansard NW addition, shrunk
# indep: gas canopy directly in front of central section (text/photos), 4 log columns
b.box("trim",cx+1.5,cy-9.8,4.6,5.15,13,6.4)   # gas canopy slab
b.box("accent",cx+1.5,cy-12.95,4.35,5.15,13,0.25)  # canopy fascia
for dx in (-4.0,7.0):
 for dy in (-12.4,-7.4): b.box("accent",cx+dx,cy+dy,0,4.6,0.55,0.55)
finish(b,6.4,10.2,["Text: three log/shingle sections 1927/1928/1929-30, gable-end entries w/ plate glass+transoms, balconies under bracketed eaves, tripled dormers, steep central gable, 1961 gas canopy on log columns, 1965 mansard NW addition","Photos W/NW/S: rustic log store, steep roofs, dormers, canopy island in front, signs"],
["HELD footprint mismatch; overall dims estimated from photos/text (no dims in nomination)","Signage/bracket detail simplified; palette dark log/shingle from text+B&W"],
"MAJOR: footprint 41m2 4.8x8.5m vs three-section store ~30m across in photos; model at estimated true scale at centroid, needs rematch",
held="Footprint clearly wrong vs nomination/photos (41m2 vs three-section store); sculpted at estimated scale, held pending rematch.")

# --- county-package candidate (2026-12-29 redo, 86002957 Eagle's Store): this bespoke
# script's legacy finish writes models/montana/by-gers/99009648-b2cc-4e5e-9a07-56acd1be669d/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/99009648-b2cc-4e5e-9a07-56acd1be669d/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
