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
 {'gersId':'aea4c56e-8041-4e2d-add9-a6ad57fc9344','version':4,
  'outline':[[-114.2101266,48.1113618],[-114.209939,48.1113583],[-114.2099282,48.111616],[-114.210211,48.1116213],[-114.2102178,48.1114585],[-114.2101226,48.1114567],[-114.2101266,48.1113618]]},
]
footprints.use(FOOTPRINTS, name='Porter Ranch Barn')
# Helpers copied/adapted from pipeline/manual/90001204.py pattern (finish/panels/
# rect/prism/band/logstripes) + local-frame helpers so sub-blocks root in the
# actual rotated Overture footprint. Bespoke body below from nomination text+photos.
def finish(b,eave,total,evidence,gaps,mismatch=None,held=False,held_reason=None,label=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"held":held,"heldReason":held_reason,
 "nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "match":rec["match"],
 "materials":{"text":rec["nominationTextUrl"],"photos":rec["nominationPhotosUrl"],"asset":rec["nrhpUrl"],"cache":[f"conflation/batch2/cache/{REF}-Text.pdf",f"conflation/batch2/cache/{REF}-Photos.pdf"],"label":label},
 "bestModel":{"kind":"manual","manualNeeded":False},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","held":held,"heldReason":held_reason,"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/flathead/99000458/sculpt.py"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text read + photo pages viewed (pdftoppm), render-vs-photo iteration x3 incl. independent review; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","label":label,"nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"held":held,"heldReason":held_reason,"iterations":3,"independentReview":globals().get("INDEP","")}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 print(REF,gers,res,"held" if held else "")
def rect(cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def band(b,h0,h,mat,off=0.09): b.walls(h,h0,mat,b._offset(off))
def logstripes(b,eave,mat="accent",step=0.42):
 h=step
 while h<eave-0.1:
  b.walls(h+0.07,h,mat,b._offset(0.035)); h+=step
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
# local frame: u along longest footprint edge (east-ish), v = left perp (north-ish)
def frame(b):
 es=b.edges(); a,c=max(es,key=lambda e:math.hypot(e[1][0]-e[0][0],e[1][1]-e[0][1]))
 u=[c[0]-a[0],c[1]-a[1]]; L=math.hypot(*u); u=[u[0]/L,u[1]/L]
 if u[0]<0: u=[-u[0],-u[1]]
 return u,[-u[1],u[0]]
def LP(b,u,v,x,y): return [b.cx0+u[0]*x+v[0]*y, b.cy0+u[1]*x+v[1]*y]
def lrect(b,u,v,cx,cy,sx,sy): return [LP(b,u,v,cx+dx*sx/2,cy+dy*sy/2) for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def lbox(b,u,v,mat,cx,cy,h0,h,sx,sy):
 pts=lrect(b,u,v,cx,cy,sx,sy); b.walls(h,h0,mat,pts)
 c=LP(b,u,v,cx,cy)
 for i in range(4): b.tri(mat,[c[0],h,-c[1]],b.P(pts[(i+1)%4],h),b.P(pts[i],h))
 return pts
def lgable(b,u,v,cx,cy,sx,sy,eave,ridge,axis="x",over=0.35,gable_mat="wall"):
 # axis x: ridge along local x, gable ends at +-x; axis y: ridge along local y
 def Q(mat,pts3): b.quad(mat,*[[LP(b,u,v,x,y)[0],h,-LP(b,u,v,x,y)[1]] for x,y,h in pts3])
 def T(mat,pts3): b.tri(mat,*[[LP(b,u,v,x,y)[0],h,-LP(b,u,v,x,y)[1]] for x,y,h in pts3])
 x0,x1,y0,y1=cx-sx/2,cx+sx/2,cy-sy/2,cy+sy/2
 if axis=="x":
  Q("roof",[(x0-over,y0-over,eave),(x1+over,y0-over,eave),(x1+over,cy,ridge),(x0-over,cy,ridge)])
  Q("roof",[(x1+over,y1+over,eave),(x0-over,y1+over,eave),(x0-over,cy,ridge),(x1+over,cy,ridge)])
  T(gable_mat,[(x0,y0,eave),(x0,y1,eave),(x0,cy,ridge)]); T(gable_mat,[(x1,y1,eave),(x1,y0,eave),(x1,cy,ridge)])
 else:
  Q("roof",[(x1+over,y0-over,eave),(x1+over,y1+over,eave),(cx,y1+over,ridge),(cx,y0-over,ridge)])
  Q("roof",[(x0-over,y1+over,eave),(x0-over,y0-over,eave),(cx,y0-over,ridge),(cx,y1+over,ridge)])
  T(gable_mat,[(x0,y0,eave),(x1,y0,eave),(cx,y0,ridge)]); T(gable_mat,[(x1,y1,eave),(x0,y1,eave),(cx,y1,ridge)])
def dims_local(b,u,v):
 xs=[(p[0]-b.cx0)*u[0]+(p[1]-b.cy0)*u[1] for p in b.pts]; ys=[(p[0]-b.cx0)*v[0]+(p[1]-b.cy0)*v[1] for p in b.pts]
 return max(xs)-min(xs),max(ys)-min(ys)

REF="99000458"; AZ=35
INDEP='E shed was flat low slab and peak/cupolas too low vs S photo and ~40ft hay door; sloped corrugated shed roof from gambrel break to E eave, raised gambrel/cupolas, added S peak hay door.'  # independent review tranche 3, reviewer did not sculpt
# 1908 gambrel barn 95x65ft, 2-story wood frame, horizontal tongue-groove,
# faded red, cedar shingle gambrel + corrugated-steel shed roof E face, stone
# foundation, 2 large cupolas, center drive through width, 15 small 4-pane +
# 12 slit windows. Photo S face: gambrel gable, hay opening, shed lean-to R.
# Footprint L 525m2 ~29x21m matches 95x65ft.
b=B(REF,wall=(0.55,0.30,0.24),roof=(0.42,0.36,0.30),trim=(0.80,0.75,0.66),accent=(0.40,0.22,0.18))
b.cx0,b.cy0=b.cx,b.cy; u,v=frame(b); LX,LY=dims_local(b,u,v)
b.walls(0.7,mat="stone"); b.walls(5.4,0.6,mat="wall"); logstripes(b,5.4,step=0.55)
# gambrel roof: profile across local y, ridge along local x (long axis)
def gambrel(cx,cy,sx,sy,eave,mid,ridge):
 prof=[(-0.5,eave),(-0.36,mid),(-0.14,ridge),(0.14,ridge),(0.36,mid),(0.5,eave)]
 for (f0,h0),(f1,h1) in zip(prof,prof[1:]):
  pts=[LP(b,u,v,cx-sx/2-0.35,cy+f0*sy),LP(b,u,v,cx+sx/2+0.35,cy+f0*sy),LP(b,u,v,cx+sx/2+0.35,cy+f1*sy),LP(b,u,v,cx-sx/2-0.35,cy+f1*sy)]
  b.quad("roof",[pts[0][0],h0,-pts[0][1]],[pts[1][0],h0,-pts[1][1]],[pts[2][0],h1,-pts[2][1]],[pts[3][0],h1,-pts[3][1]])
 for sgn in (-1,1):  # gambrel gable infill, fan
  cen=LP(b,u,v,cx+sgn*sx/2,cy)
  for (f0,h0),(f1,h1) in zip(prof,prof[1:]):
   p0=LP(b,u,v,cx+sgn*sx/2,cy+f0*sy); p1=LP(b,u,v,cx+sgn*sx/2,cy+f1*sy)
   b.tri("wall",[cen[0],eave,-cen[1]],[p0[0],h0,-p0[1]],[p1[0],h1,-p1[1]])
gambrel(-1.5,0,LX-4.5,LY-3.6,5.4,9.0,11.6)  # INDEP: raised to ~40ft peak hay door
# E shed lean-to roof (corrugated steel, accent) over L-footprint east strip
b.colors["steel"]=(0.45,0.47,0.48)
_sx0,_sx1=-1.5-(LX-4.5)/2,-1.5+(LX-4.5)/2; _yt=-0.36*(LY-3.6)
b.quad("steel",*[ [LP(b,u,v,x,y)[0],h,-LP(b,u,v,x,y)[1]] for x,y,h in [(_sx0,_yt,9.0),(_sx1,_yt,9.0),(_sx1,-LY/2-0.35,4.25),(_sx0,-LY/2-0.35,4.25)]])  # INDEP: sloped corrugated E shed roof
for dx in (-LX/4,LX/4):  # two cupolas on ridge
 lbox(b,u,v,"trim",dx-1.0,0,11.35,13.0,2.4,2.4); lbox(b,u,v,"roof",dx-1.0,0,13.0,13.75,3.0,3.0)
lbox(b,u,v,"accent",-1.5-(LX-4.5)/2-0.12,0,8.7,11.25,0.28,1.9)  # INDEP: S peak hay door
for _dy in (-2.4,2.4): lbox(b,u,v,"glass",-1.5-(LX-4.5)/2-0.12,_dy,1.15,2.0,0.28,0.8)
panels(b,1,7,1.4,2.5,w=0.75); panels(b,1,7,3.9,4.9,w=0.65)      # E small+slit windows
panels(b,3,5,1.4,2.5,w=0.75,door_at=2); panels(b,3,5,3.9,4.9,w=0.65)  # W doors/windows
panels(b,2,4,1.4,2.5,w=0.75,door_at=1)                          # N end
finish(b,5.4,13.75,["Text: 95x65ft 2-story gambrel+shed barn, horizontal wood siding faded red, stone foundation, cedar shingle gambrel, corrugated shed E, 2 large cupolas, center drive","Photos viewed: S gambrel face w/ hay opening + E shed lean-to, 2 cupolas in setting view, interiors"],
["Cupola louver detail simplified","Window counts approximated from text (15 small + 12 slit)"],
"Footprint 525m2 L-shape consistent w/ 95x65ft (574m2 gross); shed strip = E lean-to")

# --- county-package candidate (2026-12-29 redo, 99000458 Porter Ranch Barn): this bespoke
# script's legacy finish writes models/montana/by-gers/aea4c56e-8041-4e2d-add9-a6ad57fc9344/model.gltf; copy that exact model to
# candidate.gltf beside sculpt.py so pipeline.county_package packages THIS
# building, not a first-sorted county models-by-gers file. Geometry unchanged.
import shutil as _shutil_pkg
_shutil_pkg.copyfile(_REPO / 'models/montana/by-gers/aea4c56e-8041-4e2d-add9-a6ad57fc9344/model.gltf',
                     _Path(__file__).resolve().parent / 'candidate.gltf')
