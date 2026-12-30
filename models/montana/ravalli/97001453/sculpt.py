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
 {'gersId':'35500a27-9ca1-486b-af12-dfa9eb9d7b2c','version':2,
  'outline':[[-114.114454,46.31601],[-114.114518,46.31601],[-114.114518,46.316028],[-114.114642,46.316028],[-114.114642,46.315921],[-114.114454,46.315921],[-114.114454,46.31601]]},
]
footprints.use(FOOTPRINTS, name='Methodist Episcopal Church South')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,heldReason=None,materials=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":heldReason,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/ravalli/97001453/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"materials":materials or [],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"independentReview":{"reviewer":"independent tranche 2, did not sculpt","iteration":3,"gaps":gaps}}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 print(REF,gers,res,"held" if held else "publishable")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=16,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts); c=[cx,h,-cy]
 for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts
def cone(b,cx,cy,r,h,mat="roof",n=24,ry=None):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+(ry or r)*math.sin(2*math.pi*i/n)] for i in range(n)]
 apex=[cx,h,-cy]
 for i in range(n): b.tri(mat,b.P(pts[i],0),b.P(pts[(i+1)%n],0),apex)
 return pts
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def shed(b,cx,cy,sx,sy,h_hi,h_lo,dirx,diry,mat="roof",yaw=0):
 pts=rect(cx,cy,sx,sy,yaw); hs=[h_hi if (p[0]-cx)*dirx+(p[1]-cy)*diry>0 else h_lo for p in pts]
 b.quad(mat,b.P(pts[0],hs[0]),b.P(pts[1],hs[1]),b.P(pts[2],hs[2]),b.P(pts[3],hs[3]))
 for i in range(4):
  a,c=pts[i],pts[(i+1)%4]; b.quad(mat,b.P(a,hs[i]-0.18),b.P(c,hs[(i+1)%4]-0.18),b.P(c,hs[(i+1)%4]),b.P(a,hs[i]))
