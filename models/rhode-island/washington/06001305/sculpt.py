#!/usr/bin/env python3
"""Weekapaug Inn (06001305), Westerly, Washington County, RI.
Evidence: 1939 inn: 2.5-storey gable-roof, oriented north-south, entrance west, water side east; seven sections, gables same direction, alternately shorter/taller, sections 2-4 project on entrance elevation (three houses joined by hyphens).
Evidence: Concrete foundation; painted clapboard ground storey, unpainted shingles above, 2nd floor overhangs slightly, oversize corner drops, wide eaves, large gable dormers, central long shed dormer both elevations, flat-roof porte-cochere.
Evidence: Regular fenestration: single 6/6 ground, paired 2nd/dormers, shutters upper; east short 2-storey dining ell, gable roof, 2nd-storey veranda/open deck. Photos PDF not digitized (placeholder); text-only.
Match: Chosen 507119d2 v1 score 115 dist 0m area 1151.2m2, point-in-footprint, Overture name 'Weekapaug Inn' exact. Main inn only; garage/Elks/Pagoda/caretaker/cabanas and north additions unmodelled (one-of-several).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 fix round after
independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="06001305"; NAME="Weekapaug Inn"; GERS="507119d2-f4d7-49bd-8258-17a4e4b14f2a"
ANG=0; EAVE=7.8; TOTAL=11.0
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.3, 0.29, 0.27, 1]; ACCENT=[0.16, 0.22, 0.18, 1]; TRIM=[0.92, 0.9, 0.84, 1]; TEXTURE='clapboard'
EXTRA={'glass': [0.16, 0.2, 0.24, 1], 'concrete': [0.66, 0.66, 0.64, 1]}
ANCHOR=(-71.75037094, 41.33053338)
FOOTPRINTS=[
 {'gersId': '507119d2-f4d7-49bd-8258-17a4e4b14f2a', 'version': 1, 'outline': [[-71.7502898, 41.330667], [-71.7503855, 41.3306407], [-71.7504356, 41.3307434], [-71.7504642, 41.3307355], [-71.750488, 41.3307841], [-71.7505824, 41.3307582], [-71.7505686, 41.3307301], [-71.750619, 41.3307162], [-71.7505453, 41.3305652], [-71.7505198, 41.3305722], [-71.7504223, 41.3303723], [-71.7504767, 41.3303574], [-71.7504284, 41.3302584], [-71.7503989, 41.3302665], [-71.7503773, 41.3302223], [-71.7502705, 41.3302517], [-71.7502853, 41.3302821], [-71.7502432, 41.3302937], [-71.7502841, 41.3303777], [-71.7502396, 41.3303899], [-71.750306, 41.330526], [-71.750113, 41.3305792], [-71.7501699, 41.3306957], [-71.7502095, 41.3306849], [-71.7502215, 41.3307095], [-71.7503, 41.3306879], [-71.7502898, 41.330667]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001b0000006f6182bf04f051c0e76ed74b53aa44402079e75006f051c0ff9c386f52aa444044f0092307f051c0162fbbcc55aa444067f4fe9a07f051c02810768a55aa44409702d2fe07f051c0b6c4252257aa4440013dc38a09f051c021f1e14856aa4440e399e15009f051c0c2a6295d55aa4440663046240af051c0f2a08fe854aa4440a86a27ef08f051c00d99e1f54faa44400800338408f051c0bffb993050aa44401a2c41eb06f051c08d00b8a349aa44403dba6ccf07f051c0ec7eba2649aa444056ffd60407f051c0599d41e845aa4440149d1b8906f051c0713b342c46aa44404aca822e06f051c078746db944aa4440d4298f6e04f051c065790db045aa4440da8aa2ac04f051c023fa10af46aa4440f8020efc03f051c094c95f1047aa44405d0d9aa704f051c0f26904d149aa4440818af4ec03f051c0e0b65b374aaa444086ff740305f051c0253d0cad4eaa44407cd3f4d901f051c0725e526b50aa444064bc9cc802f051c0c336983c54aa444081e9b46e03f051c0f963ffe153aa444063d009a103f051c0fe7c5bb054aa4440158c4aea04f051c06ad729fb53aa44406f6182bf04f051c0e76ed74b53aa4440",-71.75037094,41.33053338)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5: one long inn - tall sections + lower hyphen step-downs, tighter
    # depth; painted-clapboard ground storey (trim) under unpainted shingles
    # (wall), second floor overhangs slightly; no chimneys (none in Section 7)
    secs=[(-33,-24,6.9,9.8,-12.5,4.5),(-24,-16,7.8,11.0,-14,6),
          (-16,-8,6.9,9.8,-13.5,5),(-8,0,7.8,11.0,-14,6),
          (0,8,6.9,9.8,-13.5,5),(8,15,7.8,11.0,-14,6),(15,21,6.9,9.8,-12.5,4.5)]
    for v0,v1,eave,ridge,u0,u1 in secs:
        seg_walls(s,u0,u1,v0,v1,0,3.4,mat="trim")
        seg_walls(s,u0-0.18,u1+0.18,v0,v1,3.4,eave,mat="wall")
        seg_roof(s,u0-0.18,u1+0.18,v0,v1,eave,ridge,axis="v",over=0.45)
        s.band(u0,u1,v0,v1,0,0.55,mat="concrete",off=0.07)
        s.band(u0-0.18,u1+0.18,v0,v1,3.32,3.58,mat="trim",off=0.14)
        for cu in (u0-0.18,u1+0.18):  # oversize corner drops
            for cv in (v0+0.15,v1-0.15):
                s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,3.4,eave-0.3,mat="trim")
        # regular fenestration both long elevations: single 6/6 ground,
        # paired upper with shutters
        for v in (v0+1.9,(v0+v1)/2,v1-1.9):
            glass_win(s,((u0,v0),(u0,v1)),(v-v0)/(v1-v0),1.0,1.1,3.0)
            glass_win(s,((u1,v0),(u1,v1)),(v-v0)/(v1-v0),1.0,1.1,3.0)
            for dv in (-0.58,0.58):
                glass_win(s,((u0-0.18,v0),(u0-0.18,v1)),(v+dv-v0)/(v1-v0),0.72,4.2,6.3)
                glass_win(s,((u1+0.18,v0),(u1+0.18,v1)),(v+dv-v0)/(v1-v0),0.72,4.2,6.3)
            for dv in (-1.28,1.28):
                s.box(u0-0.36,u0-0.2,v+dv-0.2,v+dv+0.2,4.2,6.3,mat="accent")
                s.box(u1+0.2,u1+0.36,v+dv-0.2,v+dv+0.2,4.2,6.3,mat="accent")
        s.dormer(u0+2.4,(v0+v1)/2,"W",eave+0.4,w=1.9,h=1.6,depth=1.9)
        s.dormer(u1-2.4,(v0+v1)/2,"E",eave+0.4,w=1.9,h=1.6,depth=1.9)
    # central long shed dormers both elevations (central section v -8..0)
    seg_walls(s,-14.8,-11.8,-6.8,-1.2,8.2,9.7,mat="wall")
    s.roof_shed_u(-14.8,-11.8,-6.8,-1.2,9.2,9.95)
    seg_walls(s,3.2,6.2,-6.8,-1.2,8.2,9.7,mat="wall")
    s.roof_shed_u(3.2,6.2,-6.8,-1.2,9.95,9.2)
    for v in (-6.0,-4.0,-2.0):
        glass_win(s,((-14.8,-6.8),(-14.8,-1.2)),(v+6.8)/5.6,0.85,8.45,9.45)
        glass_win(s,((6.2,-6.8),(6.2,-1.2)),(v+6.8)/5.6,0.85,8.45,9.45)
    # west porte-cochere + entrance
    for v in (-6.6,-4.0,-1.4): s.column(-17.6,v,0,3.25,r=0.15)
    s.box(-18.1,-13.9,-7.1,-0.9,3.25,3.55,mat="roof")
    s.win(((-14,-8),(-14,0)),0.5,1.8,0.1,3.0,"door")
    for v in (-5.6,-2.4): s.box(-14.12,-14.02,v-0.3,v+0.3,0.4,2.9,mat="glass")
    # east dining ell: storey split, veranda + open deck at east end
    seg_walls(s,6,17,-1,10,0,3.4,mat="trim")
    seg_walls(s,5.82,17.18,-1,10,3.4,6.2,mat="wall")
    seg_roof(s,5.82,17.18,-1,10,6.2,8.6,axis="u",over=0.4)
    s.band(6,17,-1,10,0,0.55,mat="concrete",off=0.07)
    for u in (9,12,15):
        glass_win(s,((6,-1),(17,-1)),(u-6)/11,1.1,1.1,3.0)
        glass_win(s,((6,10),(17,10)),(u-6)/11,1.1,1.1,3.0)
        for du in (-0.55,0.55):
            glass_win(s,((5.82,-1),(17.18,-1)),(u+du-5.82)/11.36,0.72,4.1,5.9)
            glass_win(s,((5.82,10),(17.18,10)),(u+du-5.82)/11.36,0.72,4.1,5.9)
    s.box(13,17.6,-1.3,10.3,3.05,3.3,mat="trim")  # deck
    for v in (0,4.5,9): s.column(17.3,v,0,3.05,r=0.12)
    s.rail(((17.45,-1),(17.45,10)),3.3,4.2,n=15)
    s.rail(((13,-1.15),(17.45,-1.15)),3.3,4.2,n=8)
    for v in (1.5,4.5,7.5):
        glass_win(s,((17.18,-1),(17.18,10)),(v+1)/11,1.1,1.1,3.0)
        glass_win(s,((17.18,-1),(17.18,10)),(v+1)/11,1.3,4.0,5.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m/ridge 11.0m tall sections, hyphens lower, from 2.5 storeys; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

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
