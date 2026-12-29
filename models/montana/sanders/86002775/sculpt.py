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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/sanders/86002775/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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

REF="86002775"; AZ=68
IR={"date":"2026-12-27","verdict":"publishable","render":"pipeline/manual-review/86002775-render3.png","changes":"Wide shed dormers with paired windows per photo, screen-porch mullion grid + glazed screen door + porch shed roof/skirt"}  # independent review tranche 5, reviewer did not sculpt
# Norby: foursquare bungalow, hipped wood-shingle roof, flared eaves, N+S dormers,
# east enclosed screen porch hiding door+2 windows, window bays east, concrete
# foundation, interior brick stack. Footprint 16.7x10 axis-aligned, front east e3.
b=B(REF,wall=(0.86,0.83,0.75),roof=(0.42,0.38,0.33),trim=(0.94,0.92,0.86),accent=(0.5,0.42,0.33))
cx,cy=b.cx,b.cy
b.walls(0.65,mat="stone"); b.walls(3.6,0.6,mat="wall")
hip_prism(b,cx,cy,16.7,10.0,3.6,6.4,over=0.7)
# east screen porch: glass box over east 2.6m of footprint
b.box("glass",cx+6.9,cy,0.55,3.15,2.6,9.2)  # dark screen porch (photo)
b.box("trim",cx+6.9,cy,3.15,3.42,2.85,9.5)
for dy in (-4.4,-1.5,1.5,4.4): b.box("trim",cx+8.15,cy+dy,0.5,3.2,0.18,0.18)
b.box("trim",cx+8.25,cy+0.6,0.05,2.35,0.12,0.95)  # glazed screen door (photo: light)
b.box("glass",cx+8.32,cy+0.6,0.9,2.15,0.08,0.62)
b.box("stone",cx+6.9,cy,0,0.55,2.7,9.3)  # porch foundation skirt
for dy in (-4.4,-3.0,-1.5,0.0,1.5,3.0,4.4): b.box("trim",cx+8.28,cy+dy,0.55,3.15,0.14,0.24)  # screen mullions
b.box("trim",cx+8.28,cy,1.75,1.92,0.14,9.2); b.box("trim",cx+8.28,cy,0.55,0.85,0.14,9.2)  # screen rails
panels(b,0,5,0.95,2.75,w=0.85); panels(b,2,5,0.95,2.75,w=0.85)
panels(b,1,3,0.95,2.75,w=0.85,door_at=1)
dormer(b,cx-1.5,cy+3.3,0,h0=4.15,w=2.3); dormer(b,cx-1.5,cy-3.3,math.pi,h0=4.15,w=2.3)  # wide dormers, paired windows (photo)
b.chimney(-2.5,0,h=6.9)
finish(b,3.6,6.9,["Text: foursquare hip-roof bungalow, wood shingles, flared eaves, N+S dormers w/ fixed+cames windows, east enclosed screen porch, east window bays, concrete foundation, brick stack","Photo looking west: full-width screen porch, hip roof, south dormer, light siding"],
["Palette inferred from B&W","Cames/beveled glass simplified; west garage/shed (separate) omitted"],
"Footprint 16.7x10m incl. east porch; main+porch composed within")


# --- county_package candidate ---
# Legacy sculpt.py writes its model to by-gers/ or county models-by-gers/,
# which pipeline.county_package does not reliably locate (it checks
# candidate.gltf first, then public/, then an unkeyed models-by-gers glob
# that can pick another building's model). Copy THIS building's model
# (keyed by its GERS id from README.md) to candidate.gltf so the package
# contains the correct geometry. Quality/held status unchanged.
if __name__ == "__main__":
    import re as _re
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _readme = (_here / "README.md").read_text(errors="ignore") if (_here / "README.md").exists() else ""
    _m = _re.search(r"gers_id:\s*'?([0-9a-f-]{36})", _readme)
    _gers = _m.group(1) if _m else None
    _srcs = []
    if _gers:
        _srcs += [_repo / "models/montana/by-gers" / _gers / "model.gltf",
                  _here.parent / "models-by-gers" / f"{_gers}.gltf"]
    _srcs.append(_repo / f"public/models/montana/{_here.name}.gltf")
    _cand = _here / "candidate.gltf"
    if _cand.exists():
        _cand.unlink()
    for _s in _srcs:
        if _s.exists():
            _cand.write_bytes(_s.read_bytes())
            break
