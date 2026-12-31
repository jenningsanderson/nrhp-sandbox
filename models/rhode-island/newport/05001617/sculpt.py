#!/usr/bin/env python3
"""Farnham Farm (05001617), Portsmouth, Newport County, RI.
Evidence: House c.1805 1.5-story flank-gable centre, 4-bay south front, centre entrance flanked 2 windows west/1 east, small interior brick chimney, 6/6 sash, cedar shingle south/west + vinyl north/east, rubblestone foundation; taller 2-story hip-roof east addition c.1872 square plan set back from front; larger 2-story gable west addition 1898 square plan, 1-story shed porch south with plain posts; barn north across yard and milk house west not modelled (one-of-several). Photos PDF not digitized; text only.
Match: Top candidate e6f00c2a score33.7 dist36.3m polygon-overlap 1.00 area136m2, south of NRHP point; second c8451653 30.0/79.7m area78m2 NE (barn/milk fragment). Isolated Prudence Island farmstead, only 11 pool buildings <400m; larger southern footprint = house by size/position south of yard. Assumptive/provisional, complex one-of-several; footprint long axis NNE so model axis follows footprint, nomination compass treated approximate.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 74 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials candidate; stage-5 fix round (judge 3.10): centre 6/6 sash reduced to documented scale, brick chimney, lighter rubblestone base, cedar (S/W centre) vs vinyl (N/E centre + both additions) differentiated. ORIENTATION ASSERTION, NOT PROVEN: south front taken as -v following footprint NNE axis; nomination compass conflicts, identity assumptive/held, no GERS/footprint/anchor change."""
import base64, json, struct, sys
from pathlib import Path
REF="05001617"; NAME="Farnham Farm"; GERS="e6f00c2a-4eb5-4240-b650-0b511b943cbc"
ANG=74; EAVE=5.6; TOTAL=8.2
WALL=[0.58, 0.48, 0.36]; ROOF=[0.34, 0.32, 0.30]; ACCENT=[0.13, 0.17, 0.20]; TRIM=[0.92, 0.90, 0.84]; TEXTURE="clapboard"  # wall=weathered cedar shingle courses
EXTRA={"brick":[0.52,0.27,0.20], "rubblestone":[0.56,0.51,0.45], "vinyl":[0.78,0.76,0.70]}
ANCHOR=(-71.3217003, 41.6005650)
FOOTPRINTS=[
 {'gersId': 'e6f00c2a-4eb5-4240-b650-0b511b943cbc', 'version': 4, 'outline': [[-71.3217785, 41.6005115], [-71.3216719, 41.6004887], [-71.3216222, 41.6006184], [-71.3217287, 41.6006413], [-71.3217785, 41.6005115]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000050000009483d90498d451c09baf928fddcc4440b3a2bc4596d451c00c0f50d0dccc4440b9aa477595d451c01cb05010e1cc4440d02bf93397d451c03f106ad0e1cc44409483d90498d451c09baf928fddcc4440",-71.3217003,41.6005650)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])  # ~0.9m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # u along footprint long axis (additions at u ends), v across; front = -v
    # centre: cedar shingles south(-v)/west(-u), vinyl north(+v)/east(+u) per Section 7
    s.walls(-3.4,3.4,-4.4,4.4,0,4.2,mat="wall",sides="SW")
    s.walls(-3.4,3.4,-4.4,4.4,0,4.2,mat="vinyl",sides="NE")
    s.roof_gable(-3.4,3.4,-4.4,4.4,4.2,6.4,axis="u")
    s.walls(3.4,7.6,-3.6,3.6,0,5.6,mat="vinyl")      # c.1872 east addition, cedar now covered vinyl
    s.roof_hip(3.4,7.6,-3.6,3.6,5.6,7.6,1.8)
    s.walls(-7.8,-3.4,-3.9,3.9,0,5.6,mat="vinyl")    # 1898 west addition, vinyl siding, larger
    s.roof_gable(-7.8,-3.4,-3.9,3.9,5.6,8.2,axis="u",gable="vinyl")
    s.chimney(0.6,0,6.0,7.6,w=0.65,mat="brick")      # small interior brick chimney

    # centre front (-v): door centre, 2 windows west(-u), 1 east(+u); 6/6 sash
    s.win(((-3.4,-4.4),(3.4,-4.4)),0.5,1.05,0.15,2.35,"door")
    for u in (-2.5,-1.2,2.2): s.win(((-3.4,-4.4),(3.4,-4.4)),(u+3.4)/6.8,0.78,1.05,2.45)  # documented 6/6 scale
    for u in (-2.2,2.2): s.win(((3.4,4.4),(-3.4,4.4)),(3.4-u)/6.8,0.78,1.05,2.45)
    s.win(((3.4,4.4),(-3.4,4.4)),0.5,1.0,0.15,2.3,"door")   # rear centre entrance
    for u in (-2.0,2.0): s.win(((-3.4,-4.4),(3.4,-4.4)),(u+3.4)/6.8,0.68,3.25,3.95)
    # east addition windows both floors, all faces
    for v in (-1.8,1.8):
        s.win(((7.6,-3.6),(7.6,3.6)),(v+3.6)/7.2,0.85,1.1,2.55); s.win(((7.6,-3.6),(7.6,3.6)),(v+3.6)/7.2,0.85,3.65,5.05)
    for u in (4.6,6.4):
        s.win(((3.4,-3.6),(7.6,-3.6)),(u-3.4)/4.2,0.85,1.1,2.55); s.win(((3.4,-3.6),(7.6,-3.6)),(u-3.4)/4.2,0.85,3.65,5.05)
        s.win(((7.6,3.6),(3.4,3.6)),(7.6-u)/4.2,0.85,1.1,2.55); s.win(((7.6,3.6),(3.4,3.6)),(7.6-u)/4.2,0.85,3.65,5.05)
    # west addition + south shed porch with plain posts
    for u in (-6.8,-5.0):
        s.win(((-7.8,-3.9),(-3.4,-3.9)),(u+7.8)/4.4,0.85,3.65,5.05)
        s.win(((-3.4,3.9),(-7.8,3.9)),(-3.4-u)/4.4,0.85,1.1,2.55); s.win(((-3.4,3.9),(-7.8,3.9)),(-3.4-u)/4.4,0.85,3.65,5.05)
    for v in (-2.0,2.0):
        s.win(((-7.8,3.9),(-7.8,-3.9)),(3.9-v)/7.8,0.85,1.1,2.55); s.win(((-7.8,3.9),(-7.8,-3.9)),(3.9-v)/7.8,0.85,3.65,5.05)
    s.box(-7.8,-3.4,-5.5,-3.9,0,0.25,mat="trim")
    s.roof_shed_v(-7.8,-3.4,-5.6,-3.8,2.55,3.15)
    for u in (-7.5,-5.6,-3.7): s.column(u,-5.35,0.25,2.55,r=0.09)
    s.win(((-7.8,-3.9),(-3.4,-3.9)),0.82,1.0,0.25,2.35,"door")
    s.win(((-7.8,-3.9),(-3.4,-3.9)),0.3,0.9,1.05,2.45)

    s.band(-3.4,3.4,-4.4,4.4,0,0.7,mat="rubblestone",off=0.10)  # rubblestone foundation
    s.band(3.4,7.6,-3.6,3.6,0,0.6,mat="rubblestone",off=0.10)
    s.band(-7.8,-3.4,-3.9,3.9,0,0.6,mat="rubblestone",off=0.10)
    s.band(-3.4,3.4,-4.4,4.4,4.05,4.25,mat="trim",off=0.08)
    s.band(3.4,7.6,-3.6,3.6,5.45,5.65,mat="trim",off=0.08)
    s.band(-7.8,-3.4,-3.9,3.9,5.45,5.65,mat="trim",off=0.08)
    s.steps(((-3.4,-4.4),(3.4,-4.4)),0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Centre eave 4.2m/ridge 6.4m 1.5-story; additions eave 5.6m, west ridge 8.2m from 2-story text; Overture h3.9 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
