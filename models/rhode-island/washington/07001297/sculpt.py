#!/usr/bin/env python3
"""Westerly Downtown Historic District (Boundary Increase) (07001297), Westerly, Washington County, RI.
Evidence: 12 Canal St ca.1934 Nardone Motors showroom: two-storey flat-roof, narrow site Canal St east, Pawcatuck River west, Amtrak north, commercial building south.
Evidence: East front 3 bays buff brick running bond, ochre-brick pilasters dividing bays, centre aluminium glass double doors + sidelights, semi-circular brick sign panel over entrance, paired large single-pane show windows each side, vinyl 1/1 second floor.
Evidence: South/west/north first floor poured concrete stucco, second floor buff brick, sparse windows, vehicle/overhead doors south+west, wood roofline molding north+south. Photos PDF not digitized; text-only.
Match: Chosen 969a2e94 v3 score 37.0 dist 3.0m area 562.7m2 h8.28, nearest by margin over f5e4a8eb (18.4m). Outline is an irregular merged polygon (wrong-shape) vs rectangular showroom; model is the documented rectangle inside it, identity by 3m proximity/Canal St frontage.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 25 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 fix round after
independent judge HELD (see README/JUDGE.md)."""
import base64, json, math, struct, sys
from pathlib import Path
REF="07001297"; NAME="Westerly Downtown Historic District (Boundary Increase)"; GERS="969a2e94-d9c2-4c37-9f7e-90b020bd563f"
ANG=25; EAVE=7.6; TOTAL=8.15
WALL=[0.76, 0.62, 0.44, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.62, 0.45, 0.26, 1]; TRIM=[0.82, 0.8, 0.75, 1]; TEXTURE='brick'
EXTRA={'glass': [0.18, 0.24, 0.28, 1], 'signbrick': [0.58, 0.4, 0.28, 1], 'vehdoor': [0.45, 0.46, 0.47, 1]}
ANCHOR=(-71.83074100, 41.38031887)
FOOTPRINTS=[
 {'gersId': '969a2e94-d9c2-4c37-9f7e-90b020bd563f', 'version': 3, 'outline': [[-71.8307135, 41.3804992], [-71.8309763, 41.3802723], [-71.8308039, 41.3801599], [-71.8306708, 41.3802748], [-71.8307056, 41.3802975], [-71.8305759, 41.3804095], [-71.8307135, 41.3804992]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000020b6f4682af551c0bc13a232b4b04440121038b72ef551c0900942c3acb04440eaf81ee42bf551c015e06014a9b044407fefdbb529f551c019bf3ad8acb04440a926d2472af551c012a0a696adb0444021d6d12728f551c03acb2c42b1b0444020b6f4682af551c0bc13a232b4b04440",-71.83074100,41.38031887)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-5: flat roof + parapet/cornice (no sloped slab); material split -
    # buff brick east front + second floor, stucco-concrete first-floor sides
    seg_walls(s,-17,13,-8,8,0,3.9,mat="trim",sides="NSW")
    seg_walls(s,-17,13,-8,8,0,7.6,mat="wall",sides="E")
    seg_walls(s,-17,13,-8,8,3.9,7.6,mat="wall",sides="NSW")
    s.box(-16.8,12.8,-7.8,7.8,7.55,7.78,mat="roof")  # flat roof deck
    s.band(-17,13,-8,8,7.6,8.15,mat="wall",off=0.06)  # parapet
    s.band(-17,13,-8,8,7.28,7.6,mat="accent",off=0.1)  # cornice / roofline molding
    s.band(-17,13,-8,8,3.82,4.08,mat="accent",off=0.08)
    # east hero front (u=13): ochre pilasters dividing 3 bays
    for v in (-7.8,-2.7,2.7,7.8):
        s.box(12.92,13.42,v-0.45,v+0.45,0,7.6,mat="accent")
        s.box(12.88,13.46,v-0.55,v+0.55,7.15,7.6,mat="trim")
    # centre aluminium glass double doors + sidelights
    s.box(13.02,13.16,-1.05,1.05,0.1,3.35,mat="glass")
    s.box(13.16,13.24,-0.06,0.06,0.1,3.35,mat="trim")
    s.box(13.16,13.24,-1.05,1.05,3.28,3.42,mat="trim")
    for v in (-1.55,1.55): s.box(13.02,13.14,v-0.32,v+0.32,0.1,3.35,mat="glass")
    # semi-circular brick sign panel over entrance (half-disc, not a medallion)
    arc=[(-0.5,3.62)]+[(0.5*math.cos(math.pi*i/10),3.62+1.35*math.sin(math.pi*i/10))
                        for i in range(11)]+[(0.5,3.62)]
    s.B.poly(s.T(13,-2.7),s.T(13,2.7),0.5,2.7,arc,"signbrick",0.1)
    # paired large single-pane show windows each side; upper 1/1 row
    for v in (-6.45,-4.05,4.05,6.45):
        glass_win(s,((13,-8),(13,8)),(v+8)/16,1.95,0.6,3.55)
    for v in (-6.5,-3.25,0,3.25,6.5):
        glass_win(s,((13,-8),(13,8)),(v+8)/16,1.05,4.9,6.9)
    # utilitarian sides: sparse upper windows, vehicle/overhead + original doors
    for u in (-12,-4,4):
        glass_win(s,((-17,-8),(13,-8)),(u+17)/30,1.05,4.9,6.8)
        glass_win(s,((-17,8),(13,8)),(u+17)/30,1.05,4.9,6.8)
    for v in (-3.5,3.5): glass_win(s,((-17,-8),(-17,8)),(v+8)/16,1.05,4.9,6.8)
    for u in (-10,2):  # south overhead doors with panel lines
        s.box(u-1.7,u+1.7,-8.16,-8.02,0.1,3.7,mat="vehdoor")
        for h in (1.0,1.9,2.8): s.box(u-1.7,u+1.7,-8.2,-8.06,h,h+0.09,mat="trim")
    s.box(-17.16,-17.02,-4.7,-1.3,0.1,3.7,mat="vehdoor")  # west overhead door
    for h in (1.0,1.9,2.8): s.box(-17.2,-17.06,-4.7,-1.3,h,h+0.09,mat="trim")
    s.win(((-17,-8),(13,-8)),(7+17)/30,1.1,0.1,2.7,"door")
    s.win(((-17,-8),(13,-8)),(-15+17)/30,1.1,0.1,2.7,"door")
    s.win(((-17,-8),(-17,8)),0.78,1.1,0.1,2.7,"door")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 8.15m/eave 7.6m from two storeys; Overture height 8.28m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")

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
