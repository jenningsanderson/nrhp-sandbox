#!/usr/bin/env python3
"""Wilbor House (07000125), Little Compton, Newport County, RI.
Evidence: Main block c.1690/1740 approx 41x30 ft 4-bay E-W by 2-bay N-S 2.5-story, south-facing, centre chimney, side-gable wood-shingle roof gable returns, unpainted shingles except south clapboards, white plank trim, rubblestone foundation, centre south entrance 5-light transom, shorter 2nd-story windows close to eaves; 1.5-story north ell west end c.1860 ridge chimney; 2-story northeast ell 33x20 ft lower ridge, east ridge chimney. Museum complex outbuildings not modelled.
Match: Top candidate 1cf50fd1 score24.3 dist15.7m area150.7m2 rectangle 16.3x10.3m E-W, south of point, matching main-block axis/size plus ells merged. Assumptive (nearest <=25m, road/plan convergence), complex one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials candidate; stage-5 fix (judge 3.00): detached shard/floating fragments removed, ell roofs rebuilt clean intersections at documented lower ridges/proportions (NE ell wider/lower, not tower-like), brick chimneys, lighter rubblestone, south clapboard vs shingle, shorter 2nd-storey windows close to eaves. Identity assumptive/held, no GERS/footprint/anchor change."""
import base64, json, struct, sys
from pathlib import Path
REF="07000125"; NAME="Wilbor House"; GERS="1cf50fd1-fd0b-40b5-aff9-dfeab6c3a440"
ANG=0; EAVE=5.4; TOTAL=8.4
WALL=[0.60, 0.52, 0.42]; ROOF=[0.38, 0.34, 0.30]; ACCENT=[0.14, 0.18, 0.21]; TRIM=[0.93, 0.91, 0.85]; TEXTURE="clapboard"  # wall=unpainted wood shingle courses
EXTRA={"brick":[0.52,0.27,0.20], "rubblestone":[0.56,0.51,0.45], "clapboard":[0.72,0.64,0.52]}
ANCHOR=(-71.1858500, 41.4951597)
FOOTPRINTS=[
 {'gersId': '1cf50fd1-fd0b-40b5-aff9-dfeab6c3a440', 'version': 2, 'outline': [[-71.185943, 41.495113], [-71.185752, 41.49512], [-71.185757, 41.495206], [-71.185948, 41.4952], [-71.185943, 41.495113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000e3fa777de6cb51c08869dfdc5fbf4440a94a5b5ce3cb51c03acc971760bf444032005471e3cb51c0396403e962bf44406cb07092e6cb51c0567daeb662bf4440e3fa777de6cb51c08869dfdc5fbf4440",-71.1858500,41.4951597)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])  # ~0.9m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # u east, v north; south front = -v. Ells overlap main walls (clean intersections);
    # documented proportions compressed into merged footprint: main 41x30ft, N ell 15x20ft 1.5st, NE ell 20x33ft 2st
    s.B.c=(0,0)
    s.walls(-6.3,6.3,-4.6,4.6,0,5.4,mat="wall",sides="NEW")
    s.walls(-6.3,6.3,-4.6,4.6,0,5.4,mat="clapboard",sides="S")  # south clapboards
    s.roof_gable(-6.3,6.3,-4.6,4.6,5.4,8.4,axis="u")
    s.B.c=(-4.1,6.2)
    s.walls(-6.0,-2.2,4.0,8.2,0,3.7)                 # north ell, west end, 1.5 storeys
    s.roof_gable(-6.0,-2.2,4.0,8.2,3.7,5.5,axis="v",over=0.18)
    s.B.c=(7.1,3.6)
    s.walls(5.2,9.0,-0.5,7.8,0,4.7)                  # NE ell wider + lower ridge, not tower-like
    s.roof_gable(5.2,9.0,-0.5,7.8,4.7,6.5,axis="v",over=0.18)
    s.chimney(0,0,7.8,9.3,w=1.15,mat="brick")        # large centre chimney
    s.chimney(-4.1,7.4,4.9,6.3,w=0.7,mat="brick")
    s.chimney(7.1,6.9,5.9,7.3,w=0.7,mat="brick")

    s.win(((-6.3,-4.6),(6.3,-4.6)),0.5,1.1,0.15,2.5,"door")   # centre south entrance
    for u in (-4.7,-2.4,2.4,4.7):
        s.win(((-6.3,-4.6),(6.3,-4.6)),(u+6.3)/12.6,0.95,1.05,2.65)
        s.win(((-6.3,-4.6),(6.3,-4.6)),(u+6.3)/12.6,0.85,3.95,5.15)
    s.win(((-6.3,-4.6),(6.3,-4.6)),0.5,0.85,3.95,5.15)
    for u in (-4.5,-1.5,1.5,4.5):
        s.win(((6.3,4.6),(-6.3,4.6)),(6.3-u)/12.6,0.95,1.05,2.65)
        s.win(((6.3,4.6),(-6.3,4.6)),(6.3-u)/12.6,0.85,3.95,5.15)
    for v in (-2.4,2.4):
        s.win(((-6.3,4.6),(-6.3,-4.6)),(4.6-v)/9.2,0.95,1.05,2.65)
        s.win(((-6.3,4.6),(-6.3,-4.6)),(4.6-v)/9.2,0.85,3.95,5.15)
        s.win(((9.0,-0.5),(9.0,7.8)),(v+3.4)/8.3,0.85,1.05,2.55)
        s.win(((9.0,-0.5),(9.0,7.8)),(v+3.4)/8.3,0.85,3.35,4.45)
    for u in (-5.1,-3.1):
        s.win(((-6.0,8.2),(-2.2,8.2)),(u+6.0)/3.8,0.8,1.0,2.35)
    s.B.c=(7.1,3.6)
    s.win(((5.2,-0.5),(9.0,-0.5)),0.38,1.0,0.15,2.4,"door")
    s.win(((5.2,-0.5),(9.0,-0.5)),0.78,0.85,1.05,2.55)
    s.win(((5.2,-0.5),(9.0,-0.5)),0.38,0.85,3.35,4.45)
    s.win(((5.2,-0.5),(9.0,-0.5)),0.78,0.85,3.35,4.45)
    s.B.c=(-4.1,6.2)
    s.win(((-2.2,4.6),(-2.2,8.2)),0.3,0.95,0.15,2.3,"door")

    s.B.c=(0,0); s.band(-6.3,6.3,-4.6,4.6,0,0.65,mat="rubblestone",off=0.10)
    s.B.c=(-4.1,6.2)
    s.seg((-6.0,8.2),(-2.2,8.2),0,0.55,"rubblestone",0.10)
    s.seg((-6.0,4.6),(-6.0,8.2),0,0.55,"rubblestone",0.10)
    s.seg((-2.2,8.2),(-2.2,4.6),0,0.55,"rubblestone",0.10)
    s.B.c=(7.1,3.6)
    s.seg((9.0,-0.5),(9.0,7.8),0,0.55,"rubblestone",0.10)
    s.seg((5.2,-0.5),(9.0,-0.5),0,0.55,"rubblestone",0.10)
    s.seg((9.0,7.8),(5.2,7.8),0,0.55,"rubblestone",0.10)
    s.B.c=(0,0); s.band(-6.3,6.3,-4.6,4.6,5.22,5.42,mat="trim",off=0.09)
    for u in (-6.3,6.3): s.box(u-0.14,u+0.14,-4.74,-4.46,0,5.4,mat="trim")
    s.steps(((-6.3,-4.6),(6.3,-4.6)),0.5,w=1.7,top=0.35,n=2)
    s.box(7.6,8.7,-1.25,-0.5,0,0.7,mat="rubblestone")  # bulkhead attached to NE ell south face
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 5.4m ridge 8.4m 2.5-story; ells eave 4.2-5.0m lower ridges; Overture h3.6 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=5,texture_from_stage=3,
                  wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]][:3]+[1]
    if extra:  # append explicit documented-material primitives
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],bucket["uvs"],bucket["indices"])
            pv=add_view(struct.pack(f"<{len(pos)}f",*pos),34962)
            nv=add_view(struct.pack(f"<{len(norm)}f",*norm),34962)
            tv=add_view(struct.pack(f"<{len(uv)}f",*uv),34962)
            iv=add_view(struct.pack(f"<{len(idx)}I",*idx),34963)
            xs,ys,zs=pos[0::3],pos[1::3],pos[2::3]; base=len(d["accessors"])
            d["accessors"].extend([
                {"bufferView":pv,"componentType":5126,"count":len(xs),"type":"VEC3",
                 "min":[min(xs),min(ys),min(zs)],"max":[max(xs),max(ys),max(zs)]},
                {"bufferView":nv,"componentType":5126,"count":len(xs),"type":"VEC3"},
                {"bufferView":tv,"componentType":5126,"count":len(xs),"type":"VEC2"},
                {"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"}])
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name][:3]+[1],
                "roughnessFactor":0.9,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append({
                "attributes":{"POSITION":base,"NORMAL":base+1,"TEXCOORD_0":base+2},
                "indices":base+3,"material":len(d["materials"])-1})
        d["buffers"][0]={"byteLength":len(buf),
            "uri":"data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()}
    p.write_text(json.dumps(d,separators=(",",":")))
    return r
def main():
    print(REF,write_candidate())
if __name__=="__main__":
    main()