def panels(b,edge_idx,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,doors=None,door_h0=0.05):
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
def gable_prism(b,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall",yaw=0):
 # planar gable in local frame, optionally yaw-rotated about (cx,cy)
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  b.quad("roof",R(x0-over,y0-over,eave),R(x1+over,y0-over,eave),R(x1+over,cy,ridge),R(x0-over,cy,ridge))
  b.quad("roof",R(x1+over,y1+over,eave),R(x0-over,y1+over,eave),R(x0-over,cy,ridge),R(x1+over,cy,ridge))
  for sgn in (-1,1):
   x=cx+sgn*sx/2; b.tri(gable_mat,R(x,y0,eave),R(x,y1,eave),R(x,cy,ridge))
 else:
  b.quad("roof",R(x1+over,y0-over,eave),R(x1+over,y1+over,eave),R(cx,y1+over,ridge),R(cx,y0-over,ridge))
  b.quad("roof",R(x0-over,y1+over,eave),R(x0-over,y0-over,eave),R(cx,y0-over,ridge),R(cx,y1+over,ridge))
  for sgn in (-1,1):
   y=cy+sgn*sy/2; b.tri(gable_mat,R(x0,y,eave),R(x1,y,eave),R(cx,y,ridge))
def hip_prism(b,cx,cy,sx,sy,eave,ridge,over=0.4,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw)
 def R(x,y,h): return [cx+(x-cx)*cs-(y-cy)*sn,h,-(cy+(x-cx)*sn+(y-cy)*cs)]
 x0,x1,y0,y1=cx-sx/2-over,cx+sx/2+over,cy-sy/2-over,cy+sy/2+over
 rl=max(0.6,(sx-sy)/2) if sx>=sy else 0
 if sx>=sy:
  r1,r2=R(cx-rl,cy,ridge),R(cx+rl,cy,ridge)
  b.quad("roof",R(x0,y0,eave),R(x1,y0,eave),r2,r1); b.quad("roof",R(x1,y1,eave),R(x0,y1,eave),r1,r2)
  b.tri("roof",R(x0,y1,eave),R(x0,y0,eave),r1); b.tri("roof",R(x1,y0,eave),R(x1,y1,eave),r2)
 else:
  rl=max(0.6,(sy-sx)/2); r1,r2=R(cx,cy-rl,ridge),R(cx,cy+rl,ridge)
  b.quad("roof",R(x1,y0,eave),R(x1,y1,eave),r2,r1); b.quad("roof",R(x0,y1,eave),R(x0,y0,eave),r1,r2)
  b.tri("roof",R(x0,y0,eave),R(x1,y0,eave),r1); b.tri("roof",R(x1,y1,eave),R(x0,y1,eave),r2)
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
REF="97001453"; AZ=140
# Evidence: 1894 Late Victorian Gothic Revival, wood frame T-plan, side-gable
# moderately pitched wood-shingle roof, clapboard + cut shingles gable ends,
# tall narrow pointed windows, gable triplet w/ square lights in arch, stained
# glass purple/gold, side entry tower: square, tall octagonal spire+finial,
# shingle broaches, belfry square openings diagonal braces+balustrade, rosette
# windows E+S tower, gothic door south tower wall, sign panel east tower.
# 1927-30 rear (west) 1-story fellowship hall, gentle roof, wider clapboard,
# Craftsman sash. Photos: white church, dark roof/spire, triplet gables N/S,
# tower SE, low hall west.
# Footprint 14.5x11.8 L: main rect + NE strip. Edges e0..e5.
b=B(REF,wall=(0.93,0.92,0.89),roof=(0.3,0.28,0.27),trim=(0.85,0.83,0.78),accent=(0.45,0.4,0.55))
b.colors["stained"]=(0.5,0.42,0.6)
cx,cy=b.cx,b.cy
orig=list(b.pts)
b.walls(0.5,mat="stone"); b.walls(4.3,0.45,mat="wall")
# fellowship hall west low block roof (west 5m), nave+transept east
gable_prism(b,cx-6.2,cy-2.7,5.2,9.6,3.6,5.3,axis="x",over=0.3)
gable_prism(b,cx+1.6,cy-2.7,11.5,9.6,4.3,7.4,axis="x",over=0.35)   # nave ridge E-W
gable_prism(b,cx+2.2,cy-2.3,6.4,9.8,4.3,7.2,axis="y",over=0.35)   # transept gables N/S triplet
setpts(b,orig)
# pointed windows: south edge e4 (long), north e2/e0, hall west e3
for wx in (cx-4.9,cx+5.3):
 b.box("trim",wx,cy-7.3,1.15,4.0,0.95,0.14); b.box("stained",wx,cy-7.38,1.3,3.85,0.72,0.14)
panels(b,2,3,1.2,3.9,w=0.85,mat="stained",arch=True)
panels(b,3,2,1.2,2.9,w=0.95)
# SE tower: square to 8.2, belfry, octagonal spire to 13.2, finial
tx,ty=cx+4.9,cy-5.5
b.box("wall",tx,ty,0,8.2,2.75,2.75)
b.box("trim",tx,ty,7.9,8.25,3.05,3.05)
for dx,dy,w,s in [(0,-1.42,0.85,0.12),(1.42,0,0.12,0.85),(0,1.42,0.85,0.12),(-1.42,0,0.12,0.85)]:
 b.box("door",tx+dx,ty+dy,6.7,7.7,w,s)  # belfry openings
prism(b,tx,ty,1.6,8.2,8.7,mat="roof",n=8)  # broach flare
spts=[[tx+1.28*math.cos(2*math.pi*i/8),ty+1.28*math.sin(2*math.pi*i/8)] for i in range(8)]
for i in range(8): b.tri("roof",b.P(spts[i],8.7),b.P(spts[(i+1)%8],8.7),[tx,14.3,-ty])
b.box("trim",tx,ty,14.15,14.75,0.13,0.13); prism(b,tx,ty,0.22,14.55,14.8,mat="trim",n=8)
# tower door south + rosettes S/E + sign panel east
b.box("trim",tx,ty-1.42,0,2.9,1.35,0.14); b.box("door",tx,ty-1.5,0,2.7,1.05,0.14)
b.box("stained",tx,ty-1.46,4.6,5.5,0.9,0.12); b.box("stained",tx+1.46,ty,4.6,5.5,0.12,0.9)
b.box("accent",tx+1.46,ty,1.2,2.6,0.12,1.0)
# triplet emphasis on south transept gable face
for dx in (-1.15,0,1.15):
 b.box("trim",cx+2.2+dx,cy-7.3,1.1,4.35,0.95,0.14); b.box("stained",cx+2.2+dx,cy-7.38,1.25,4.2,0.72,0.14)
finish(b,4.3,14.8,
 ["Text: 1894 Gothic Revival T-plan clapboard, side gable wood shingle, pointed stained windows, gable triplets, square tower octagonal spire+finial broaches belfry, rosettes, south tower door, west fellowship hall 1927-30",
  "Photos viewed: white church dark spire/roof, N/S triplet gables, SE tower, low west hall"],
 ["Broach prism simplified","Cut-shingle gable texture not modeled","Hall/nave roof junction approximate within L footprint"],
 "Footprint 14.5x11.8m L-shape consistent with T-plan+hall+tower envelope",
 materials=["clapboard","wood shingle roof/spire","stone foundation","stained glass"])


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
