#!/usr/bin/env python3
"""Perspective render of a manual glTF from a named viewpoint (PIL painter).
Usage: render_review.py <model.gltf> <out.png> [azimuth_deg] [elev]
Azimuth: camera direction FROM building: NW=-135 (x east,z south in glTF;
north=-z, west=-x). Photo p.1 viewpoint is NW looking SE.
"""
import base64, json, math, struct, sys
from pathlib import Path
from PIL import Image, ImageDraw

path, out = Path(sys.argv[1]), Path(sys.argv[2])
az = math.radians(float(sys.argv[3]) if len(sys.argv) > 3 else -135)
el = math.radians(float(sys.argv[4]) if len(sys.argv) > 4 else 14)
data = json.loads(path.read_text())
buf = base64.b64decode(data["buffers"][0]["uri"].split(",", 1)[1])
tris = []
COLORS = {"wall": (0.80,0.69,0.50), "roof": (0.55,0.53,0.50),
          "trim": (0.88,0.83,0.72), "accent": (0.16,0.20,0.24)}
for prim in data["meshes"][0]["primitives"]:
    pa = data["accessors"][prim["attributes"]["POSITION"]]
    pv = data["bufferViews"][pa["bufferView"]]
    pos = struct.unpack_from(f"<{pa['count']*3}f", buf, pv.get("byteOffset",0))
    na = data["accessors"][prim["attributes"]["NORMAL"]]
    nv = data["bufferViews"][na["bufferView"]]
    nor = struct.unpack_from(f"<{na['count']*3}f", buf, nv.get("byteOffset",0))
    ia = data["accessors"][prim["indices"]]
    iv = data["bufferViews"][ia["bufferView"]]
    idx = struct.unpack_from(f"<{ia['count']}I", buf, iv.get("byteOffset",0))
    mat = data["materials"][prim["material"]].get("name","wall")
    base = COLORS.get(mat,(0.7,0.7,0.7))
    for i in range(0,len(idx),3):
        pts=[pos[idx[i+j]*3:idx[i+j]*3+3] for j in range(3)]
        n=nor[idx[i]*3:idx[i]*3+3]
        tris.append((pts,base,n))

# camera: NW = (-x,-z); az measured atan2(z,x) of camera offset
dist=50
cam=[dist*math.cos(el)*math.cos(az), 4.5+dist*math.sin(el), dist*math.cos(el)*math.sin(az)]
target=[-6,3.6,0]
fwd=[target[i]-cam[i] for i in range(3)]; fl=math.sqrt(sum(v*v for v in fwd)); fwd=[v/fl for v in fwd]
right=[fwd[2]*0-fwd[1]*0,0,0]
# right = fwd x up? use cross(fwd,[0,1,0]) normalized -> screen x flips check via NW view
right=[fwd[1]*0-fwd[2]*1, fwd[2]*0-fwd[0]*0, fwd[0]*1-fwd[1]*0]
rl=math.hypot(right[0],right[2]) or 1; right=[right[0]/rl,0,right[2]/rl]
up=[right[1]*fwd[2]-right[2]*fwd[1], right[2]*fwd[0]-right[0]*fwd[2], right[0]*fwd[1]-right[1]*fwd[0]]
light=[-0.5,0.8,-0.6]; ll=math.sqrt(sum(v*v for v in light)); light=[v/ll for v in light]

W,H=1200,800
import numpy as np
img_arr=np.tile(np.array([232,236,238],dtype=np.uint8),(H,W,1))
img_arr[H-120:]=[196,200,188]
zbuf=np.full((H,W),1e18)
for pts,base,n in tris:
    sp=[]; zs=[]
    for p in pts:
        v=[p[i]-cam[i] for i in range(3)]
        z=sum(v[i]*fwd[i] for i in range(3)); zs.append(z)
        x=sum(v[i]*right[i] for i in range(3)); y=sum(v[i]*up[i] for i in range(3))
        f=1050/max(z,0.1)
        sp.append((W/2+x*f,H/2-y*f))
    if min(zs)<1: continue
    shade=0.55+0.45*max(0,sum(n[i]*light[i] for i in range(3)))
    if abs(n[1])>0.7: shade=0.92
    fill=np.array([min(255,int(c*255*shade)) for c in base],dtype=np.uint8)
    (x0,y0),(x1,y1),(x2,y2)=sp
    minx,maxx=max(0,int(min(x0,x1,x2))),min(W-1,int(max(x0,x1,x2))+1)
    miny,maxy=max(0,int(min(y0,y1,y2))),min(H-1,int(max(y0,y1,y2))+1)
    if maxx<minx or maxy<miny: continue
    ys,xs=np.mgrid[miny:maxy+1,minx:maxx+1]
    den=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
    if abs(den)<1e-9: continue
    a=((y1-y2)*(xs-x2)+(x2-x1)*(ys-y2))/den
    b=((y2-y0)*(xs-x2)+(x0-x2)*(ys-y2))/den
    c=1-a-b
    inside=(a>=-0.001)&(b>=-0.001)&(c>=-0.001)
    if not inside.any(): continue
    z=a*zs[0]+b*zs[1]+c*zs[2]
    sub=zbuf[miny:maxy+1,minx:maxx+1]
    mask=inside&(z<sub)
    if mask.any():
        sub[mask]=z[mask]
        img_arr[miny:maxy+1,minx:maxx+1][mask]=fill
img=Image.fromarray(img_arr)
out.parent.mkdir(parents=True,exist_ok=True); img.save(out); print(out,len(tris),"tris zbuffer")
