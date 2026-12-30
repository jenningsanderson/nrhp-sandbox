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
 {'gersId':'5e7688f6-6879-496d-b19e-785986c09f72','version':4,
  'outline':[[-107.3641275,45.3163139],[-107.3646605,45.3162329],[-107.3645596,45.3159049],[-107.3640164,45.3159875],[-107.3640363,45.3160524],[-107.3644668,45.3159869],[-107.3644835,45.316041],[-107.3640621,45.316105],[-107.3640884,45.3161906],[-107.3645277,45.3161239],[-107.3645374,45.3161554],[-107.3640992,45.316222],[-107.3641275,45.3163139]]},
]
footprints.use(FOOTPRINTS, name="Pease's, George, Second Store")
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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","held":held,"heldReason":held_reason,"applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/big_horn/87001278/sculpt.py"}},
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

REF="87001278"; AZ=35
INDEP='HELD retained. False front was full-width tall slab vs c1908/1986 photos; narrowed upper false-front panel over full-width band and added porch posts.'  # independent review tranche 3, reviewer did not sculpt
# HELD: footprint 1259m2 merged zigzag (~43x37m) vs single-story milled-
# lumber false-front store: E false front horizontal planking, central door
# + 2 windows boarded, S false-front addition projecting E, N shed addition,
# orig. covered porch E (c1908 photo TRADER). Sculpt store at E portion of
# polygon only; remainder is other buildings -> held pending rematch.
b=B(REF,wall=(0.62,0.54,0.44),roof=(0.40,0.36,0.31),trim=(0.78,0.72,0.62),accent=(0.48,0.42,0.34))
b.cx0,b.cy0=b.cx,b.cy; u,v=frame(b); LX,LY=dims_local(b,u,v)
# store block at east (+x local) end, ~15x9m within merged polygon
main=lrect(b,u,v,LX/2-8.5,2.0,15.0,9.0); setpts(b,main); b.walls(3.6,mat="wall"); logstripes(b,3.6,step=0.45)
lgable(b,u,v,LX/2-8.5,2.0,15.0,9.0,3.6,5.4,axis="x",over=0.3)
lbox(b,u,v,"wall",LX/2-0.9,2.0,3.6,4.7,0.45,9.4)  # INDEP: full-width false-front band
lbox(b,u,v,"wall",LX/2-0.9,2.0,4.7,6.3,0.45,6.2)  # narrower upper false-front panel (photos)
lbox(b,u,v,"trim",LX/2-0.9,2.0,6.3,6.55,0.6,6.6)  # cap/sign board
south=lrect(b,u,v,LX/2-6.0,-5.6,11.0,5.6); setpts(b,south); b.walls(3.3,mat="wall")
lbox(b,u,v,"wall",LX/2-0.55,-5.6,0,4.7,0.45,6.0)        # S addition false front, projects E
lgable(b,u,v,LX/2-6.0,-5.6,11.0,5.6,3.3,4.6,axis="x",over=0.25)
lbox(b,u,v,"accent",LX/2-9.5,8.6,0,2.7,9.0,3.6)         # N shed addition
lbox(b,u,v,"roof",LX/2-9.5,8.6,2.7,3.05,9.6,4.1)
setpts(b,main); panels(b,1,3,0.7,2.7,w=1.25,mat="accent",door_at=1)  # boarded door+2 windows E
b.porch(1,width_frac=0.95,h=3.0,depth=2.2)  # historic covered porch E
for _dy in (-2.2,2.0,6.2): lbox(b,u,v,"trim",LX/2+1.05,_dy,0,2.8,0.2,0.2)  # porch posts
setpts(b,south); panels(b,1,1,0.2,2.6,w=1.2,mat="accent",doors={0})
finish(b,3.6,6.55,["Text: single-story milled-lumber false-front store E, central door+2 boarded windows, S false-front addition projecting E, N shed addition, orig covered porch","Photos viewed: 1986 weathered false-front store; c1908 TRADER store w/ porch"],
["HELD: merged footprint; store sculpted at E portion, rest of polygon left empty","Porch restored from c1908 photo (gone by 1986)"],
"Footprint 1259m2 merged zigzag ~43x37m vs single-story store: clearly merged/wrong, held pending rematch",
held=True,held_reason="Footprint 1259m2 merged zigzag polygon vs single-story false-front store in nomination; model sculpted at east portion but held from manifest/map pending rematch.")

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(ROOT/"models/montana/by-gers"/record(REF)["match"]["gers"]/"model.gltf", _Path(__file__).resolve().parent / 'candidate.gltf')
