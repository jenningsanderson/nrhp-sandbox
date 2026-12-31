#!/usr/bin/env python3
"""Hale House (07000527), South Kingstown, Washington County, RI.
Evidence: 1873 gambrel-roof wood-frame summer house, 2.5 storeys, 3 bays by 2, bell-cast gambrel, wide cornice/deep eaves/paired brackets at returns, matching north rear ell (T footprint), faces south.
Evidence: Unpainted shingles over clapboards; open porches facade + sides, chamfered posts/diagonal braces; plain surrounds, 2/2 sash, plank shutters; gable dormers front lower slope + rear upper slope; large sunbonnet gable over central entry; two small interior brick chimneys.
Evidence: Centre double door, east Dutch door, west French doors, transoms; 12ft first-floor ceilings. Photos PDF not digitized (placeholder); text-only. Boathouse/pump house/garage unmodelled.
Match: Chosen e3ffa06c v2 score 27.8 dist 12.2m area 188.9m2 h5.98, nearest <=25m, T-shaped outline (main + north ell) converging with text; flagged assumptive. Rejected 7ef509a5/44a6d906 'The Barn' (147-192m) as neighbours.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 fix round after
independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="07000527"; NAME="Hale House"; GERS="e3ffa06c-a97e-4b91-8489-f4fd24ac698a"
ANG=0; EAVE=6.9; TOTAL=11.0
WALL=[0.52, 0.45, 0.37, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.36, 0.29, 0.23, 1]; TRIM=[0.9, 0.87, 0.8, 1]; TEXTURE='clapboard'
EXTRA={'glass': [0.15, 0.19, 0.23, 1], 'brick': [0.52, 0.3, 0.23, 1], 'granite': [0.5, 0.5, 0.52, 1]}
ANCHOR=(-71.55032972, 41.39803084)
FOOTPRINTS=[
 {'gersId': 'e3ffa06c-a97e-4b91-8489-f4fd24ac698a', 'version': 2, 'outline': [[-71.5503916, 41.3979717], [-71.5503891, 41.3979613], [-71.5502349, 41.3979825], [-71.5502373, 41.3979926], [-71.550201, 41.3979976], [-71.5502157, 41.3980579], [-71.550252, 41.3980529], [-71.5502551, 41.3980657], [-71.5503236, 41.3980563], [-71.5503397, 41.3981222], [-71.5503935, 41.3981148], [-71.5503775, 41.3980489], [-71.5504093, 41.3980445], [-71.5504058, 41.39803], [-71.5504318, 41.3980265], [-71.5504176, 41.3979681], [-71.5503916, 41.3979717]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000008f7fb09d39e351c0e41d96bcf0b24440cb24349339e351c06d495865f0b244408b27710c37e351c0aef02e17f1b244408522821637e351c06786e86bf1b244407f4e417e36e351c078f1d995f1b24440ba4fe9bb36e351c00c35af8ff3b24440c0232a5437e351c0fbc9bd65f3b2444043bd2a6137e351c065941dd1f3b24440e30d7a8038e351c0bf3b4382f3b24440304c01c438e351c0e26712abf5b24440959ba8a539e351c0dc06ff6cf5b2444012bd8c6239e351c0b9da2f44f3b2444083baede739e351c024ed461ff3b24440d6a13fd939e351c0d769a4a5f2b244406beb4c463ae351c07e384888f2b2444024c9bd0a3ae351c0f62c639ef0b244408f7fb09d39e351c0e41d96bcf0b24440",-71.55032972,41.39803084)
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
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5: true bell-cast gambrel (flared eave, steep lower slope, shallow
    # upper slope) on main block and matching north ell; weathered unpainted
    # shingle walls, granite foundation
    seg_walls(s,-6.8,7.8,-6.8,2.8,0,6.9)
    gambrel_u(s,-7.05,8.05,[(-7.45,6.72),(-6.95,7.38),(-5.7,9.5),(-3.4,10.6),
                            (-2.0,11.0),(-0.6,10.6),(1.7,9.5),(2.95,7.38),(3.45,6.72)])
    seg_walls(s,-5.2,0.2,2.8,9.8,0,6.2)
    gambrel_v(s,2.55,10.05,[(-5.85,6.05),(-5.35,6.68),(-4.3,8.55),(-3.3,9.35),
                            (-2.5,9.65),(-1.7,9.35),(-0.7,8.55),(0.35,6.68),(0.85,6.05)])
    s.band(-6.8,7.8,-6.8,2.8,0,0.6,mat="granite",off=0.07)
    s.band(-5.2,0.2,2.8,9.8,0,0.6,mat="granite",off=0.07)
    s.band(-6.8,7.8,-6.8,2.8,6.45,6.92,mat="trim",off=0.16)  # wide cornice
    s.brackets(((-6.8,-6.95),(7.8,-6.95)),6.45,n=15)
    for u in (-6.55,7.55):  # paired brackets at returns
        s.box(u-0.1,u+0.1,-7.05,-6.8,5.9,6.45,mat="trim")
    # south facade 3 bays: 2/2 sash, plank shutters distinct from glass
    for u in (-4.2,5.2):
        glass_win(s,((-6.8,-6.8),(7.8,-6.8)),(u+6.8)/14.6,1.1,1.3,4.2)
        glass_win(s,((-6.8,-6.8),(7.8,-6.8)),(u+6.8)/14.6,1.1,5.0,6.7)
        for du in (-0.92,0.92):
            s.box(u+du-0.25,u+du+0.25,-6.98,-6.84,1.3,4.2,mat="accent")
            s.box(u+du-0.25,u+du+0.25,-6.98,-6.84,5.0,6.7,mat="accent")
    s.win(((-6.8,-6.8),(7.8,-6.8)),(0.5+6.8)/14.6,1.7,0.2,3.7,"door")
    # sunbonnet gable over central entry, proud of porch roof
    seg_roof(s,-1.7,2.7,-8.9,-6.5,4.45,5.95,axis="v",over=0.18,gable="trim")
    # facade porch: posts, diagonal braces, rail, segmented shed roof
    s.box(-6.8,7.8,-9.15,-6.7,0,0.25,mat="trim")
    for u in (-6.2,-2.5,3.5,7.2):
        s.column(u,-8.9,0.25,3.55,r=0.12)
        s.B.poly(s.T(u,-9.02),s.T(u+1.1,-9.02),0.5,1.1,
                 [(-.5,2.55),(-.32,2.55),(.5,3.55),(.32,3.55)],"trim",0.05)
    s.roof_shed_v(-6.8,7.8,-9.15,-6.7,3.55,4.4)
    s.rail(((-6.2,-8.9),(7.2,-8.9)),0.25,1.1,n=17)
    # side porches + Dutch door east, French doors west
    for u0,u1,sgn in ((7.8,9.5,1),(-8.5,-6.8,-1)):
        s.box(min(u0,u1),max(u0,u1),-6.8,2.8,0,0.25,mat="trim")
        s.roof_shed_u(min(u0,u1),max(u0,u1),-6.8,2.8,
                      4.4 if sgn>0 else 3.55,3.55 if sgn>0 else 4.4)
        for v in (-6.2,-2,2.2): s.column(u1-0.25*sgn,v,0.25,3.55,r=0.12)
    s.win(((7.8,-6.8),(7.8,2.8)),0.5,1.15,0.2,3.5,"door")   # Dutch door
    s.box(7.82,7.96,-2.62,-1.38,1.82,1.95,mat="trim")
    s.win(((-6.8,-6.8),(-6.8,2.8)),0.5,1.7,0.2,3.5,"door")  # French doors
    for v in (-2.45,-1.55): s.box(-6.96,-6.84,v-0.3,v+0.3,0.5,3.2,mat="glass")
    for v in (-4.9,0.9):
        glass_win(s,((7.8,-6.8),(7.8,2.8)),(v+6.8)/9.6,1.05,1.3,4.2)
        glass_win(s,((7.8,-6.8),(7.8,2.8)),(v+6.8)/9.6,1.05,5.0,6.7)
        glass_win(s,((-6.8,-6.8),(-6.8,2.8)),(v+6.8)/9.6,1.05,1.3,4.2)
        glass_win(s,((-6.8,-6.8),(-6.8,2.8)),(v+6.8)/9.6,1.05,5.0,6.7)
    # dormers: front lower slope, rear upper slope; ell windows/door
    for u in (-4.2,0.5,5.2): s.dormer(u,-6.35,"S",7.55,w=1.15,h=1.45,depth=1.5)
    for u in (-3.5,1.5): s.dormer(u,1.55,"N",8.3,w=1.1,h=1.35,depth=1.4)
    for v in (5,8):
        glass_win(s,((-5.2,2.8),(-5.2,9.8)),(v-2.8)/7,0.95,1.2,3.6)
        glass_win(s,((0.2,2.8),(0.2,9.8)),(v-2.8)/7,0.95,1.2,3.6)
    s.win(((-5.2,9.8),(0.2,9.8)),0.5,1.1,0.2,3.2,"door")
    glass_win(s,((-5.2,9.8),(0.2,9.8)),0.22,0.9,4.2,5.8)
    s.chimney(-2.8,-2,10.0,11.9,w=0.72,mat="brick")
    s.chimney(3.8,-2,10.0,11.9,w=0.72,mat="brick")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.9m/bell-cast gambrel ridge 11.0m from 2.5 storeys, 12ft ceilings; Overture 5.98m is ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

# --- stage-5 helpers: segmented planes (painter renderers bowtie-clip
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
    r=write_model(SPEC,geom,HERE,"candidate",stage=5,texture_from_stage=5,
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
