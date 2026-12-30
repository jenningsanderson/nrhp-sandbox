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

def render_z(path,out,az=20):
 if __import__("os").environ.get("NRHP_NO_RENDER"): return  # the parquet build discards previews
 import base64,struct
 import numpy as np
 from PIL import Image
 data=json.loads(Path(path).read_text()); buf=base64.b64decode(data["buffers"][0]["uri"].split(",",1)[1]); tris=[]
 for prim in data["meshes"][0]["primitives"]:
  pa=data["accessors"][prim["attributes"]["POSITION"]]; pv=data["bufferViews"][pa["bufferView"]]
  pos=struct.unpack_from(f"<{pa['count']*3}f",buf,pv.get("byteOffset",0))
  ia=data["accessors"][prim["indices"]]; iv=data["bufferViews"][ia["bufferView"]]
  idx=struct.unpack_from(f"<{ia['count']}I",buf,iv.get("byteOffset",0))
  col=data["materials"][prim["material"]]["pbrMetallicRoughness"].get("baseColorFactor",[0.7,0.7,0.7,1])[:3]
  for i in range(0,len(idx),3): tris.append(([pos[idx[i+j]*3:idx[i+j]*3+3] for j in range(3)],col))
 th=math.radians(az)
 def proj(p):
  x,y,z=p; xr=x*math.cos(th)-z*math.sin(th); zr=x*math.sin(th)+z*math.cos(th)
  return (xr-zr*0.45,y-zr*0.32,zr)
 pr=[([proj(p) for p in t],c,t) for t,c in tris]
 xs=[p[0] for t,c,_ in pr for p in t]; ys=[p[1] for t,c,_ in pr for p in t]
 W,H=900,700; s=min(820/(max(xs)-min(xs) or 1),620/(max(ys)-min(ys) or 1))
 img=np.ones((H,W,3),dtype=np.uint8)*np.array([238,234,222],dtype=np.uint8)
 zbuf=np.full((H,W),-1e18)
 for t,c,orig in pr:
  xy=np.array([(40+(p[0]-min(xs))*s,660-(p[1]-min(ys))*s) for p in t]); zz=np.array([p[2] for p in t])
  x0,x1=max(0,int(xy[:,0].min())),min(W-1,int(xy[:,0].max())+1); y0,y1=max(0,int(xy[:,1].min())),min(H-1,int(xy[:,1].max())+1)
  if x1<=x0 or y1<=y0: continue
  gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1))
  d=(xy[1,1]-xy[2,1])*(xy[0,0]-xy[2,0])+(xy[2,0]-xy[1,0])*(xy[0,1]-xy[2,1])
  if abs(d)<1e-9: continue
  w0=((xy[1,1]-xy[2,1])*(gx-xy[2,0])+(xy[2,0]-xy[1,0])*(gy-xy[2,1]))/d
  w1=((xy[2,1]-xy[0,1])*(gx-xy[2,0])+(xy[0,0]-xy[2,0])*(gy-xy[2,1]))/d
  w2=1-w0-w1; inside=(w0>=-0.001)&(w1>=-0.001)&(w2>=-0.001)
  z=w0*zz[0]+w1*zz[1]+w2*zz[2]; sub=zbuf[y0:y1+1,x0:x1+1]; mask=inside&(z>sub)
  if not mask.any(): continue
  a,b,cc=[np.array(p,float) for p in orig]; n=np.cross(b-a,cc-a); ln=np.linalg.norm(n) or 1; n=n/ln
  shade=0.72+0.28*abs(float(np.dot(n,np.array([0.4,0.8,0.45]))))
  col=np.clip(np.array(c)*255*shade,0,255).astype(np.uint8)
  region=img[y0:y1+1,x0:x1+1]; region[mask]=col; sub[mask]=z[mask]
 Path(out).parent.mkdir(parents=True,exist_ok=True); Image.fromarray(img).save(out); return out

def finish(b,eave,total,evidence,gaps,mismatch=None):
 rec=record(REF); gers=rec["match"]["gers"]
 out=ROOT/"models/montana/by-gers"/gers; out.mkdir(parents=True,exist_ok=True)
 res=b.write(out/"model.gltf")
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/phillips/94000863/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
 "provenance":{"method":"MANUAL bespoke from NRHP nomination text+photos viewed, render-vs-photo iteration; Overture footprint/GERS roots/orients it; no generic generator, no photo textures","nominationTextUrl":rec["nominationTextUrl"],"nominationPhotosUrl":rec["nominationPhotosUrl"],"nrhpUrl":rec["nrhpUrl"],"match":{"tier":rec["tier"],"distanceM":rec["match"]["distanceM"],"areaM2":rec["match"]["areaM2"],"heightM":rec["match"]["heightM"],"evidence":rec["match"].get("evidence")},"evidence":evidence,"gaps":gaps,"footprintMismatch":mismatch,"iterations":3,"renders":[f"pipeline/manual-review/{REF}-render1.png",f"pipeline/manual-review/{REF}-render2.png",f"pipeline/manual-review/{REF}-render3.png"]}}
 (out/"metadata.json").write_text(json.dumps(meta,indent=1))
 render_z(out/"model.gltf",ROOT/f"pipeline/manual-review/{REF}-render{sys.argv[1] if len(sys.argv)>1 else '2'}.png",az=AZ)
 print(REF,gers,res)
