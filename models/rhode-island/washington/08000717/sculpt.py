#!/usr/bin/env python3
"""Rose, Benoni, House (08000717), North Kingstown, Washington County, RI.
Evidence: 1882 vernacular Victorian: 1.5-storey end-gable central block, full-length one-storey flat-roof ell east, one-storey flat-roof ell west (facade to mid-depth), semi-hexagonal oriel bay eastern facade, entrance porch southeast corner.
Evidence: Fieldstone foundation, cedar clapboards over vertical planks, front-gable asphalt roof, two brick chimneys on ridge (west slope centre + back third), 2/2 sash simple surrounds, 1/1 in oriel (4 openings), south 3-panel door arched lights.
Evidence: Photos PDF not digitized (placeholder); text-only, wall colour inferred pale clapboard. Chicken coop west of driveway unmodelled.
Match: REASSIGNED: top candidate c7f25ee9 (point-in-footprint, 28.4m2) and neighbours are tiny fragments, rejected too-small/wrong-building. NRHP point (-71.488029,41.573221) is ~165m east of published coordinate 41.57333,-71.49000. Chosen f36e3a6b v4 area ~124m2 h6.02, nearest house-size footprint to published coordinate (11m centroid), plan fits central block+ells. Identity provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 15 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 and
stage-7 fix rounds after independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="08000717"; NAME="Rose, Benoni, House"; GERS="f36e3a6b-d3b7-4da8-ba39-7154dc7e91bc"
ANG=15; EAVE=4.3; TOTAL=6.6
WALL=[0.87, 0.82, 0.72, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.4, 0.28, 0.22, 1]; TRIM=[0.94, 0.92, 0.87, 1]; TEXTURE='clapboard'
EXTRA={'glass': [0.16, 0.2, 0.24, 1], 'brick': [0.52, 0.3, 0.23, 1], 'fieldstone': [0.52, 0.48, 0.44, 1]}
ANCHOR=(-71.48994975, 41.57321226)
FOOTPRINTS=[
 {'gersId': 'f36e3a6b-d3b7-4da8-ba39-7154dc7e91bc', 'version': 4, 'outline': [[-71.4899707, 41.5731787], [-71.4899372, 41.5731905], [-71.4899268, 41.5731877], [-71.489909, 41.573194], [-71.4899052, 41.5732018], [-71.4898938, 41.5732058], [-71.4898963, 41.5732098], [-71.4898766, 41.5732167], [-71.4899348, 41.5733093], [-71.4900315, 41.5732752], [-71.4900031, 41.5732303], [-71.4900346, 41.5732192], [-71.4900042, 41.5731708], [-71.4899727, 41.5731819], [-71.4899707, 41.5731787]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000e31f11ae5bdf51c0c4a16deb5dc9444001c68e215bdf51c05ff0694e5ec94440c6dbeff55adf51c017fcec365ec94440074147ab5adf51c0b821c66b5ec94440fb08579b5adf51c0118134ad5ec94440d860866b5adf51c05270c2ce5ec944409cbb02765adf51c0945f50f05ec94440d80462235adf51c0b202322a5fc9444007cb7d175bdf51c00ffffa3262c94440a1a014ad5cdf51c0cecded1461c94440125cf6355cdf51c0c3c9479c5fc94440243a15ba5cdf51c03ab82a3f5fc94440c579933a5cdf51c0d68228a95dc94440b39b74b65bdf51c05f9445065ec94440e31f11ae5bdf51c0c4a16deb5dc94440",-71.48994975,41.57321226)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5: lower central block, glazed semi-hexagonal oriel, porch roof
    # separated from oriel, fieldstone foundation, smaller brick chimneys
    # stage-7: central block lowered to documented 1.5-storey proportion —
    # eave 5.2->4.3 (first floor + half-storey knee wall, still clear of the
    # 3.2m one-storey ells), ridge 7.9->6.6 (rise 2.3 over 3.0 run, ~37deg;
    # Overture 6.02m ML read corroborates the lower ridge)
    seg_walls(s,-3.4,2.6,-3,6.5,0,4.3); seg_roof(s,-3.4,2.6,-3,6.5,4.3,6.6,axis="v")
    seg_walls(s,2.6,5.6,-3,6.5,0,3.2); s.box(2.45,5.75,-3.15,6.65,3.2,3.48,mat="roof")
    seg_walls(s,-5.4,-3.4,-3,1.8,0,3.2); s.box(-5.55,-3.25,-3.15,1.95,3.2,3.48,mat="roof")
    oriel=[(0.2,-3),(2.4,-3),(3.1,-4.3),(1.9,-5.2),(0.4,-5.2),(-0.5,-4.3)]
    s.prism(oriel,0,3.05,mat="wall")
    s.prism([(u*1.04-0.05,v-0.12) for u,v in oriel],3.05,3.32,mat="roof",cap="roof")
    # oriel 1/1 windows on four facets: front, both angled, east side
    glass_win(s,((1.9,-5.2),(0.4,-5.2)),0.5,1.0,0.95,2.7)
    glass_win(s,((3.1,-4.3),(1.9,-5.2)),0.5,0.78,0.95,2.7)
    glass_win(s,((0.4,-5.2),(-0.5,-4.3)),0.5,0.78,0.95,2.7)
    glass_win(s,((2.4,-3),(3.1,-4.3)),0.5,0.62,0.95,2.7)
    # regular 2/2 sash, simple surrounds + projecting top moulding
    def sash(seg,t,w,h0,h1):
        glass_win(s,seg,t,w,h0,h1)
    sash(((-3.4,-3),(2.6,-3)),0.18,1.0,1.1,3.2)
    sash(((-3.4,-3),(2.6,-3)),0.5,0.9,4.75,5.95)  # gable window (stage-7 height)
    s.box(-2.95,-1.75,-3.14,-3.04,3.24,3.4,mat="trim")
    for v in (-0.5,2.5,5.2):
        sash(((5.6,-3),(5.6,6.5)),(v+3)/9.5,0.95,0.95,2.7)
        sash(((-3.4,-3),(-3.4,6.5)),(v+3)/9.5,0.95,3.45,4.15)  # half-storey, under stage-7 eave
    for v in (-1.2,0.8): sash(((-5.4,-3),(-5.4,1.8)),(v+3)/4.8,0.95,0.95,2.7)
    sash(((-3.4,6.5),(2.6,6.5)),0.5,0.9,4.75,5.95)  # north gable window (stage-7 height)
    sash(((2.6,6.5),(5.6,6.5)),0.5,0.95,0.95,2.7)
    # SE entrance porch, clear of the oriel: door with arched lights, balustrade
    s.win(((2.6,-3),(5.6,-3)),0.72,1.15,0.15,2.65,"door")
    s.win(((2.6,-3),(5.6,-3)),0.72,0.72,1.85,2.6,"arch",mat="glass")
    for u in (3.35,5.35): s.column(u,-4.65,0.25,2.9,r=0.1)
    s.box(2.95,5.75,-4.95,-2.9,0,0.25,mat="trim")
    s.roof_shed_v(2.9,5.8,-5.0,-2.85,2.92,3.42)
    s.rail(((3.35,-4.65),(5.35,-4.65)),0.25,1.05,n=8)
    s.steps(((2.6,-3),(5.6,-3)),0.72,w=1.5,top=0.25,n=2)
    s.win(((-5.4,1.8),(-3.4,1.8)),0.5,1.05,0.15,2.6,"door")  # 15-light west-ell door
    # fieldstone foundation bands; ridge brick chimneys at ridge scale
    s.band(-3.4,2.6,-3,6.5,0,0.55,mat="fieldstone",off=0.07)
    s.band(2.6,5.6,-3,6.5,0,0.55,mat="fieldstone",off=0.07)
    s.band(-5.4,-3.4,-3,1.8,0,0.55,mat="fieldstone",off=0.07)
    s.band(-3.4,2.6,-3,6.5,4.02,4.3,mat="trim",off=0.09)
    s.chimney(-0.4,1.6,5.6,7.35,w=0.62,mat="brick")
    s.chimney(-0.4,5.0,5.6,7.35,w=0.62,mat="brick")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3m/ridge 6.6m from 1.5-storey end-gable block (stage-7 lowered to documented proportion); Overture 6.02m ML mid-roof.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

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
