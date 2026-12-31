#!/usr/bin/env python3
"""Lewis-Card-Perry House (05001152), Westerly, Washington County, RI.
Evidence: Small west-facing 1.5-storey gable house, 3 bays by 5 bays, large centre stone chimney, centre door in gable flank, small kitchen ell at north gable end set back from facade.
Evidence: Stone foundation, painted shingles/clapboards, cedar-shingle roof, plain box cornice/flat trim, 6/9 sash, solid plank door with iron strap hinges; oblique to Margin St on Pawcatuck riverbank.
Evidence: Photo 1 viewed (looking northeast): white walls, dark shingle roof, centre stone chimney, irregular window spacing, lower ell at left/north.
Match: REASSIGNED: supplied candidates (6e287f24 etc., 105-117m from NRHP point) are an identical 105.6m2 row across the Pawcatuck in Connecticut and are rejected wrong-building. NRHP point (-71.856588,41.368670) is ~2km west of 12 Margin St; published listing coordinate 41.368789,-71.832467. Chosen a22b702c v3 area ~198m2 h6.18, nearest riverbank footprint to that coordinate (32m centroid), oblique outline converging with text; merged house+ell/carriage extent, identity provisional/unsure. Rejected 34a6ec14 (54m, axis-aligned) and east-side Beach St houses.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -43 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 and
stage-7 fix rounds after independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="05001152"; NAME="Lewis-Card-Perry House"; GERS="a22b702c-6fb5-4d04-8a67-5f40c96e05d3"
ANG=-43; EAVE=2.9; TOTAL=5.4
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.36, 0.31, 0.26, 1]; ACCENT=[0.38, 0.32, 0.27, 1]; TRIM=[0.96, 0.95, 0.92, 1]; TEXTURE='clapboard'
EXTRA={'stone': [0.55, 0.52, 0.48, 1], 'glass': [0.16, 0.2, 0.24, 1]}
ANCHOR=(-71.83237577, 41.36849258)
FOOTPRINTS=[
 {'gersId': 'a22b702c-6fb5-4d04-8a67-5f40c96e05d3', 'version': 3, 'outline': [[-71.8323992, 41.3685943], [-71.8324794, 41.3685149], [-71.832472, 41.3685108], [-71.8324948, 41.3684882], [-71.8324056, 41.3684375], [-71.8323828, 41.36846], [-71.8323761, 41.3684562], [-71.8323595, 41.3684726], [-71.8322923, 41.3684345], [-71.8322422, 41.3684841], [-71.8323094, 41.3685223], [-71.8322959, 41.3685356], [-71.8323992, 41.3685943]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000dc4d4b0746f551c0fafe17192eaf4440ff65ad5747f551c05bcb097f2baf44407cb5a33847f551c0851ca55c2baf4440c405459847f551c020fb0f9f2aaf44407740232246f551c05c8fc2f528af444030f081c245f551c02cf180b229af444036de67a645f551c01481a09229af4440f4c0c76045f551c06d3c331c2aaf44409c4dec4644f551c0eb1b98dc28af444078d6c97443f551c04a4cab7c2aaf4440d149a58e44f551c0612c1dbd2baf444013c6055644f551c0b4b4ae2c2caf4440dc4d4b0746f551c0fafe17192eaf4440",-71.83237577,41.36849258)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5: lower main roof to Photo 1; small north kitchen ell shrunk,
    # lowered and set back 1.6m from the west facade plane (v=-4.2)
    seg_walls(s,-6.5,6.5,-4.2,4.2,0,2.9); seg_roof(s,-6.5,6.5,-4.2,4.2,2.9,5.4,axis="u")
    # stage-7: ell roof stepped clear of the main plane — eave 2.35->2.05 and
    # ridge 3.9->3.1 (main 2.9/5.4), plan inset to v=-2.3..1.3 and started
    # 0.15m clear of the main gable with a low flashing step between, so the
    # small set-back kitchen ell reads as its own volume, not a roof extension
    seg_walls(s,6.65,8.6,-2.3,1.3,0,2.05); seg_roof(s,6.65,8.6,-2.3,1.3,2.05,3.1,axis="u")
    s.box(6.5,6.65,-2.3,1.3,1.95,2.12,mat="roof")
    # west facade: centre plank door (strap hinges), 2+2 irregular 6/9 sash
    for u in (-5.2,-2.9,2.7,5.1):
        glass_win(s,((-6.5,-4.2),(6.5,-4.2)),(u+6.5)/13,0.95,0.95,2.7)
    s.win(((-6.5,-4.2),(6.5,-4.2)),0.5,1.1,0.15,2.5,"door")
    for h in (0.7,2.0): s.box(-0.5,0.5,-4.34,-4.26,h,h+0.09,mat="glass")
    s.steps(((-6.5,-4.2),(6.5,-4.2)),0.5,w=1.7,top=0.3,n=2)
    glass_win(s,((-6.5,-4.2),(6.5,-4.2)),0.12,0.6,0.08,0.62)  # basement light, Photo 1
    for u in (-4.5,0,4.5):
        glass_win(s,((-6.5,4.2),(6.5,4.2)),(u+6.5)/13,0.95,0.95,2.7)
    # gable ends: south 2 lower + 1 upper; ell windows on three sides
    for v in (-2.0,2.0): glass_win(s,((-6.5,-4.2),(-6.5,4.2)),(v+4.2)/8.4,0.85,0.95,2.6)
    glass_win(s,((-6.5,-4.2),(-6.5,4.2)),0.5,0.8,3.4,4.6)
    glass_win(s,((6.65,-2.3),(8.6,-2.3)),0.5,0.85,0.8,1.9)
    glass_win(s,((8.6,-2.3),(8.6,1.3)),0.5,0.8,0.8,1.9)
    glass_win(s,((6.65,1.3),(8.6,1.3)),0.5,0.85,0.8,1.9)
    # stone foundation, box cornice, large stone centre chimney
    s.band(-6.5,6.5,-4.2,4.2,0,0.55,mat="stone",off=0.07)
    s.band(6.65,8.6,-2.3,1.3,0,0.45,mat="stone",off=0.07)
    s.band(-6.5,6.5,-4.2,4.2,2.68,2.92,mat="trim",off=0.09)
    s.chimney(0,0,4.6,6.6,w=1.45,mat="stone")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9m/ridge 5.4m from 1.5 storeys in Photo 1 (stage-5 lowered); Overture height 6.18m is merged-outline read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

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
