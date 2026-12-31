#!/usr/bin/env python3
"""Taylor--Chase--Smythe House (89001220), Newport, Newport County, RI.
Evidence: Nomination: 'wood frame, two-story, clapboarded, gable-roofed... random stone foundation... five bays across south (front) elevation... two-room kitchen ell on west side of north elevation; glass-enclosed porch wraps west and south elevations and becomes porte-cochere in southeast corner'; centre stone chimney removed c.1850, fireplaces moved to walls between room pairs. Photo 1 south front confirms white five-bay upper facade with shutters, full-width glass porch below, porte-cochere right, chimney at east end.
Match: Zero candidates at NRHP point (-71.3181,41.5252, in/near bay). Rematched in wider pool by exact name: three 'Taylor-Chase-Smythe House' footprints at c.(-71.3061,41.5255), c.1.0km east on Naval Station; main 0365d284 v2 area 56.8m2 chosen as anchor, north ell fragment fc4f2c77 (29.4m2, centre c.13m north of main anchor) and third named fragment 9a5e4aa8 (15.9m2, SE) — documented NW kitchen ell modelled from nomination, fragment positions do not cleanly align, flagged provisional, fragmented-ell-separate.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.1 HELD): main block shrunk to sit on chosen 56.8m2 fragment (8.4x6.8m), ell reduced/fenestrated at scale and flagged extent-beyond-footprint (separate named fragment c.13m north, alignment provisional), shutters, brick chimneys, finer porch glazing, lattice/stone foundation; identity provisional kept."""
import base64, json, math, struct, sys
from pathlib import Path
REF="89001220"; NAME="Taylor--Chase--Smythe House"; GERS="0365d284-53b9-4f78-96fe-78865cd8456b"
ANG=-7; EAVE=6.4; TOTAL=9.6
WALL=[0.92, 0.9, 0.84]; ROOF=[0.34, 0.32, 0.3]; ACCENT=[0.30, 0.38, 0.44]; TRIM=[0.96, 0.95, 0.92]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.27,0.20],"stone":[0.55,0.52,0.47],"shutter":[0.16,0.24,0.20]}
ANCHOR=(-71.30616664, 41.52545640)
FOOTPRINTS=[
 {'gersId': '0365d284-53b9-4f78-96fe-78865cd8456b', 'version': 2, 'outline': [[-71.3061316, 41.5254908], [-71.3062321, 41.5254807], [-71.3062186, 41.5254186], [-71.3061233, 41.5254303], [-71.3061276, 41.5254616], [-71.3061316, 41.5254908]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000060000006b91fea897d351c0a82c544843c34440119f854e99d351c0f0969af342c34440521be61599d351c0e5daabea40c34440ca822e8697d351c0ea69d14c41c34440ca99379897d351c0e4a6615342c344406b91fea897d351c0a82c544843c34440",-71.30616664,41.52545640)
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
    # main block 8.4x6.8m = 57m2 sits on chosen fragment; south front v=-3.4
    s.walls(-4.2,4.2,-3.4,3.4,0,6.4); s.roof_gable(-4.2,4.2,-3.4,3.4,6.4,9.6,axis="u")
    s.walls(-5.6,4.2,-5.4,-3.4,0,3.1,mat="trim"); s.roof_shed_v(-5.6,4.2,-5.6,-3.2,3.25,3.85)  # glass porch south
    s.walls(-5.6,-4.2,-3.4,3.4,0,3.1,mat="trim"); s.roof_shed_u(-5.8,-4.0,-3.4,3.4,3.25,3.85)  # glass porch west
    # NW kitchen ell: documented, but its named fragment is separate c.13m north;
    # modelled compressed against main block, extent beyond chosen footprint flagged
    s.walls(-4.2,-1.2,3.4,7.8,0,5.4); s.roof_gable(-4.2,-1.2,3.4,7.8,5.4,7.6,axis="v")  # stage-7: ell compressed toward chosen fragment
    for u in (-3.4,-1.7,0,1.7,3.4):  # five-bay south upper facade with shutters
        s.win(((-4.2,-3.4),(4.2,-3.4)),(u+4.2)/8.4,0.95,3.9,6.0)
        shut(s,((-4.2,-3.4),(4.2,-3.4)),(u+4.2)/8.4,0.95,3.9,6.0)
    s.win(((-4.2,-3.4),(4.2,-3.4)),0.5,1.15,0.3,2.9,"door")
    for u in (-4.9,-3.9,-2.9,-1.9,-0.9,0.1,1.1,2.1,3.1,3.9):  # stage-7: porch glazing at sash scale, lighter glass
        s.win(((-5.6,-5.4),(4.2,-5.4)),(u+5.6)/9.8,0.82,0.75,2.75)
        bars(s,((-5.6,-5.4),(4.2,-5.4)),(u+5.6)/9.8,0.82,0.75,2.75,nv=1,nh=2)
    for v in (-2.6,-1.2,0.2,1.6,2.9): s.win(((-5.6,3.4),(-5.6,-3.4)),(3.4-v)/6.8,1.05,0.75,2.75)
    for v in (-1.8,1.8):
        s.win(((4.2,-3.4),(4.2,3.4)),(v+3.4)/6.8,0.95,3.9,6.0); s.win(((4.2,-3.4),(4.2,3.4)),(v+3.4)/6.8,0.95,1.1,3.2)
        shut(s,((4.2,-3.4),(4.2,3.4)),(v+3.4)/6.8,0.95,3.9,6.0)
    for u in (-0.2,2.0,3.6): s.win(((4.2,3.4),(-4.2,3.4)),(4.2-u)/8.4,0.9,3.9,6.0)
    for v in (4.8,6.7):  # ell fenestration at scale, both floors, west+east
        s.win(((-4.2,7.8),(-4.2,3.4)),(7.8-v)/4.4,0.85,1.15,3.1); s.win(((-4.2,7.8),(-4.2,3.4)),(7.8-v)/4.4,0.85,3.7,5.15)
        s.win(((-1.2,3.4),(-1.2,7.8)),(v-3.4)/4.4,0.85,1.15,3.1); s.win(((-1.2,3.4),(-1.2,7.8)),(v-3.4)/4.4,0.85,3.7,5.15)
    s.win(((-4.2,7.8),(-1.2,7.8)),0.5,0.95,0.25,2.5,"door"); s.win(((-4.2,7.8),(-1.2,7.8)),0.5,0.8,3.7,5.15)
    s.band(-4.2,-1.2,3.4,7.8,0,0.8,mat="stone",off=0.05)  # ell random-stone foundation
    s.box(4.2,6.8,-5.4,-1.6,3.15,3.5,mat="roof")  # porte-cochere SE
    for u,v in [(6.6,-5.1),(6.6,-1.9),(4.5,-5.1)]: s.column(u,v,0,3.15,r=0.12)
    s.band(-4.2,4.2,-3.4,3.4,0,0.8,mat="stone",off=0.05)  # random stone foundation
    for i in range(14):  # lattice foundation slats under south porch
        u=-5.3+i*0.72; s.box(u-0.05,u+0.05,-5.52,-5.40,0.05,0.6,mat="trim")
    s.band(-4.2,4.2,-3.4,3.4,6.05,6.45,mat="trim",off=0.06)
    for u in (-4.9,-3.9,-2.5,-1.1,0.3,1.7,3.1,4.1): s.box(u-0.09,u+0.09,-5.52,-5.28,0.4,3.1,mat="trim")
    s.chimney(3.6,0,8.6,10.6,w=0.9,mat="brick"); s.chimney(-2.8,0,8.6,10.4,w=0.85,mat="brick")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two storeys eave 6.4m, gable ridge 9.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
