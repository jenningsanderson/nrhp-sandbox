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
 {'gersId':'4081ff50-b426-4b66-8757-dbd49d3d54e5','version':4,
  'outline':[[-112.2566249,48.3046721],[-112.2568056,48.3046755],[-112.2568138,48.3044791],[-112.256632,48.3044758],[-112.2566293,48.3045399],[-112.256601,48.3045394],[-112.2565982,48.3046051],[-112.2566276,48.3046056],[-112.2566249,48.3046721]]},
]
footprints.use(FOOTPRINTS, name='Valier Public School')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/pondera/85000646/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":IR,"materialsNote":"Palette inferred from B&W nomination photos + text materials; no color photo consulted"}}
 if held: meta["held"]=True; meta["heldReason"]=held
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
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

REF="85000646"; AZ=60
IR={"date":"2026-12-27","verdict":"publishable","changes":"Bell tower narrowed/projected with open belfry posts + wide hipped cap (was flat trim band), main hip ridge lowered below cap, basement windows added"}  # independent review tranche 5, reviewer did not sculpt
# Valier School: 2-story + daylight basement sandstone, 3-bay symmetric,
# projecting central bell tower east front, hipped cedar-shingle roof, tower
# stucco w/ metal detailing + gentler hipped cap (1960s), double doors+sidelights,
# tall arched stair window flanked by 2 smaller arched, 3/1 sash 2 per bay/level
# front+rear, 3 per side, side doors N/S, rear concrete boiler addition 20x16ft,
# galvanized fire-escape chute rear. Footprint main 13.4x21.7 + east tower bump.
b=B(REF,wall=(0.58,0.5,0.42),roof=(0.4,0.36,0.31),trim=(0.78,0.72,0.62),accent=(0.45,0.38,0.31))
cx,cy=b.cx,b.cy
main=rect(-4.3,-1.0,13.4,21.7); setpts(b,main)
b.walls(1.6,mat="accent"); b.walls(9.0,1.55,mat="wall")
band(b,1.55,1.85,"trim",off=0.12)  # water course
hip_prism(b,-4.3,-1.0,13.4,21.7,9.0,11.2,over=0.65)  # indep: ridge below belfry cap (photos)
panels(b,1,6,2.2,4.6,w=0.95); panels(b,1,6,5.6,8.2,w=0.95)  # east front bays (e1)
panels(b,3,6,2.2,4.6,w=0.95); panels(b,3,6,5.6,8.2,w=0.95)  # west rear
panels(b,0,3,2.2,4.6,w=0.95,door_at=1); panels(b,0,3,5.6,8.2,w=0.95)
panels(b,2,3,2.2,4.6,w=0.95,door_at=1); panels(b,2,3,5.6,8.2,w=0.95)
# bell tower east center
tow=rect(3.9,-1.35,3.0,5.2); setpts(b,tow)  # indep: narrower, projecting tower
b.walls(9.6,mat="wall"); b.walls(9.6,8.9,mat="trim")
panels(b,1,3,5.2,8.6,w=0.8,arch=True)   # tall arched stair window + flankers
panels(b,1,1,0.05,2.9,w=1.7,doors={0})   # double doors + sidelights
# open belfry: dark openings + corner posts + wide gently-hipped cap (photos)
b.box("accent",3.9,-1.35,9.6,11.3,2.5,4.5)
for dx in (-1.35,1.35):
 for dy in (-2.45,2.45): b.box("trim",3.9+dx,-1.35+dy,9.6,11.35,0.32,0.32)
b.box("trim",3.9,-1.35,11.3,11.55,3.9,6.1)
hip_prism(b,3.9,-1.35,3.9,6.1,11.55,12.8,over=0.45)
# rear boiler addition + fire escape chute (west)
b.box("stone",-12.6,-1.0,0,3.0,3.2,4.9)
for i in range(6): b.box("accent",-11.6,-6.5+i*1.15,6.8-i*0.95,7.15-i*0.95,1.1,1.3)
setpts(b,main); panels(b,1,6,0.35,1.35,w=0.7); panels(b,3,6,0.35,1.35,w=0.7); panels(b,0,3,0.35,1.35,w=0.7); panels(b,2,3,0.35,1.35,w=0.7)  # daylight basement windows
finish(b,9.0,12.8,["Text: 2-story+basement sandstone, 3-bay symmetric, projecting central bell tower, hipped cedar roof, stucco tower w/ metal detail+hipped cap, arched stair window, 3/1 sash, rear boiler addition, fire-escape chute","Photos all elevations: stone massing, tower front, hip roof, rear chute, side windows"],
["Stone coursing/carved lettering simplified; palette sandstone from text/B&W"],
"Footprint main+tower bump matches text; boiler addition extends west beyond polygon as documented")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/4081ff50-b426-4b66-8757-dbd49d3d54e5/model.gltf",
        _here.parent / "models-by-gers/4081ff50-b426-4b66-8757-dbd49d3d54e5.gltf",
        _repo / "public/models/montana/85000646.gltf",
        _here / "model.gltf",
        _here / "85000646.gltf",
        _here / "4081ff50-b426-4b66-8757-dbd49d3d54e5.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 85000646 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 85000646 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
