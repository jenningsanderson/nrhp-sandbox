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
 Path(__file__).with_name("candidate.gltf").write_bytes((out/"model.gltf").read_bytes())  # own model for county_package legacy lookup
 meta={"gersId":gers,"nrhp":{"ref":REF,"name":rec["name"],"city":rec["city"],"county":rec["county"],"address":rec.get("address"),"contributingBuildings":rec.get("contributingBuildings")},
 "model":{"slug":REF,"name":rec["name"],"nrhpRef":REF,"buildingId":gers,"eaveHeightM":eave,"totalHeightM":total,"bytes":res["bytes"],"triangles":res["triangles"],"path":f"models/montana/by-gers/{gers}/model.gltf","applied":{"manual":True,"method":"manual-bespoke-sculpted","script":f"models/montana/glacier/95001571/sculpt.py","review":f"pipeline/manual-review/{REF}-REVIEW.md"}},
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


REF="95001571"; AZ=180
# Evidence: single-story rectangular exposed-log frame, vertical plank siding, concrete piers,
# log-frame side-gable wood-shingle roof, exposed pole purlins/rafters, cut/coursed stone
# chimney from ridge, louvered vent each gable end, stone stoop, plank door offset north front,
# windows 6/4-light casements grouped: north ribbon 3x6, south ribbon 3x4, west pair 6, east pair 4,
# log framing trims openings. Photos obscured by trees; text is primary, interior kitchen ribbon.
# Footprint 11.3x4.8 plausible; Overture height 4.91.
b=B(REF,wall=(0.42,0.32,0.22),roof=(0.3,0.25,0.2),trim=(0.3,0.2,0.12),accent=(0.16,0.2,0.24))
b.colors["door"]=(0.85,0.83,0.78)  # white-painted screen door (text)
b.walls(2.7); gable(b,2.7,4.35,[1,0],over=0.5)
# edges: e0 north long, e2 south long, e1 west, e3 east (check outward signs in review)
edges=b.edges()
north=max([0,2],key=lambda i:b.outward(*edges[i])[0][1]); south=2-north
west=min([1,3],key=lambda i:b.outward(*edges[i])[0][0]); east=4-west if west in (1,3) else 3
openings(b,north,3,1.15,2.25,w=0.8,ts=[0.52,0.64,0.76])       # north ribbon 3
openings(b,north,1,0.05,2.15,w=0.9,mat="door",ts=[0.24])       # offset door
openings(b,south,3,1.25,2.25,w=0.75,ts=[0.38,0.5,0.62])        # south ribbon 3
openings(b,west,2,1.15,2.25,w=0.75,ts=[0.38,0.62])
openings(b,east,2,1.25,2.25,w=0.7,ts=[0.38,0.62])
# log framing posts corners + along north
for px,py in b.pts: b.box("trim",px,py,0,2.7,0.3,0.3)
a,c=edges[north]; n,L=b.outward(a,c)
for t in (0.08,0.4,0.88):
 b.box("trim",a[0]+(c[0]-a[0])*t+n[0]*0.08,a[1]+(c[1]-a[1])*t+n[1]*0.08,0,2.7,0.24,0.18)
# stone stoop at door, stone chimney ridge, gable vents, purlin ends
dx=a[0]+(c[0]-a[0])*0.24+n[0]*0.55; dy=a[1]+(c[1]-a[1])*0.24+n[1]*0.55
b.box("stone",dx,dy,0,0.32,1.3,1.0)
b.colors["stone"]=(0.55,0.53,0.5); b.box("stone",b.cx+0.8,b.cy,3.6,5.15,0.85,0.85)
for e in (west,east):
 a2,c2=edges[e]; n2,_=b.outward(a2,c2); mx,my=(a2[0]+c2[0])/2+n2[0]*0.1,(a2[1]+c2[1])/2+n2[1]*0.1
 b.box("trim",mx+n2[0]*0.15,my+n2[1]*0.15,3.1,3.8,0.8,0.14,yaw=math.atan2(c2[1]-a2[1],c2[0]-a2[0]))  # louvered gable vent
for x in range(-5,6,2):
 b.box("trim",b.cx+x,b.cy+2.65,2.55,2.75,0.16,0.5); b.box("trim",b.cx+x,b.cy-2.65,2.55,2.75,0.16,0.5)
a,c=edges[north]; n,L=b.outward(a,c)  # vertical plank battens, north wall (text)
for i in range(20):
 t=0.04+i*0.048; b.box("trim",a[0]+(c[0]-a[0])*t+n[0]*0.04,a[1]+(c[1]-a[1])*t+n[1]*0.04,0,2.7,0.07,0.05)
finish(b,2.7,5.15,["Text: vertical plank/log frame, side gable wood shingle, stone ridge chimney, gable vents, north door offset+ribbon3, south ribbon3, end pairs, stone stoop","Photos: tree-obscured exterior, kitchen ribbon interior; text primary"],["Exterior photos obscured - colors inferred rustic brown","Door offset side within north elevation estimated"],"Footprint 11.3x4.8 used as-is; height Overture 4.91 vs model chimney 5.15")
