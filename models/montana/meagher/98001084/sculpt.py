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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/meagher/98001084/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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
REF="98001084"; AZ=150
# Evidence: 1867 Union League Hall, vernacular Greek Revival, 24x74ft, front-gabled
# north entry, concrete basement 1935, wood-shingle moderately pitched gable roof,
# plain fascia/enclosed soffit, 2 corbeled brick ridge chimneys (front+rear) + 3rd
# brick chimney against west wall, wide drop siding, narrow corner boards, north
# symmetrical: 6-over-6 windows flanking paired paneled doors, wide landing+6 steps,
# west 4 windows, east mirror w/ 2 doors at south end, south no openings,
# pedimented gable head trim. Photos: white siding, dark roof, raised entry+stairs
# w/ railings, tall west chimney stack. Footprint 9.0x22.7m (text 7.3x22.6).
b=B(REF,wall=(0.88,0.86,0.8),roof=(0.32,0.29,0.26),trim=(0.92,0.9,0.85),accent=(0.45,0.3,0.24))
b.colors["brick"]=(0.5,0.32,0.26); b.colors["stone"]=(0.6,0.59,0.56)
cx,cy=b.cx,b.cy
b.walls(1.05,mat="stone")           # raised concrete basement
b.walls(4.55,1.0,mat="wall")        # drop siding
gable_prism(b,cx,cy,8.9,22.6,4.55,7.35,axis="y",over=0.35)  # planar front gable north, ridge N-S
# north front (e2): PAIRED doors center (wide panel + center stile) flanked by tall windows
panels(b,2,3,1.7,3.7,w=1.0,arch=True,door_at=1,door_h0=1.05)
b.box("trim",cx,cy+11.42,1.05,3.7,0.10,0.16)  # paired-door center stile
b.box("accent",cx,cy+11.40,4.05,4.35,1.9,0.10)  # sign board above doors (Photo 1), not a gable window
# west (e3) 4 windows; east (e1) mirror: 3 windows + TWO doors at south end (text); south blank
panels(b,3,4,1.7,3.7,w=0.95,arch=True)
panels(b,1,5,1.7,3.7,w=0.95,arch=True,doors={0,1},door_h0=1.05)
# small basement windows W/E (photos)
for _sx in (-1,1):
 for _dy in (-6.0,0.0,6.0): b.box("glass",cx+_sx*4.52,cy+_dy,0.35,0.8,0.10,0.7)
# pedimented head trim suggestion: trim band under eave
band(b,4.35,4.55,"trim",0.07)
# entry landing + steps north
a,c=b.edges()[2]; n,L=b.outward(a,c)
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
b.box("trim",mx+n[0]*0.9,my+n[1]*0.9,0,1.05,2.6,1.8)
for i in range(6):  # six wood steps (text)
 b.box("trim",mx+n[0]*(1.95+i*0.30),my+n[1]*(1.95+i*0.30),0,0.92-i*0.16,2.2,0.34)
for sgn in (-1,1):  # stair railings
 b.box("accent",mx+sgn*1.25+n[0]*1.6,my+n[1]*1.6,0.6,1.7,0.09,2.6)
for _sx in (-1,1):
 for _sy in (-1,1): b.box("trim",cx+_sx*4.45,cy+_sy*11.3,1.0,4.55,0.22,0.22)  # corner boards
# chimneys: 2 ridge + tall west-wall stack
b.box("brick",cx,cy+8.2,6.2,8.15,0.75,0.75)
b.box("brick",cx,cy-8.6,6.2,8.15,0.75,0.75)
b.box("brick",cx-4.72,cy+3.5,0,8.35,0.55,0.55)  # narrow west-wall stack (photos), not a slab
finish(b,4.55,8.35,
 ["Text: 24x74ft front-gabled Greek Revival, drop siding, wood-shingle roof, raised concrete basement, north paired doors flanked by 6-over-6 windows + landing/6 steps, west 4 windows, east mirror w/ south doors, south blank, 2 ridge + 1 west brick chimneys, pedimented trim",
  "Photos viewed: white hall, dark gable roof, raised entry stairs w/ railings, tall west chimney"],
 ["Pedimented window heads simplified to arched trim panels","Amber glazing (1950s) not tinted","Independent review fixed: planar gable, paired north doors + sign board (was single door + invented gable window), east two south doors, six steps, basement windows, narrower west chimney, panel openings"],
 "Footprint 9.0x22.7m vs text 7.3x22.6m: length exact, width ~1.7m over; footprint kept")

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
        _repo / "models/montana/by-gers/30f02362-9f2f-4495-b651-2d3c8e083b8d/model.gltf",
        _here.parent / "models-by-gers/30f02362-9f2f-4495-b651-2d3c8e083b8d.gltf",
        _repo / "public/models/montana/98001084.gltf",
        _here / "model.gltf",
        _here / "98001084.gltf",
        _here / "30f02362-9f2f-4495-b651-2d3c8e083b8d.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 98001084 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 98001084 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