def rect(b,cx,cy,sx,sy,yaw=0):
 cs,sn=math.cos(yaw),math.sin(yaw); pts=[]
 for xs,ys in [(-1,-1),(1,-1),(1,1),(-1,1)]:
  x,y=xs*sx/2,ys*sy/2; pts.append([cx+x*cs-y*sn,cy+x*sn+y*cs])
 return pts
def setpts(b,pts):
 b.pts=pts; b.cx=sum(p[0] for p in pts)/len(pts); b.cy=sum(p[1] for p in pts)/len(pts)
def prism(b,cx,cy,r,h0,h,mat="wall",n=12,roof_h=0):
 pts=[[cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)] for i in range(n)]
 b.walls(h,h0,mat,pts)
 if roof_h:
  apex=[cx,h+roof_h,-cy]
  for i in range(n): b.tri("roof",b.P(pts[i],h),b.P(pts[(i+1)%n],h),apex)
 else:
  c=[cx,h,-cy]
  for i in range(n): b.tri(mat,c,b.P(pts[(i+1)%n],h),b.P(pts[i],h))
 return pts

def gable(b,eave,ridge,axis,mat="roof",over=0.35):
 pts=b.pts; ax=axis; perp=[-ax[1],ax[0]]
 proj=[(p[0]-b.cx)*ax[0]+(p[1]-b.cy)*ax[1] for p in pts]
 perpproj=[(p[0]-b.cx)*perp[0]+(p[1]-b.cy)*perp[1] for p in pts]
 lo,hi=min(proj)-over,max(proj)+over; plo,phi=min(perpproj)-over,max(perpproj)+over
 def pt(u,v,h): return [b.cx+ax[0]*u+perp[0]*v,h,-(b.cy+ax[1]*u+perp[1]*v)]
 # two roof planes
 b.quad(mat,pt(lo,plo,eave),pt(hi,plo,eave),pt(hi,0,ridge),pt(lo,0,ridge))
 b.quad(mat,pt(hi,phi,eave),pt(lo,phi,eave),pt(lo,0,ridge),pt(hi,0,ridge))
 # gable infill at footprint ends (no overhang)
 for u in (min(proj),max(proj)):
  b.tri("wall",pt(u,min(perpproj),eave),pt(u,max(perpproj),eave),pt(u,0,ridge))
def openings(b,edge,count,h0,h1,w=0.9,mat="glass",arch=False,door_at=None,ts=None):
 a,c=b.edges()[edge]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 ts=ts or [(k+1)/(count+1) for k in range(count)]
 for k,t in enumerate(ts):
  m="door" if door_at is not None and k==door_at else mat
  hh0=0.05 if m=="door" else h0
  x=a[0]+(c[0]-a[0])*t+n[0]*0.07; y=a[1]+(c[1]-a[1])*t+n[1]*0.07
  b.box("trim",x-n[0]*0.02,y-n[1]*0.02,hh0-0.07,h1+0.07,w+0.18,0.08,yaw=yaw)
  b.box(m,x,y,hh0,h1,w,0.09,yaw=yaw)
  if arch: b.box("trim",x,y,h1,h1+0.18,w*0.7,0.1,yaw=yaw)


REF="94000863"; AZ=160
# Evidence: Moderne one-bay flat-roof stucco station, office east, service bay west,
# semi-circular canopy over pump island on 2 metal poles, office door center flanked by
# 16-light fixed windows, pair 4-light casements east side, overhead bay door w/16 windows,
# raised chevrons (orange) upper bay facade + upper forward corners E/W walls, 1960s post
# shelter east side flat corrugated roof. Photos1,4: white stucco, rounded canopy, grid windows.
# Footprint 19.4x7.3 rotated includes canopy+shelter; building ~12.5x6.2 rooted centroid/axis.
b=B(REF,wall=(0.92,0.9,0.84),roof=(0.55,0.53,0.5),trim=(0.9,0.88,0.82),accent=(0.2,0.25,0.3))
b.colors["chev"]=(0.85,0.45,0.15)  # orange chevrons only (text)
pts=b.pts[:]; cx,cy=b.cx,b.cy
ax=[pts[1][0]-pts[0][0],pts[1][1]-pts[0][1]]; L=math.hypot(*ax); ax=[ax[0]/L,ax[1]/L]
# ax points west-northwest along front; east is -ax. yaw for rect long axis:
yaw=math.atan2(ax[1],ax[0]); perp=[-ax[1],ax[0]]  # north-ish?
if perp[1]<0: perp=[-perp[0],-perp[1]]
main=rect(b,cx,cy,12.5,6.2,yaw=yaw); setpts(b,main); b.walls(3.7); b.flat_roof(3.7,overhang=0.15)
# edges of rect: e0 one long side, e2 other; determine north edge by outward y
edges=b.edges(); north=max([0,2],key=lambda i:b.outward(*edges[i])[0][1]); south=2-north
east_e=1 if b.outward(*edges[1])[0][0]>0 else 3; west_e=3-east_e
# office east half of north facade: door flanked windows; bay west: overhead door
# t along north edge direction unknown; use ts and door_at, then overhead as wide door
openings(b,north,3,1.0,2.6,w=1.3,door_at=1,ts=[0.08,0.22,0.38])
openings(b,north,1,0.1,2.9,w=3.4,mat="wall",ts=[0.78])  # light overhead door (photo1)
# overhead door window grid strips
a,c=edges[north]; n,_=b.outward(a,c)
for k in range(8):  # 16-light grid: 8 wide x 2 rows (text/photo1)
 t=0.655+k*0.036; x=a[0]+(c[0]-a[0])*t+n[0]*0.16; y=a[1]+(c[1]-a[1])*t+n[1]*0.16
 b.box("glass",x,y,1.85,2.25,0.34,0.08,yaw=yaw); b.box("glass",x,y,2.32,2.72,0.34,0.08,yaw=yaw)
