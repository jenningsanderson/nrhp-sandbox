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
 {'gersId':'43a3955f-4fee-4e96-b976-1cddea287c7b','version':4,
  'outline':[[-115.3437568,47.5934919],[-115.3437325,47.593488],[-115.3437107,47.5935488],[-115.3438186,47.5935664],[-115.343848,47.5934844],[-115.3439429,47.5934998],[-115.3439729,47.5934161],[-115.3438222,47.5933915],[-115.3438112,47.5934223],[-115.3437833,47.5934178],[-115.3437568,47.5934919]]},
]
footprints.use(FOOTPRINTS, name="Weber's Store")
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/sanders/86002763/sculpt.py"}},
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

REF="86002763"; AZ=145  # indep: NE camera, north storefront + east side
IR={"date":"2026-12-27","verdict":"publishable","changes":"Rebuilt massing: 2-story NE main block with fitted flat roof + lower gabled SW addition wing + separate cold-air shed (was full-height merged polygon under oversized rotated roof box); camera to NE storefront viewpoint"}  # independent review tranche 5, reviewer did not sculpt
# Weber's Store: 2-story rectangular brick painted tan, flat composition roof,
# north front 4 display windows+recessed glass entry, 3 sash above, east 4 sash
# above/2 fixed below, south 1-story siding addition gabled roof+loading dock,
# fleur-de-lys fretwork band below roof, brick stack east; separate brick
# cold-air well shed hip metal roof (contributing #2). Front north e2/e4.
b=B(REF,wall=(0.76,0.68,0.55),roof=(0.4,0.37,0.33),trim=(0.88,0.84,0.76),accent=(0.55,0.46,0.36))
cx,cy=b.cx,b.cy
# indep: merged polygon split into 2-story NE main block + lower SW addition
# wing (split inferred from polygon notch, labelled); fitted flat roof.
main=[[7.8,8.2],[-0.3,10.2],[-2.5,1.1],[4.3,1.9],[6.1,1.5]]
setpts(b,main)
b.walls(0.6,mat="stone"); b.walls(6.9,0.55,mat="wall")
band(b,6.35,6.75,"accent",off=0.14)      # fretwork band below roof
b.flat_roof(6.9,overhang=0.12)
panels(b,0,3,4.1,6.0,w=0.9)              # north upper 3 sash (photo)
panels(b,0,4,0.35,3.1,w=1.35,door_at=2)  # display windows+recessed entry
panels(b,4,4,4.1,6.0,w=0.85); panels(b,4,2,1.0,2.9,w=1.0)  # east 4+2 (text)
panels(b,1,5,4.1,6.0,w=0.8); panels(b,1,2,0.4,2.9,w=0.95,door_at=0) # west 5 upper
panels(b,2,3,4.1,6.0,w=0.85)             # south upper above addition
wing=[[-2.5,1.1],[-9.7,2.8],[-11.9,-6.4],[-0.6,-9.2],[0.2,-5.8],[2.3,-6.3],[4.3,1.9]]
setpts(b,wing)
b.walls(0.5,mat="stone"); b.walls(3.2,0.45,mat="wall")  # siding addition
gable_prism(b,-5.0,-3.0,9.5,6.5,3.2,4.7,axis="x",over=0.35,gable_mat="wall",yaw=math.radians(42))
panels(b,2,2,0.4,2.7,w=1.1,door_at=0)    # addition south doors
a,c=b.edges()[2]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.box("accent",(a[0]+c[0])/2+n[0]*1.1,(a[1]+c[1])/2+n[1]*1.1,0,0.9,4.5,1.8,yaw=yaw) # loading dock
# cold-air well shed: brick, hip metal roof, SE of store within envelope
sx,sy=cx+7.5,cy-8.5  # cold-air shed behind/SE, separate (photo 3)
b.box("accent",sx,sy,0,2.7,4.6,4.2,yaw=math.radians(48))
hip_prism(b,sx,sy,4.6,4.2,2.7,4.3,yaw=math.radians(48),over=0.35)
b.box("brick",cx+6.8,cy+2.5,5.5,8.0,0.7,0.7)  # east brick stack
finish(b,6.9,8.0,["Text: 2-story tan-painted brick, flat roof, north display windows+recessed entry, 3 sash above, east 4+2, south 1-story gabled siding addition+dock, fretwork band, east stack; brick cold-air well hip metal roof","Photos: north/east corner 2-story block, 3 upper windows, storefront; cold storage shed hip roof behind"],
["Footprint polygon merges store+addition; indep review split main/wing at polygon notch (inferred); cold-air shed sited SE as documented, exact spot inferred","Fleur-de-lys fretwork as plain band; palette tan from text"],
"Polygon 197m2 complex merges main+addition; split at notch inferred, outer walls follow polygon; shed adjacent SE")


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
