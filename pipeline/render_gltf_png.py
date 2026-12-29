#!/usr/bin/env python3
"""Render a manual NRHP glTF (embedded buffer) to a small isometric PNG.
Usage: render_gltf_png.py model.gltf out.png [title]"""
import base64, json, struct, sys
from pathlib import Path
from PIL import Image, ImageDraw

def render(model_path, out_path, title=""):
    import os
    if os.environ.get("NRHP_NO_RENDER"): return 0
    data=json.loads(Path(model_path).read_text())
    uri=data["buffers"][0]["uri"]
    buf=base64.b64decode(uri.split(",",1)[1]) if "," in uri else Path(model_path).parent.joinpath(uri).read_bytes()
    tris=[]
    for mesh in data.get("meshes",[]):
        for prim in mesh["primitives"]:
            pa=data["accessors"][prim["attributes"]["POSITION"]]; pv=data["bufferViews"][pa["bufferView"]]
            pos=struct.unpack_from(f"<{pa['count']*3}f",buf,pv.get("byteOffset",0)+pa.get("byteOffset",0))
            ia=data["accessors"][prim["indices"]]; iv=data["bufferViews"][ia["bufferView"]]
            fmt={5123:"H",5125:"I"}[ia["componentType"]]
            idx=struct.unpack_from(f"<{ia['count']}{fmt}",buf,iv.get("byteOffset",0)+ia.get("byteOffset",0))
            mat=data.get("materials",[{}])[prim.get("material",0)] if data.get("materials") else {}
            col=mat.get("pbrMetallicRoughness",{}).get("baseColorFactor",[0.75,0.7,0.62,1])
            for i in range(0,len(idx)-2,3):
                pts=[pos[idx[i+j]*3:idx[i+j]*3+3] for j in range(3)]
                tris.append((pts,col))
    def proj(p):
        x,y,z=p; return ((x-z)*0.72, y*0.95-(x+z)*0.28, x+z)
    pr=[([proj(p) for p in pts],c) for pts,c in tris]
    xs=[p[0] for pts,_ in pr for p in pts]; ys=[p[1] for pts,_ in pr for p in pts]
    W,H=720,520; img=Image.new("RGB",(W,H),(238,234,222)); d=ImageDraw.Draw(img)
    s=min((W-60)/max(1e-6,max(xs)-min(xs)),(H-90)/max(1e-6,max(ys)-min(ys)))
    pr.sort(key=lambda t:sum(p[2] for p in t[0])/3)
    for pts,c in pr:
        xy=[(30+(p[0]-min(xs))*s,H-35-(p[1]-min(ys))*s) for p in pts]
        d.polygon(xy,fill=tuple(int(v*255) for v in c[:3]),outline=(70,64,54))
    if title: d.text((18,14),title[:90],fill=(25,35,31))
    Path(out_path).parent.mkdir(parents=True,exist_ok=True)
    img.save(out_path,optimize=True)
    return len(tris)

if __name__=="__main__":
    print(render(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else ""))
