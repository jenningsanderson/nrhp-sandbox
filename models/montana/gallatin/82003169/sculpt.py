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
 {'gersId':'2d2447d3-1a3e-441b-b62e-93fe905d99b4','version':4,
  'outline':[[-111.5527272,45.8932215],[-111.5527277,45.8933055],[-111.5525775,45.8933059],[-111.5525779,45.8933739],[-111.5530326,45.8933726],[-111.5530322,45.8933054],[-111.5529262,45.8933057],[-111.552926,45.8932732],[-111.5530038,45.8932729],[-111.5530032,45.8931833],[-111.5529201,45.8931836],[-111.5529203,45.8932209],[-111.5527272,45.8932215]]},
]
footprints.use(FOOTPRINTS, name='Ruby Theatre')
def finish(b,eave,total,evidence,gaps,mismatch=None,held=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/gallatin/82003169/sculpt.py"}},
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

REF="82003169"; AZ=287  # indep: W-WSW camera, front facade photo viewpoint
IR={"date":"2026-12-27","verdict":"publishable","changes":"Camera to west front viewpoint, central marquee box + full-width canopy per photo, upper facade 11 narrow arched openings (3 triple units + small windows) instead of 7 wide, raised name panel"}  # independent review tranche 5, reviewer did not sculpt
# Ruby Theatre: concrete, red brick front, 2-story front block + 1-story
# auditorium rear w/ gable roof on trusses, flat roof front, metal canopy full
# front, 3 large triple windows in semicircular buff brick arches + small flat-
# lintel windows between, pressed-metal cornice w/ raised RUBY THEATRE panel,
# buff stringer course, retail flanking lobby entry. Front west (Main St).
# Footprint L: front block west, auditorium strip north-east, SE block lower.
b=B(REF,wall=(0.52,0.3,0.24),roof=(0.38,0.35,0.32),trim=(0.82,0.72,0.55),accent=(0.62,0.6,0.58))
cx,cy=b.cx,b.cy
# front block
front=rect(-8.6,0.6,10.4,21.0); setpts(b,front)
b.walls(8.2,mat="wall"); band(b,3.95,4.35,"trim",off=0.12); band(b,7.75,8.2,"trim",off=0.16)
b.flat_roof(8.2,overhang=0.1)
# auditorium north-east strip, gable ridge E-W
aud=rect(8.7,7.4,25.4,7.6); setpts(b,aud)
b.walls(6.4,mat="wall"); gable_prism(b,8.7,7.4,25.4,7.6,6.4,9.0,axis="x",over=0.3)
# south-east lower block
se=rect(2.3,-1.0,15.0,9.4); setpts(b,se)
b.walls(5.6,mat="wall"); b.box("roof",2.3,-1.0,5.55,5.75,15.2,9.6)
setpts(b,front)
panels(b,3,11,4.7,7.15,w=0.62,arch=True)  # indep: 3 triple arched units + small flat-lintel windows between/flanking
panels(b,3,5,0.25,3.55,w=1.9,doors={2})   # storefronts+lobby doors
# marquee/canopy full front + sign panel above cornice center
b.box("roof",-14.9,0.6,3.35,3.55,2.1,20.5)      # metal canopy full front
b.box("trim",-15.0,0.6,3.55,4.95,2.3,7.6)       # central marquee box (photo)
b.box("accent",-16.2,0.6,3.75,4.75,0.18,7.0)    # marquee face
b.box("trim",-13.9,0.6,8.2,9.5,0.5,5.6)         # RUBY THEATRE panel above cornice
b.box("accent",-14.25,0.6,8.45,9.25,0.18,4.8)
panels(b,0,4,1.0,3.2,w=0.95); panels(b,2,5,4.7,7.0,w=0.9)
finish(b,8.2,9.5,["Text: red-brick front, 2-story front+1-story gabled auditorium rear, flat front roof, full metal canopy, 3 triple windows in buff semicircular arches, small flat-lintel windows, pressed-metal cornice+raised name panel, buff stringer, retail flanking lobby","Photo front: marquee canopy, arched triple windows, name panel above cornice, storefronts"],
["Footprint L-shape interpreted as front block+auditorium strip+SE block; interior trusses not modeled","Lettering not modeled, panel only; palette red/buff brick from text"],
"L-shaped 468m2 polygon; composed sub-blocks fill envelope, sub-block split inferred")

# --- county-package candidate (2026-12-29 redo, 82003169 Ruby Theatre): this bespoke
# script's legacy finish writes models/montana/by-gers/2d2447d3-1a3e-441b-b62e-93fe905d99b4/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/2d2447d3-1a3e-441b-b62e-93fe905d99b4/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
