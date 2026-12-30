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
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/ravalli/87001259/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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


REF="87001259"; AZ=320
# Evidence: eclectic 2-story Mansard frame, L-shaped, corner boards/window panels, straight
# Mansard w/enclosed soffit paired brackets, dentil cornice under exaggerated curb, gable
# dormers cutting eave w/cresting, large porch spans ell (turned posts/brackets/fretwork),
# porch balustrade + porch-roof balcony, Mansardic porch roof extends as roof skirt between
# stories w/scalloped shingling, cedar clapboard white/cream trim, 1/1 windows, plate-glass
# cottage window south front, doors. Photos west+south: dormers, skirt, porch/balcony, cottage win.
# Footprint L 13.4x14.9 used as-is.
b=B(REF,wall=(0.93,0.91,0.85),roof=(0.25,0.23,0.22),trim=(0.88,0.82,0.68),accent=(0.2,0.26,0.32))
b.walls(6.1)
# mansard: eave ring offset out -> top ring scaled to centroid, flat cap + curb
def ring(scale,off=0):
 return [[b.cx+(p[0]-b.cx)*scale+(p[0]-b.cx)/(math.hypot(p[0]-b.cx,p[1]-b.cy) or 1)*off,
          b.cy+(p[1]-b.cy)*scale+(p[1]-b.cy)/(math.hypot(p[0]-b.cx,p[1]-b.cy) or 1)*off] for p in b.pts]
eave=ring(1.0,0.35); top=ring(0.58,0)
for i in range(len(eave)):
 a,c=eave[i],eave[(i+1)%len(eave)]; a2,c2=top[i],top[(i+1)%len(top)]
 b.quad("roof",b.P(a,6.1),b.P(c,6.1),b.P(c2,8.7),b.P(a2,8.7))
cen=[b.cx,8.7,-b.cy]
for i in range(len(top)): b.tri("roof",cen,b.P(top[(i+1)%len(top)],8.7),b.P(top[i],8.7))
b.walls(6.35,6.1,"trim",eave)  # dentil/cornice band approx
# openings: e2 south front, e1 west, e3 east, e0 north
openings(b,2,3,3.9,5.5,w=0.95); openings(b,2,1,0.9,2.7,w=1.9,ts=[0.72])  # cottage window
openings(b,2,1,0.05,2.5,w=0.95,mat="door",ts=[0.3])
openings(b,1,3,3.9,5.5,w=0.95); openings(b,1,3,0.9,2.6,w=0.95,door_at=1)
openings(b,3,2,3.9,5.5,w=0.95); openings(b,3,2,0.9,2.6,w=0.95)
openings(b,0,2,3.9,5.5,w=0.95); openings(b,0,2,0.9,2.6,w=0.95)
# roof skirt between stories south+west: sloped slabs
for e in (2,1):
 a,c=b.edges()[e]; n,L=b.outward(a,c)
 p1=[a[0]+n[0]*0.05,a[1]+n[1]*0.05]; p2=[c[0]+n[0]*0.05,c[1]+n[1]*0.05]
 p3=[c[0]+n[0]*0.75,c[1]+n[1]*0.75]; p4=[a[0]+n[0]*0.75,a[1]+n[1]*0.75]
 b.quad("roof",b.P(p1,3.55),b.P(p2,3.55),b.P(p3,3.05),b.P(p4,3.05))
# porch west (ell) + balcony railing above
b.porch(1,width_frac=0.9,h=3.0,depth=1.9)
a,c=b.edges()[1]; n,L=b.outward(a,c)
for t in (0.1,0.3,0.5,0.7,0.9):
 x=a[0]+(c[0]-a[0])*t+n[0]*1.8; y=a[1]+(c[1]-a[1])*t+n[1]*1.8
 b.box("trim",x,y,0,2.8,0.26,0.26); b.box("trim",x,y,3.0,3.85,0.12,0.12)
b.box("trim",a[0]+(c[0]-a[0])*0.5+n[0]*1.8,a[1]+(c[1]-a[1])*0.5+n[1]*1.8,3.8,3.9,L*0.85,0.08,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
# dormers south (2, photo) + west (2): boxes cutting eave + gable caps + windows
for e,ts in [(2,[0.3,0.72]),(1,[0.32,0.68])]:
 a,c=b.edges()[e]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
 for t in ts:
  x=a[0]+(c[0]-a[0])*t-n[0]*0.35; y=a[1]+(c[1]-a[1])*t-n[1]*0.35
  b.box("wall",x,y,6.0,7.7,1.15,1.15,yaw=yaw)
  orig=b.pts[:]; setpts(b,rect(b,x,y,1.5,1.5,yaw=yaw)); gable(b,7.7,8.3,n,over=0.1); setpts(b,orig)  # gable dormer cap (text/photo)
  b.box("glass",x+n[0]*0.62,y+n[1]*0.62,6.35,7.45,0.7,0.1,yaw=yaw)
# south porch segment over ell (photo4: porch+balcony left/west part of south facade,
# cottage window east exposed); connects around SW corner to west porch
a,c=b.edges()[2]; n,L=b.outward(a,c)
p1=[a[0]+(c[0]-a[0])*0.02,a[1]+(c[1]-a[1])*0.02]; p2=[a[0]+(c[0]-a[0])*0.44,a[1]+(c[1]-a[1])*0.44]
p3=[p2[0]+n[0]*1.9,p2[1]+n[1]*1.9]; p4=[p1[0]+n[0]*1.9,p1[1]+n[1]*1.9]
b.quad("roof",b.P(p1,3.05),b.P(p2,3.05),b.P(p3,2.8),b.P(p4,2.8))
b.quad("stone",b.P(p1,0.12),b.P(p2,0.12),b.P(p3,0.12),b.P(p4,0.12))
for t in (0.04,0.14,0.24,0.34,0.43):
 x=a[0]+(c[0]-a[0])*t+n[0]*1.82; y=a[1]+(c[1]-a[1])*t+n[1]*1.82
 b.box("trim",x,y,0,2.8,0.24,0.24); b.box("trim",x,y,3.0,3.85,0.11,0.11)  # posts + balcony balusters
mx=(p3[0]+p4[0])/2; my=(p3[1]+p4[1])/2
b.box("trim",mx,my,3.82,3.92,L*0.42,0.08,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # balcony rail
b.box("trim",mx,my,0.82,0.92,L*0.42,0.08,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))  # porch rail
b.chimney(2.0,0,h=9.3)
finish(b,6.1,9.3,["Text: L 2st Mansard white/cream, dormers cutting eave, porch spans ell+balcony, roof skirt between stories, cottage window south, 1/1 windows","Photos west/south: dormers, skirt, porch/balcony, plate window"],["Mansard top simplified flat cap","Ornament (brackets/dentils/cresting) simplified to bands","Chimneys replaced 1983 per text; one shown"],"Footprint L used as-is")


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