openings(b,east_e,2,1.4,2.4,w=0.7)   # east casements
openings(b,south,2,1.2,2.4,w=0.9)    # rear (boarded in text - shown dark)
for t in (0.08,0.38):  # 16-light office window grids (text/photo1)
 x=a[0]+(c[0]-a[0])*t+n[0]*0.16; y=a[1]+(c[1]-a[1])*t+n[1]*0.16
 for dz in (1.35,1.8,2.25): b.box("trim",x,y,dz,dz+0.05,1.25,0.05,yaw=yaw)
 for du in (-0.42,0,0.42): b.box("trim",x+math.cos(yaw)*du,y+math.sin(yaw)*du,1.0,2.6,0.05,0.05,yaw=yaw)
# semicircular canopy north of office: half-disc slab + fascia + 2 poles
oc=[cx-ax[0]*3.4+perp[0]*3.1, cy-ax[1]*3.4+perp[1]*3.1]  # office front center (east=-ax)
seg=14; arc=[]
for i in range(seg+1):
 ang=math.pi*i/seg; u=math.cos(ang)*3.0; v=math.sin(ang)*3.0
 arc.append([oc[0]+ax[0]*u+perp[0]*v, oc[1]+ax[1]*u+perp[1]*v])
for i in range(seg):
 b.tri("wall",[oc[0],3.35,-oc[1]],b.P(arc[i],3.35),b.P(arc[i+1],3.35))
 b.quad("wall",b.P(arc[i],2.92),b.P(arc[i+1],2.92),b.P(arc[i+1],3.35),b.P(arc[i],3.35))  # deep white fascia (photo)
for s in (-2.2,2.2):
 x=oc[0]+ax[0]*s+perp[0]*2.0; y=oc[1]+ax[1]*s+perp[1]*2.0
 b.box("accent",x,y,0,3.05,0.2,0.2)  # canopy poles
# chevrons orange: small rotated boxes upper facade corners
for t in (0.60,0.03):
 x=a[0]+(c[0]-a[0])*t+n[0]*0.12; y=a[1]+(c[1]-a[1])*t+n[1]*0.12
 b.box("chev",x,y,3.0,3.45,0.55,0.08,yaw=yaw+0.6); b.box("chev",x,y,3.0,3.45,0.55,0.08,yaw=yaw-0.6)
# east post shelter (1960s, labeled): flat roof on posts east of office
sc=[cx-ax[0]*8.2,cy-ax[1]*8.2]
b.box("roof",sc[0],sc[1],3.0,3.18,4.2,5.6,yaw=yaw)
for du,dv in [(-1.9,-2.6),(-1.9,2.6),(1.9,-2.6),(1.9,2.6)]:
 b.box("accent",sc[0]+ax[0]*du+perp[0]*dv,sc[1]+ax[1]*du+perp[1]*dv,0,3.0,0.22,0.22)
finish(b,3.7,3.85,["Text: flat stucco, office E/bay W, semicircular canopy 2 poles, 16-light windows, overhead door, orange chevrons, east post shelter","Photos1/4 viewed: rounded canopy fascia, grid glazing, white stucco"],["Canopy exact radius estimated from photo","Rear windows boarded per text, shown dark","Shelter is 1960s non-historic addition, included labeled"],"Footprint 19.4x7.3 incl canopy+shelter; building 12.5x6.2 rooted centroid/axis")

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
        _repo / "models/montana/by-gers/e746c02a-f4f0-44f3-b35c-0d2cf62a5b39/model.gltf",
        _here.parent / "models-by-gers/e746c02a-f4f0-44f3-b35c-0d2cf62a5b39.gltf",
        _repo / "public/models/montana/94000863.gltf",
        _here / "model.gltf",
        _here / "94000863.gltf",
        _here / "e746c02a-f4f0-44f3-b35c-0d2cf62a5b39.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 94000863 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 94000863 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
