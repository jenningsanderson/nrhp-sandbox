#!/usr/bin/env python3
"""Tootell House (00000552), South Kingstown, Washington County, RI.
Evidence: 1932-33 Neo-Colonial, flank-gable 2.5-storey wood frame, cypress shingle walls, asphalt roof, concrete foundation, two large interior brick chimneys, large ells at south and north ends.
Evidence: West 5-bay facade: central pedimented portico, two wood columns, fanlight, leaded sidelights, 3 steps; 8/8 sash floors 1-2, 6/6 with three dormers west third storey, louvred blinds.
Evidence: East: outer bays project, one-storey narrow veranda with slate floor/square columns between them; north breezeway + attached 3-car garage (day-room). Photo 1 viewed: pale shingle, dark shutters/roof, portico.
Match: Chosen 4fe457be score 14.8 dist 25.2m area 348.4m2, only candidate within 150m and size/complex-convergent (main+ells+garage); flagged assumptive. Rejected 976492c2/37311cb0/23c3b481/a319193a (154-182m) as neighbours. Identity: assumptive, provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 and
stage-7 fix rounds after independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="00000552"; NAME="Tootell House"; GERS="4fe457be-2272-4a30-ae76-a1f0d8c09c48"
ANG=0; EAVE=7.2; TOTAL=10.4
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.13, 0.16, 0.14, 1]; TRIM=[0.95, 0.94, 0.9, 1]; TEXTURE='clapboard'
EXTRA={'brick': [0.55, 0.3, 0.22, 1], 'glass': [0.16, 0.2, 0.24, 1], 'slate': [0.35, 0.38, 0.4, 1], 'concrete': [0.62, 0.62, 0.6, 1]}
ANCHOR=(-71.51641121, 41.48141406)
FOOTPRINTS=[
 {'gersId': '4fe457be-2272-4a30-ae76-a1f0d8c09c48', 'version': 2, 'outline': [[-71.5164396, 41.4814218], [-71.5164401, 41.481427], [-71.5164037, 41.4814291], [-71.5164014, 41.4814069], [-71.5164239, 41.4814057], [-71.5164122, 41.4812894], [-71.5163895, 41.4812907], [-71.5163853, 41.4812497], [-71.5162787, 41.4812557], [-71.5163014, 41.4814807], [-71.5163418, 41.4814784], [-71.5163391, 41.4814511], [-71.5164158, 41.4814468], [-71.5164192, 41.4814805], [-71.5164454, 41.481479], [-71.5164501, 41.4815257], [-71.5165625, 41.4815194], [-71.516552, 41.4814155], [-71.5164396, 41.4814218]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000ff16ae580de151c06d4ac33a9fbd4440f3f5c65a0de151c0a83462669fbd444023c21ac20ce151c0deebff779fbd4440f42675b80ce151c0cdc8c5bd9ebd4440dc57d4160de151c0d3cdb4b39ebd44405990c1e50ce151c0ab741ce49abd4440dc9f8b860ce151c03a2f04ef9abd4440a6e8ed740ce151c0db5a159799bd4440c507d1b50ae151c0bd416ac999bd444042f806150be151c0dd13da28a1bd4440b3237abe0be151c07edd8e15a1bd4440590927b30be151c0c68f8c30a0bd4440d008dbf40ce151c0c6617a0ca0bd4440b2c11d030de151c0b4942c27a1bd4440dbca01710de151c0fb5a971aa1bd44400561b8840de151c07dd756a2a2bd4440c3f5285c0fe151c0ddb17d6da2bd4440bdab1e300fe151c0cc24ea059fbd4440ff16ae580de151c06d4ac33a9fbd4440",-71.51641121,41.48141406)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5 massing split: centre main block, stepped-down south/north ells,
    # projecting east outer bays, breezeway + garage (no single merged roof)
    seg_walls(s,-2.5,6.5,-11,1,0,7.2); seg_roof(s,-2.5,6.5,-11,1,7.2,10.4,axis="v")
    seg_walls(s,-2.5,6.5,-16,-11,0,6.6); seg_roof(s,-2.5,6.5,-16,-11,6.6,9.4,axis="v")
    seg_walls(s,-2.5,6.5,1,6,0,6.6); seg_roof(s,-2.5,6.5,1,6,6.6,9.4,axis="v")
    seg_walls(s,6.5,9.5,-16,-11,0,6.6); seg_roof(s,6.5,9.5,-16,-11,6.6,9.2,axis="v")
    seg_walls(s,6.5,9.5,1,6,0,6.6); seg_roof(s,6.5,9.5,1,6,6.6,9.2,axis="v")
    # stage-7: breezeway/garage shifted north within the merged footprint and
    # lowered, so the breezeway (south edge v=4.7) clears the northmost west
    # bay at v=3.5 incl. its louvred blinds (to v=4.54) and the whole west
    # 5-bay facade reads; garage east face recessed to u=-3.2 as a further step
    seg_walls(s,-11.5,-2.5,4.7,6.0,0,2.45); s.roof_shed_v(-11.5,-2.5,4.7,6.0,2.65,2.45)
    seg_walls(s,-11.5,-3.2,6.0,11.6,0,3.0); seg_roof(s,-11.5,-3.2,6.0,11.6,3.0,4.7,axis="u")
    # west 5-bay hero facade (u=-2.5): 8/8 sash, dark louvred blinds, portico
    for v in (-13.5,-9.5,-0.5,3.5):
        glass_win(s,((-2.5,-16),(-2.5,6)),(v+16)/22,1.05,1.1,3.1)
        glass_win(s,((-2.5,-16),(-2.5,6)),(v+16)/22,1.05,4.3,6.5)
        for dv in (-0.82,0.82):
            s.box(-2.72,-2.54,v+dv-0.22,v+dv+0.22,1.1,3.1,mat="accent")
            s.box(-2.72,-2.54,v+dv-0.22,v+dv+0.22,4.3,6.5,mat="accent")
    s.win(((-2.5,-16),(-2.5,6)),11/22,1.25,0.35,3.0,"door")
    for v in (-6.05,-3.95):  # leaded sidelights
        s.box(-2.62,-2.52,v-0.16,v+0.16,0.5,2.9,mat="glass")
    s.win(((-2.5,-16),(-2.5,6)),11/22,1.1,3.05,3.75,"disc",mat="glass")  # fanlight
    s.column(-4.1,-6.3,0.35,3.3,r=0.14); s.column(-4.1,-3.7,0.35,3.3,r=0.14)
    s.box(-4.5,-2.4,-6.9,-3.1,3.3,3.55,mat="trim")
    seg_roof(s,-4.5,-2.4,-6.9,-3.1,3.55,4.55,axis="u",over=0.15,gable="trim")
    s.steps(((-2.5,-16),(-2.5,6)),11/22,w=2.0,top=0.35,n=3)
    for v in (-11,-5,1): s.dormer(-1.2,v,"W",7.9,w=1.1,h=1.35,depth=1.5)
    # east veranda between projecting bays: slate floor, square columns
    s.box(6.5,9.3,-11,1,0,0.3,mat="slate")
    for v in (-10,-6,-2,0.5): s.box(8.92,9.18,v-0.13,v+0.13,0.3,3.0,mat="trim")
    s.roof_shed_u(6.5,9.4,-11,1,3.55,3.0)
    s.rail(((9.05,-10),(9.05,0.5)),0.3,1.05,n=13)
    for v in (-13.5,-9.5,-5,-0.5,3.5):  # east 8/8 above veranda, blinds
        glass_win(s,((6.5,-16),(6.5,6)),(v+16)/22,1.0,4.3,6.5)
        for dv in (-0.8,0.8):
            s.box(6.54,6.72,v+dv-0.2,v+dv+0.2,4.3,6.5,mat="accent")
    for v in (-8,-2): glass_win(s,((6.5,-16),(6.5,6)),(v+16)/22,1.15,0.9,3.0)
    for v in (-13.5,3.5): glass_win(s,((9.5,-16),(9.5,6)),(v+16)/22,1.0,1.1,3.1)
    # garage doors (west) + breezeway/garage windows
    for v in (6.9,8.8,10.7):
        s.box(-11.68,-11.52,v-0.85,v+0.85,0.1,2.45,mat="trim")
        s.box(-11.72,-11.56,v-0.7,v+0.7,1.8,2.3,mat="glass")
    for u in (-8,-5.5): glass_win(s,((-11.5,4.7),(-2.5,4.7)),(u+11.5)/9,1.4,0.6,2.1)
    # materials: concrete foundation, white cornice, brick chimneys at roof junctions
    s.band(-2.5,6.5,-16,6,0,0.55,mat="concrete",off=0.07)
    s.band(-2.5,6.5,-11,1,6.85,7.2,mat="trim",off=0.09)
    s.chimney(2,-11.5,8.4,11.4,w=1.3,mat="brick")
    s.chimney(2,1.5,8.4,11.4,w=1.3,mat="brick")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.4m from 2.5 storeys in Photo 1; Overture height 6.04m is ML mid-roof read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

# --- stage-5/7 helpers: segmented planes (painter renderers bowtie-clip
# openings behind single-quad walls) + explicit material base colours ---
def seg_walls(s,u0,u1,v0,v1,h0,h1,mat="wall",step=2.2,sides="NESW"):
    def run(p,q):
        n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/step))
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n)
            b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            s.seg(a,b,h0,h1,mat)
    if "N" in sides: run((u0,v1),(u1,v1))
    if "S" in sides: run((u1,v0),(u0,v0))
    if "E" in sides: run((u1,v0),(u1,v1))
    if "W" in sides: run((u0,v1),(u0,v0))
def seg_roof(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall",step=2.4):
    if axis=="u":  # ridge along u, gable faces at u ends
        vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/step))
        for i in range(n):
            a=u0+(u1-u0)*i/n-(over if i==0 else 0); b=u0+(u1-u0)*(i+1)/n+(over if i==n-1 else 0)
            s.B.roof_quad(mat,(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad(mat,(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            s.B.g.triangle(gable,P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:  # ridge along v, gable faces at v ends
        um=(u0+u1)/2; n=max(1,math.ceil((v1-v0)/step))
        for i in range(n):
            a=v0+(v1-v0)*i/n-(over if i==0 else 0); b=v0+(v1-v0)*(i+1)/n+(over if i==n-1 else 0)
            s.B.roof_quad(mat,(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad(mat,(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            s.B.g.triangle(gable,P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def glass_win(s,seg,t,w,h0,h1):
    s.win(seg,t,w,h0,h1,mat="glass")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=7,texture_from_stage=5,
                  wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
    if extra:  # append documented-material primitives (brick/stone/glass/...)
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],
                             bucket["uvs"],bucket["indices"])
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
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name],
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
