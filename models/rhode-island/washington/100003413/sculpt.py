#!/usr/bin/env python3
"""Clarke, Samuel, Farm (100003413), Richmond, Washington County, RI.
Evidence: Dwelling ca.1691 enlarged ca.1700-1785: south-facing 1.5-storey main block, asphalt side-gambrel roof descending to first-floor level front/rear, stone centre chimney engraved S.C. 1785, five-bay facade centre entrance, clapboard, stone foundation.
Evidence: 6-panel door, 5-light transom, stone slab step; 8/12 sash facade/first floor sides, 6/9 and 9/6 upper sides; two shed dormers paired 12-light casements front slope, two rear.
Evidence: Rear ell 1.5 storeys, gambrel roof to first-floor level east/west, exterior stone chimney north, clapboard, granite foundation, board doors east/west, shed dormers. Six outbuildings (barn/corn crib/wagon shed/blacksmith/school/privy) unmodelled. Photos in Text PDF; photo PDF not digitized.
Match: Polygon record, 7 contributing buildings; all candidates polygon-overlap 1.00. Chosen 5553ab0b v5 area 131.9m2 h2.76(ML), south-west cluster footprint whose N-S extent fits south-facing main block + north rear ell. Rejected 997e65e9 (273.6m2, barn with additions east), 71267972 (85m2 wagon shed/school west), d41a4eb9/8e8a45c2 (small outbuildings). Dwelling only, one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 and
stage-7 fix rounds after independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="100003413"; NAME="Clarke, Samuel, Farm"; GERS="5553ab0b-f39b-41da-9d12-201463bbff53"
ANG=0; EAVE=3.0; TOTAL=6.4
WALL=[0.89, 0.85, 0.77, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.42, 0.34, 0.27, 1]; TRIM=[0.94, 0.92, 0.87, 1]; TEXTURE='clapboard'
EXTRA={'glass': [0.16, 0.2, 0.24, 1], 'stone': [0.55, 0.52, 0.48, 1], 'weatherboard': [0.72, 0.66, 0.57, 1]}
ANCHOR=(-71.62476347, 41.46068303)
FOOTPRINTS=[
 {'gersId': '5553ab0b-f39b-41da-9d12-201463bbff53', 'version': 5, 'outline': [[-71.6248389, 41.4607401], [-71.6248227, 41.4606085], [-71.6246806, 41.4606183], [-71.6246901, 41.4606963], [-71.624771, 41.4606907], [-71.6247775, 41.4607443], [-71.6248389, 41.4607401]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000031314c5cfde751c057ba1688f9ba444019935918fde751c03be12538f5ba444086dc56c4fae751c035385b8af5ba4440a3682fecfae751c0b1f1aa18f8ba44404f1f813ffce751c02209b1e9f7ba4440b471c45afce751c0c22852abf9ba444031314c5cfde751c057ba1688f9ba4440",-71.62476347,41.46068303)
T,_th=uv_transform(ANG)

def gambrel_u(s,u0,u1,profile,mat="roof",gable="wall",step=2.2):
    # profile [(v,h),...] eave->ridge->eave; ridge along u, profile gables at u ends
    n=max(1,math.ceil((u1-u0)/step))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        for (v0,h0),(v1,h1) in zip(profile,profile[1:]):
            s.B.roof_quad(mat,(s.T(a,v0),h0),(s.T(b,v0),h0),(s.T(b,v1),h1),(s.T(a,v1),h1))
    for u in (u0,u1):
        pts=[P(s.T(u,v),h) for v,h in profile]
        for i in range(1,len(pts)-1):
            s.B.g.triangle(gable,pts[0],pts[i],pts[i+1])
def gambrel_v(s,v0,v1,profile,mat="roof",gable="wall",step=2.2,gable_ends="SN"):
    # profile [(u,h),...] eave->ridge->eave; ridge along v
    n=max(1,math.ceil((v1-v0)/step))
    for i in range(n):
        a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
        for (x0,h0),(x1,h1) in zip(profile,profile[1:]):
            s.B.roof_quad(mat,(s.T(x0,a),h0),(s.T(x0,b),h0),(s.T(x1,b),h1),(s.T(x1,a),h1))
    for v,tag in ((v0,"S"),(v1,"N")):
        if tag not in gable_ends: continue
        pts=[P(s.T(u,v),h) for u,h in profile]
        for i in range(1,len(pts)-1):
            s.B.g.triangle(gable,pts[0],pts[i],pts[i+1])
def gambrel_v_valley(s,v_north,profile,mat="roof",gable="wall",nseg=6):
    # stage-7: rear-ell gambrel rebuilt cleanly like the main gambrel — same
    # profile/ridge, but each profile segment starts where it meets the main
    # block's north slope (valley line), instead of running south to v=0.6 and
    # fragmenting through the main roof into fin-like planes. Main north
    # slope (v,h): (0.95,2.92) eave flare, (0.6,3.32), (-1.1,5.15), (-2.7,6.05).
    slope=[(2.92,0.95),(3.32,0.6),(5.15,-1.1),(6.05,-2.7)]
    def v_start(h):
        if h<=slope[0][0]: return slope[0][1]+(slope[0][0]-h)*0.875
        for (h0,v0),(h1,v1) in zip(slope,slope[1:]):
            if h<=h1: return v0+(v1-v0)*(h-h0)/(h1-h0)
        return slope[-1][1]
    for (x0,h0),(x1,h1) in zip(profile,profile[1:]):
        a=(x0,v_start(h0)+0.01,h0); b=(x1,v_start(h1)+0.01,h1)
        a2=(x0,v_north,h0); b2=(x1,v_north,h1)
        for i in range(nseg):
            t0,t1=i/nseg,(i+1)/nseg
            pa=tuple(a[k]+(a2[k]-a[k])*t0 for k in range(3))
            pb=tuple(b[k]+(b2[k]-b[k])*t0 for k in range(3))
            pc=tuple(b[k]+(b2[k]-b[k])*t1 for k in range(3))
            pd=tuple(a[k]+(a2[k]-a[k])*t1 for k in range(3))
            s.B.roof_quad(mat,(s.T(pa[0],pa[1]),pa[2]),(s.T(pb[0],pb[1]),pb[2]),
                          (s.T(pc[0],pc[1]),pc[2]),(s.T(pd[0],pd[1]),pd[2]))
    pts=[P(s.T(u,6.6),h) for u,h in profile]  # north profile gable, as stage-5
    for i in range(1,len(pts)-1):
        s.B.g.triangle(gable,pts[0],pts[i],pts[i+1])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5: clean continuous gambrels, no fins at ell junction (ell roof
    # runs into main north slope with no junction gable triangle)
    seg_walls(s,-6,6.5,-7.6,0.6,0,3.0)
    gambrel_u(s,-6.3,6.8,[(-7.95,2.92),(-7.6,3.32),(-5.9,5.15),(-4.3,6.05),
                          (-3.5,6.4),(-2.7,6.05),(-1.1,5.15),(0.6,3.32),(0.95,2.92)])
    seg_walls(s,-5.8,0.2,0.6,6.6,0,2.9)
    gambrel_v_valley(s,6.85,[(-6.15,2.82),(-5.8,3.2),(-4.4,4.95),(-3.4,5.65),
                             (-2.8,5.9),(-2.2,5.65),(-1.2,4.95),(0.2,3.2),(0.55,2.82)])
    # five-bay south facade: centre 6-panel door, 5-light transom, stone slab,
    # two 8/12 sash each side with splayed-lintel trim
    for u in (-4.65,-2.2,2.7,5.15):
        glass_win(s,((-6,-7.6),(6.5,-7.6)),(u+6)/12.5,0.95,0.95,2.72)
        s.box(u-0.62,u+0.62,-7.74,-7.64,2.76,2.92,mat="trim")
    s.win(((-6,-7.6),(6.5,-7.6)),(0.25+6)/12.5,1.1,0.15,2.55,"door")
    s.box(-0.42,0.92,-7.72,-7.62,2.6,2.92,mat="glass")  # 5-light transom
    for u in (-0.15,0.12,0.39,0.66): s.box(u,u+0.05,-7.76,-7.66,2.6,2.92,mat="trim")
    s.box(-0.55,1.05,-8.25,-7.6,0,0.16,mat="stone")  # stone slab step
    # side sash: 8/12 lower both, 6/9 east upper, 9/6 west upper (gable)
    for v in (-5.9,-1.1):
        glass_win(s,((6.5,-7.6),(6.5,0.6)),(v+7.6)/8.2,0.95,0.95,2.72)
        glass_win(s,((-6,-7.6),(-6,0.6)),(v+7.6)/8.2,0.95,0.95,2.72)
    glass_win(s,((6.5,-7.6),(6.5,0.6)),0.5,0.85,3.85,5.0)
    glass_win(s,((-6,-7.6),(-6,0.6)),0.5,0.85,3.85,5.0)
    # shed dormers flush in lower slopes: paired 12-light casements front,
    # paired + single 6/6 rear
    def shed_dormer(u,v_face,sgn,paired=True):
        v1=v_face+sgn*1.7
        seg_walls(s,u-0.95,u+0.95,min(v_face,v1),max(v_face,v1),3.85,5.2,mat="wall")
        s.roof_shed_v(u-1.05,u+1.05,min(v_face,v1)-0.12,max(v_face,v1)+0.12,
                      5.42 if sgn>0 else 5.12,5.12 if sgn>0 else 5.42,over=0.04)
        if paired:
            for du in (-0.46,0.46):
                glass_win(s,((u-0.95,v_face),(u+0.95,v_face)),(du+0.95)/1.9,0.62,4.1,5.0)
        else:
            glass_win(s,((u-0.95,v_face),(u+0.95,v_face)),0.5,0.85,4.1,5.0)
    for u in (-3.4,3.7): shed_dormer(u,-7.25,1)
    shed_dormer(-3.4,0.25,-1); shed_dormer(3.7,0.25,-1,paired=False)
    # ell: board doors east/west + stone slabs, windows, slope dormers, bulkhead
    s.win(((0.2,0.6),(0.2,6.6)),0.45,1.0,0.15,2.45,"door")
    s.win(((-5.8,0.6),(-5.8,6.6)),0.45,1.0,0.15,2.45,"door")
    s.box(0.2,0.85,2.75,4.15,0,0.16,mat="stone")
    s.box(-6.45,-5.8,2.75,4.15,0,0.16,mat="stone")
    glass_win(s,((0.2,0.6),(0.2,6.6)),0.82,0.9,0.95,2.6)  # east 6/6 (one)
    for v in (1.6,5.4): glass_win(s,((-5.8,0.6),(-5.8,6.6)),(v-0.6)/6,0.9,0.95,2.6)
    glass_win(s,((-5.8,6.6),(0.2,6.6)),0.32,0.85,0.95,2.6)  # north 4/4
    glass_win(s,((-5.8,6.6),(0.2,6.6)),0.62,0.8,3.7,4.85)   # north 12-light upper
    for u_face,sgn in ((-5.55,1),(-0.05,-1)):  # ell slope shed dormers
        u1=u_face+sgn*1.5
        seg_walls(s,min(u_face,u1),max(u_face,u1),2.7,4.5,3.7,4.95,mat="wall")
        s.roof_shed_u(min(u_face,u1)-0.1,max(u_face,u1)+0.1,2.6,4.6,
                      5.15 if sgn>0 else 4.88,4.88 if sgn>0 else 5.15,over=0.04)
        glass_win(s,((u_face,2.7),(u_face,4.5)),0.5,0.85,3.9,4.8)
    s.box(0.2,1.35,4.9,6.1,0,0.85,mat="roof")  # cellar bulkhead, east ell
    # stone foundation main, granite ell, stone chimneys (+ engraved plaque)
    s.box(0.2,6.5,0.6,0.68,0.5,3.0,mat="weatherboard")  # wide weatherboard north wall
    s.band(-6,6.5,-7.6,0.6,0,0.5,mat="stone",off=0.07)
    s.band(-5.8,0.2,0.6,6.6,0,0.5,mat="stone",off=0.07)
    s.chimney(0.25,-3.5,5.7,7.55,w=1.25,mat="stone")
    s.box(-0.15,0.65,-4.18,-4.1,6.7,7.15,mat="trim")  # S.C. 1785 plaque band
    seg_walls(s,-2.1,-1.1,6.6,7.3,0,6.3,mat="stone")
    s.box(-2.22,-0.98,6.52,7.38,6.16,6.3,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Gambrel eave 3.0m/ridge 6.4m from 1.5 storeys, ~7ft ceilings; Overture 2.76m is ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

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
