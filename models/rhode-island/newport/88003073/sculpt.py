#!/usr/bin/env python3
"""Army and Navy YMCA (88003073), Newport, Newport County, RI.
Evidence: Nomination: 'five-story, flat-roofed, Beaux-Arts... pale buff masonry and brick... polychrome terra-cotta'; 'four intersecting masses form a right-angled triangle with truncated point at Washington Square': five-bay entrance facade south, Meeting St west polygonal bay, central five-story block, 'four-story, low-pitch gable-roof gymnasium' at back, one-story Farewell St section with roof terrace. Main block: 'light grey ashlar granite basement... first floor pale buff polished limestone... second, third, fourth floors pale buff glazed brick with quoined end bays... frieze of blue, yellow, white, green terra-cotta panels envelopes fifth floor... recessed-paneled roof parapet sheathed in copper'; entrance 'central round-arch, flanked by similar round-arch windows'; gym 'three high round-arch windows... row of five double-hung below... diamond pattern frieze... cylindrical heating stack'. Photo 1 confirms five-storey buff facade, arched ground floor, terra-cotta frieze band.
Match: Chosen 1a64933c v1 score 90.0 point-in-footprint, area 1170.8m2, triangular 30.7x64.4m block; merged check: footprint is the whole irregular block (front+central+gymnasium+1-storey infill), larger than the c.9,500sqft lot in text, flagged too-big-merged; four documented masses inset within it.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 2.6 HELD): five-bay entrance facade restored (central+flanking round arches proud of limestone/granite bands), polychrome terra-cotta frieze panels blue/yellow/white/green with fifth-floor openings, copper parapet, quoined end bays, inset masses kept within merged footprint."""
import base64, json, math, struct, sys
from pathlib import Path
REF="88003073"; NAME="Army and Navy YMCA"; GERS="1a64933c-bace-406e-acb3-be6c31af1456"
ANG=0; EAVE=17.5; TOTAL=19.0
WALL=[0.78, 0.68, 0.54]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.14, 0.2, 0.26]; TRIM=[0.88, 0.84, 0.76]; TEXTURE="brick"
EXTRA={"brick":[0.55,0.32,0.24],"granite":[0.52,0.52,0.50],"limestone":[0.86,0.80,0.68],"copper":[0.36,0.56,0.49],"terra-blue":[0.25,0.38,0.58],"terra-yellow":[0.82,0.66,0.28],"terra-white":[0.92,0.90,0.84],"terra-green":[0.32,0.55,0.40]}
ANCHOR=(-71.31347995, 41.49055368)
FOOTPRINTS=[
 {'gersId': '1a64933c-bace-406e-acb3-be6c31af1456', 'version': 1, 'outline': [[-71.3132895, 41.4905959], [-71.3134991, 41.4909844], [-71.3136503, 41.4909533], [-71.3135832, 41.490498], [-71.3135534, 41.4904789], [-71.3135738, 41.4904618], [-71.3135711, 41.4904266], [-71.3135316, 41.490402], [-71.3134833, 41.490405], [-71.3134649, 41.4904261], [-71.3134498, 41.4904158], [-71.3132848, 41.4905693], [-71.3133046, 41.4905808], [-71.3132895, 41.4905959]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000e000000882b67ef0cd451c09e06b1d8cbbe4440d474875e10d451c0506caa93d8be44405c38b5d812d451c080aec78ed7be4440cd2445bf11d451c0706072a3c8be44402da3474211d451c064703903c8be44407af8d79711d451c0f977c773c7be444021de848c11d451c0530b804cc6be4440ce10d8e610d451c04ef2237ec5be4440e655421c10d451c0bf654e97c5be4440697c15cf0fd451c06b4d4e48c6be444004fcbf8f0fd451c08938e7f1c5be44405f95b0db0cd451c0f7f58df9cabe4440edabbc2e0dd451c0d305065acbbe4440882b67ef0cd451c09e06b1d8cbbe4440",-71.31347995,41.49055368)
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

    # plan coords: south front v=-16, north gym v=46, west Meeting u=-12
    s.walls(-8,7,-16,0,0,17.5); s.box(-8.3,7.3,-16.3,0.3,17.5,18.1,mat="roof")
    s.walls(-12,2,0,30,0,17.5); s.box(-12.3,2.3,-0.3,30.3,17.5,18.1,mat="roof")
    s.walls(-13,0,30,46,0,13.0); s.roof_gable(-13,0,30,46,13.0,15.5,axis="v")
    s.walls(2,13,-9,13,0,4.6); s.box(1.7,13.3,-9.3,13.3,4.6,5.0,mat="roof")  # 1-storey Farewell infill/terrace
    s.cyl(-8.6,-11,2.6,0,4.8,mat="trim",seg=8)  # polygonal limestone bay, west
    # stage-2 identity/openings
    s.win(((-8,-16),(7,-16)),(0+8)/15,2.0,0.35,5.7,"arch")  # central round-arch entrance
    for u in (-3.4,3.4): s.win(((-8,-16),(7,-16)),(u+8)/15,1.8,0.9,5.5,"arch")  # flanking round-arch windows
    for u in (-6.3,6.0): s.win(((-8,-16),(7,-16)),(u+8)/15,1.25,1.1,5.2,"arch")  # outer bays, five-bay facade
    for fl in range(4):
        h0=6.6+fl*2.85
        for u in (-6,-3.4,-0.6,2.2,5.4): s.win(((-8,-16),(7,-16)),(u+8)/15,1.05 if abs(u)>4 else 0.85,h0,h0+1.95)
    for fl in range(4):
        h0=6.6+fl*2.85
        for v in (5,11,17,23,28): s.win(((-12,30),(-12,0)),(30-v)/30,1.1,h0,h0+2.1)
        for v in (-12,-6): s.win(((-8,0),(-8,-16)),(0-v)/16,1.1,h0,h0+2.1)
    for v in (34,38,42):
        s.win(((-13,46),(-13,30)),(46-v)/16,1.7,7.6,11.8,"arch"); s.win(((0,30),(0,46)),(v-30)/16,1.7,7.6,11.8,"arch")
    for v in (33,36,38,40,43):
        s.win(((-13,46),(-13,30)),(46-v)/16,1.0,2.2,5.2); s.win(((0,30),(0,46)),(v-30)/16,1.0,2.2,5.2)
    for u in (4,7,10): s.win(((2,-9),(13,-9)),(u-2)/11,1.8,1.0,4.0,"arch")
    for v in (-4,2,8): s.win(((13,-9),(13,13)),(v+9)/22,1.6,1.0,4.0,"arch")
    s.win(((-13,46),(0,46)),0.5,1.6,8.5,12.0,"arch")
    # stage-3 materials/refinement
    s.band(-8,7,-16,0,0,1.3,mat="granite",off=0.03)  # grey ashlar granite basement, behind proud arches
    s.band(-8,7,-16,0,1.3,6.1,mat="limestone",off=0.02)  # pale buff limestone first floor
    s.band(-12,2,0,30,0,1.3,mat="granite",off=0.03); s.band(-12,2,0,30,1.3,6.1,mat="limestone",off=0.02)
    _terra=["terra-blue","terra-yellow","terra-white","terra-green"]
    for i,u in enumerate((-6.9,-4.7,-1.9,0.9,3.7,6.2)):  # polychrome terra-cotta frieze panels between 5th-floor openings
        panel_seg(s,((-8,-16),(7,-16)),(u+8)/15,1.15,15.35,17.35,_terra[i%4],0.045)
    for i in range(10): panel_seg(s,((-8,-16),(7,-16)),(i+0.5)/10,1.25,17.18,17.48,_terra[i%4],0.045)
    for i,v in enumerate((2,8,14,20,26)):
        panel_seg(s,((-12,30),(-12,0)),(30-v)/30,2.2,15.35,17.35,_terra[i%4],0.045)
    s.band(-8,7,-16,0,17.5,18.7,mat="copper",off=0.04)  # copper-sheathed parapet, not black
    s.band(-12,2,0,30,17.5,18.7,mat="copper",off=0.04)
    s.band(-13,0,30,46,11.9,12.9,mat="terra-yellow",off=0.03)  # gym diamond frieze band
    for u in (-8,7):  # quoined end bays: alternating limestone blocks
        for i in range(9):
            hh=6.3+i*1.02; s.box(u-0.42,u+0.42,-16.28,-15.68,hh,hh+0.52,mat="limestone")
    s.cyl(-11.8,44.5,0.85,13.5,19.5,mat="brick",seg=12)  # cylindrical heating stack NW gym
    # stage-7: fenestrate side/rear masses (no blank tan slabs)
    for fl in range(4):
        h0=6.6+fl*2.85
        for v in (-12,-6): s.win(((7,-16),(7,0)),(v+16)/16,1.1,h0,h0+2.1)  # east, front mass
        for v in (5,11,17,23,28): s.win(((2,0),(2,30)),v/30,1.1,h0,h0+2.1)  # east, central mass
        for u in (-9,-5,-1): s.win(((-12,30),(2,30)),(u+12)/14,1.1,h0,h0+2.1)  # rear, central mass
    for v in (-12,-6): s.win(((7,-16),(7,0)),(v+16)/16,1.3,1.1,5.2,"arch")
    for v in (17,23,28): s.win(((2,0),(2,30)),v/30,1.3,1.1,5.2,"arch")
    for u in (-9,-5,-1): s.win(((-12,30),(2,30)),(u+12)/14,1.3,1.1,5.2,"arch")
    for u in (-10,-6.5,-3): s.win(((-13,46),(0,46)),(u+13)/13,1.0,2.2,5.2)  # gym rear row
    s.band(2,13,-9,13,0,1.3,mat="granite",off=0.03)  # infill granite basement
    # stage-7: enveloping polychrome terra-cotta frieze band, all elevations,
    # continuous terra-white ground behind proud fifth-floor glazing + colour panels
    for (u0,u1,v0,v1) in ((-8,7,-16,0),(-12,2,0,30)):
        s.band(u0,u1,v0,v1,15.15,17.45,mat="terra-white",off=0.025)
    _segs=[((-8,-16),(7,-16)),((7,-16),(7,0)),((7,0),(-8,0)),((-8,0),(-8,-16)),
           ((-12,0),(2,0)),((2,0),(2,30)),((2,30),(-12,30)),((-12,30),(-12,0))]
    for seg in _segs:
        L=_L(seg); n=max(3,int(L/2.6))
        for i in range(n):
            panel_seg(s,seg,(i+0.5)/n,1.5,15.45,17.15,_terra[i%4],0.04)
            panel_seg(s,seg,(i+0.5)/n,1.5,17.18,17.44,_terra[(i+2)%4],0.04)
    for i in range(12):  # gym diamond frieze motifs over band
        panel_seg(s,((-13,46),(-13,30)),(i+0.5)/12,0.55,12.15,12.7,_terra[i%4],0.05)
        panel_seg(s,((0,30),(0,46)),(i+0.5)/12,0.55,12.15,12.7,_terra[(i+1)%4],0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Five storeys eave 17.5m parapet 19.0m; gymnasium four storeys to gable 15.5m; Overture h12.1 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
