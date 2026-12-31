#!/usr/bin/env python3
"""President's House, Naval War College (89001219), Newport, Newport County, RI.
Evidence: Nomination: 'imposing two-story, wood frame, Colonial Revival... south (front) elevation five bays; 2/2 double-hung windows with shutters; built-up wood cornice and colossal order pilasters, four gable pedimented dormers flank central swans-neck pedimented dormer; gable roof, two brick chimneys symmetrically positioned'; 'kitchen ell north, closed-in porch west, enclosed entranceway south, large glazed conservatory east' with semicircular south end; porte cochere added 1956. Photo 1 south front confirms white five-bay facade, five dormers, curved east conservatory, west porch, porte cochere.
Match: Provisional reassignment: top candidates 2decfe1e 39.5/0.5m area 24.5m2 and ee07742d 37.9/2.1m area 57.4m2 are fragments north of the house, rejected as too small for the documented substantial residence. Reassigned from wider pool to 98784a8c v1 named 'Quarters AA', area 327.5m2, edge 7.3m from NRHP point, plan incl. east conservatory curve, west porch and north ell matching nomination; flagged provisional/one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.1 HELD): full dormer bodies with sash (swan's-neck centre), shutters, brick chimneys, stronger cornice/pilasters, ell/porch/conservatory openings detailed; provisional Quarters AA identity kept."""
import base64, json, math, struct, sys
from pathlib import Path
REF="89001219"; NAME="President's House, Naval War College"; GERS="98784a8c-e4ad-40e2-92f2-fdc21f9104bc"
ANG=0; EAVE=7.4; TOTAL=11.0
WALL=[0.93, 0.91, 0.86]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.12, 0.16, 0.2]; TRIM=[0.97, 0.96, 0.93]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.27,0.20],"stone":[0.55,0.52,0.47],"shutter":[0.16,0.24,0.20]}
ANCHOR=(-71.32737164, 41.50776128)
FOOTPRINTS=[
 {'gersId': '98784a8c-e4ad-40e2-92f2-fdc21f9104bc', 'version': 1, 'outline': [[-71.3273588, 41.50773], [-71.3272942, 41.5077297], [-71.3272944, 41.5076956], [-71.3272917, 41.5076898], [-71.3272868, 41.5076847], [-71.3272802, 41.5076809], [-71.3272724, 41.5076786], [-71.3272625, 41.5076782], [-71.327253, 41.5076803], [-71.327245, 41.5076847], [-71.3272401, 41.5076897], [-71.3272373, 41.5076955], [-71.3272373, 41.5077148], [-71.3272368, 41.5078203], [-71.3273173, 41.5078205], [-71.3273171, 41.5078635], [-71.3272829, 41.5078635], [-71.3272828, 41.5078936], [-71.3273627, 41.5078938], [-71.3273628, 41.5078682], [-71.3273877, 41.5078683], [-71.3273878, 41.507839], [-71.3274395, 41.5078392], [-71.3274395, 41.50782], [-71.3274668, 41.5078201], [-71.3274668, 41.507811], [-71.3275186, 41.5078112], [-71.3275187, 41.5077932], [-71.3275374, 41.5077932], [-71.3275374, 41.5077771], [-71.3275375, 41.5077611], [-71.3275154, 41.5077611], [-71.3275155, 41.5077391], [-71.3274712, 41.507739], [-71.3274713, 41.5077293], [-71.3274038, 41.5077291], [-71.3274039, 41.5077206], [-71.3273926, 41.5077206], [-71.3273927, 41.5077041], [-71.3273649, 41.5077039], [-71.3273648, 41.5077189], [-71.3273589, 41.5077189], [-71.3273588, 41.50773]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000002b000000b3035372f3d451c05b99f04bfdc04440e94a5f63f2d451c09c5a6c49fdc044407e0a3664f2d451c05b295f2bfcc0444025f0e258f2d451c0a3c1b7fafbc04440669a5544f2d451c0fc96efcffbc0444037e8a628f2d451c0e4260fb0fbc044408ab8ef07f2d451c085f0c39cfbc0444043ad69def1d451c032f26899fbc04440252191b6f1d451c067a906abfbc04440e4310395f1d451c0fc96efcffbc0444025dc7580f1d451c00e02e1f9fbc044400162b774f1d451c0c669882afcc044400162b774f1d451c0fcd86eccfcc044400d839e72f1d451c0595f6e4100c1444090ba42c4f2d451c083de1b4300c14440fbfa6bc3f2d451c082aad1ab01c144409002fa33f2d451c082aad1ab01c14440c6a28e33f2d451c082ec50a802c14440899bae82f3d451c0ab6bfea902c1444054fb1983f3d451c0d5d63ed301c1444036278aebf3d451c06a9615d401c144400087f5ebf3d451c011514cde00c14440cafacdc4f4d451c03bd0f9df00c14440cafacdc4f4d451c09b20ea3e00c14440a6214f37f5d451c030e0c03f00c14440a6214f37f5d451c047c66af3ffc044403bf59210f6d451c0714518f5ffc044400555fe10f6d451c0cb90195effc04440e14d6d5ff6d451c0cb90195effc04440e14d6d5ff6d451c030140bd7fec04440acadd85ff6d451c02b57d350fec04440edfb2603f6d451c02b57d350fec04440b85b9203f6d451c043b34698fdc044407198c349f5d451c0aef36f97fdc044403bf82e4af5d451c0495c1146fdc044408365112ff4d451c01fdd6344fdc044404dc57c2ff4d451c0b44016fdfcc04440f47c1700f4d451c0b44016fdfcc04440bfdc8200f4d451c0c6c5ac72fcc04440efd6e88bf3d451c09d46ff70fcc0444024777d8bf3d451c0d287d3eefcc044407d63be72f3d451c0d287d3eefcc04440b3035372f3d451c05b99f04bfdc04440",-71.32737164,41.50776128)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])  # ~0.9m panels, openings proud, diagonals suppressed

def _L(seg): return ((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5 or 1
def bars(s,seg,t,w,h0,h1,nv=2,nh=3,mat="trim"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); L=_L(seg)
    for i in range(nv):
        tt=t+((i+1)/(nv+1)-0.5)*w/L
        s.B.poly(a,b,tt,0.055,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,0.10)
    for i in range(nh):
        hh=h0+(h1-h0)*(i+1)/(nh+1)
        s.B.poly(a,b,t,w,[(-.5,hh-.03),(.5,hh-.03),(.5,hh+.03),(-.5,hh+.03)],mat,0.10)
def panel_seg(s,seg,t,w,h0,h1,mat,off=0.06):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def tri_seg(s,seg,t,w,h0,h1,mat,off=0.07):
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(0,h1)],mat,off)
def diag(s,seg,t,w,h0,h1,mat="trim"):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w,[(-.5,h0),(-.38,h0),(.5,h1),(.38,h1)],mat,0.07)
    s.B.poly(a,b,t,w,[(-.5,h1),(-.38,h1),(.5,h0),(.38,h0)],mat,0.07)
def shut(s,seg,t,w,h0,h1,mat="shutter"):
    L=_L(seg)
    for sg in (-1,1):
        panel_seg(s,seg,t+sg*(w/2+0.24)/L,0.42,h0,h1,mat,0.055)
def louvre(s,seg,t,w,h0,h1,mat="trim"):
    n=max(3,int((h1-h0)/0.22))
    for i in range(n):
        hh=h0+(h1-h0)*(i+0.5)/n
        panel_seg(s,seg,t,w,hh-0.045,hh+0.045,mat,0.10)
def arcwin(s,cu,cv,r,deg,h0,h1,w=0.95):
    d=math.radians(deg); out=(math.sin(d),-math.cos(d)); tan=(math.cos(d),math.sin(d))
    px,py=cu+r*out[0],cv+r*out[1]
    seg=((px-tan[0]*w/2,py-tan[1]*w/2),(px+tan[0]*w/2,py+tan[1]*w/2))
    s.win(seg,0.5,w,h0,h1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    # stage-1 massing

    # south front v=-3.5, east conservatory u>6.5, west porch u<-8, north ell v>6.5
    s.walls(-8,6.5,-3.5,6.5,0,7.4); s.roof_gable(-8,6.5,-3.5,6.5,7.4,11.0,axis="u")
    s.walls(6.5,11.3,-7.3,6.5,0,3.6,mat="trim"); s.cyl(8.9,-7.3,2.4,0,3.6,mat="trim",seg=14); s.roof_shed_u(6.5,11.3,-7.3,6.5,4.6,3.9)
    s.walls(-13.9,-8,-2.5,5.5,0,3.6); s.roof_shed_u(-13.9,-8,-2.5,5.5,3.9,4.7)
    s.walls(0.7,7.5,6.5,14.6,0,6.8); s.roof_gable(0.7,7.5,6.5,14.6,6.8,9.6,axis="v")  # north kitchen/bath ell
    # stage-2 identity/openings
    for u in (-6,-3,3,5.2):
        s.win(((-8,-3.5),(6.5,-3.5)),(u+8)/14.5,1.15,1.2,3.5); s.win(((-8,-3.5),(6.5,-3.5)),(u+8)/14.5,1.15,4.4,6.7)
        shut(s,((-8,-3.5),(6.5,-3.5)),(u+8)/14.5,1.15,1.2,3.5); shut(s,((-8,-3.5),(6.5,-3.5)),(u+8)/14.5,1.15,4.4,6.7)
    s.win(((-8,-3.5),(6.5,-3.5)),(0.2+8)/14.5,1.3,0.3,3.0,"door"); s.win(((-8,-3.5),(6.5,-3.5)),(0.2+8)/14.5,1.15,4.4,6.7)
    for u in (-5.6,-2.8,2.8,5.0):
        s.dormer(u,-3.32,"S",6.95,w=1.45,h=1.95,depth=2.5)  # full pedimented dormer body at eave, visible sash
        tri_seg(s,((-8,-3.5),(6.5,-3.5)),(u+8)/14.5,1.6,9.02,9.62,"trim",0.10)
    s.dormer(0.2,-3.32,"S",6.95,w=1.6,h=2.15,depth=2.5)  # central swan's-neck dormer body
    for du in (-0.68,0.68): s.box(0.2+du-0.17,0.2+du+0.17,-3.55,-3.1,9.12,9.58,mat="trim")  # swan scrolls
    s.cyl(0.2,-3.32,0.14,9.35,9.9,mat="trim",seg=8)  # centre urn finial
    for v in (-5,-1,3):
        s.win(((11.3,-7.3),(11.3,6.5)),(v+7.3)/13.8,1.9,0.7,3.2)
    for a in (-60,-20,20):
        import math as _m; u=8.9+2.45*_m.sin(_m.radians(a)); v=-7.3-2.45*_m.cos(_m.radians(a))
        s.win(((u-0.7,v),(u+0.7,v)),0.5,1.15,0.7,3.2)
    for v in (-1.2,1.5,4.2): s.win(((-13.9,5.5),(-13.9,-2.5)),(5.5-v)/8,1.55,0.8,3.2)
    for u in (-12.2,-9.8): s.win(((-13.9,-2.5),(-8,-2.5)),(u+13.9)/5.9,1.4,0.8,3.2)  # west closed porch south lights
    for u in (-6,-3,0,3):
        s.win(((6.5,6.5),(-8,6.5)),(6.5-u)/14.5,1.1,4.4,6.7)
    for v in (9,12):
        s.win(((7.5,6.5),(7.5,14.6)),(v-6.5)/8.1,1.05,1.3,3.4); s.win(((7.5,6.5),(7.5,14.6)),(v-6.5)/8.1,1.05,4.3,6.3)
    # porte cochere south entrance
    s.box(-2.2,2.6,-7.6,-3.5,3.35,3.7,mat="roof")
    for u in (-2.0,2.4): s.column(u,-7.3,0,3.35,r=0.13)
    # stage-3 materials/refinement
    s.band(-8,6.5,-3.5,6.5,0,0.7,mat="stone",off=0.05)
    s.band(-8,6.5,-3.5,6.5,7.0,7.45,mat="trim",off=0.2)  # built-up cornice
    for u in (-7.8,-4.5,4.7,6.3):
        s.box(u-0.24,u+0.24,-3.78,-3.40,0.7,7.0,mat="trim")  # colossal pilasters
        s.box(u-0.34,u+0.34,-3.82,-3.38,6.55,7.05,mat="trim")  # pilaster capitals
    s.chimney(-4.2,1.5,9.8,12.2,w=0.95,mat="brick"); s.chimney(3.9,1.5,9.8,12.2,w=0.95,mat="brick")
    # stage-7 polish (provisional Quarters AA kept): dormer sash bars, shutter
    # louvre slats, conservatory/porch/ell glazing divisions
    for u in (-5.6,-2.8,0.2,2.8,5.0):
        bars(s,((-8,-3.52),(6.5,-3.52)),(u+8)/14.5,0.9,7.25,8.75,nv=1,nh=2)
    for u in (-6,-3,3,5.2):
        for h0,h1 in ((1.2,3.5),(4.4,6.7)):
            for sg in (-1,1):
                for i in range(5):
                    hh=h0+(h1-h0)*(i+0.5)/5
                    panel_seg(s,((-8,-3.5),(6.5,-3.5)),(u+8+sg*0.82)/14.5,0.40,hh-0.025,hh+0.025,"trim",0.075)
    for v in (-5,-1,3): bars(s,((11.3,-7.3),(11.3,6.5)),(v+7.3)/13.8,1.9,0.7,3.2,nv=3,nh=3)
    for v in (-1.2,1.5,4.2): bars(s,((-13.9,5.5),(-13.9,-2.5)),(5.5-v)/8,1.55,0.8,3.2,nv=2,nh=3)
    for v in (9,12):
        shut(s,((7.5,6.5),(7.5,14.6)),(v-6.5)/8.1,1.05,1.3,3.4)
        shut(s,((7.5,6.5),(7.5,14.6)),(v-6.5)/8.1,1.05,4.3,6.3)
    s.band(0.7,7.5,6.5,14.6,0,0.7,mat="stone",off=0.05)  # ell stone foundation
    s.band(-13.9,-8,-2.5,5.5,0,0.55,mat="stone",off=0.05)  # west porch foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two storeys eave 7.4m, gable ridge 11.0m, chimneys above.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=7,texture_from_stage=5,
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
