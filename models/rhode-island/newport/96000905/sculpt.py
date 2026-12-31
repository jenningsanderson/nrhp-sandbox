#!/usr/bin/env python3
"""Hoppin, Hamilton, House (96000905), Middletown, Newport County, RI.
Evidence: Nomination: 'substantial three-story wood framed transitional Italianate-Stick, Richard Upjohn 1856; 49x52ft, full basement, low hipped roof, three interior chimneys; main three-bay facade central entry overlaid by Italianate arcaded open porch with spooled railing raised 30in; two symmetrical one-story bow-fronted window bays flank main elevation capped by spool balustrades; rear one-story 19x34ft addition; heavy vertical chamfered timbering/corner posts, horizontal string courses at heads/sills/floors, clapboard panels floors 1-2, third floor diagonal cross timbering + board-and-batten, bracketed cornice deep overhang; ground floor two long 6/6 windows flank paired paneled doors, stained glass transom'. Photo detail confirms arcaded porch columns, spool/X balustrades, timbered panels.
Match: Chosen named 'Hamilton Hoppin House' 73df8126 v3 score 46.9 name-sim 0.67, dist 9.7m, area 309.3m2; documented 49x52ft main (237m2) + 19x34ft rear addition (60m2) = c.297m2 convergence; outline is coarse/merged (8 pts), documented masses inset.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 11 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.4 HELD): bow bays glazed with curved sash + spool balustrade caps, third-floor diagonal cross-timbering front+sides, paired doors/stained transom legible, finer porch spool/X railing, brick chimneys/basement."""
import base64, json, math, struct, sys
from pathlib import Path
REF="96000905"; NAME="Hoppin, Hamilton, House"; GERS="73df8126-9389-4ceb-89fd-6789f5524dc4"
ANG=11; EAVE=10.6; TOTAL=13.4
WALL=[0.72, 0.64, 0.52]; ROOF=[0.34, 0.32, 0.3]; ACCENT=[0.15, 0.18, 0.21]; TRIM=[0.42, 0.3, 0.2]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.30,0.22],"stained":[0.38,0.48,0.58]}
ANCHOR=(-71.29754737, 41.50646850)
FOOTPRINTS=[
 {'gersId': '73df8126-9389-4ceb-89fd-6789f5524dc4', 'version': 3, 'outline': [[-71.2976107, 41.5065148], [-71.2976822, 41.5065036], [-71.2976377, 41.5063443], [-71.2974333, 41.5063763], [-71.2974615, 41.5064772], [-71.2974778, 41.5065356], [-71.2975284, 41.5065277], [-71.2976107, 41.5065148]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000800000024dcbf0d0cd351c051781a7ad5c044407c66a4390dd351c034a7261cd5c04440a0e3fe7e0cd351c00d82d8e3cfc04440720fae2509d351c018fc47f0d0c044406c94f59b09d351c0b715b13ed4c044404e9253e009d351c03f219628d6c0444066e88eb40ad351c0510251e6d5c0444024dcbf0d0cd351c051781a7ad5c04440",-71.29754737,41.50646850)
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

    # u along south facade, v north rear; main 15x15.8m, rear addition north
    s.walls(-7.5,7.5,-7,8,0,10.6); s.roof_hip(-7.5,7.5,-7,8,10.6,13.4,4.2)
    s.walls(-5,5,8,13.5,0,3.6); s.roof_hip(-5,5,8,13.5,3.6,5.4,2.2)  # rear 1-storey addition
    s.cyl(-5.6,-7.6,2.1,0,3.9,seg=14); s.cyl(5.6,-7.6,2.1,0,3.9,seg=14)  # bow-fronted bays
    s.box(-7.7,-3.5,-9.9,-5.5,3.9,4.25,mat="trim"); s.box(3.5,7.7,-9.9,-5.5,3.9,4.25,mat="trim")
    # stage-2 identity/openings
    for u in (-5.6,5.6):
        for deg in (-52,-26,0,26,52): arcwin(s,u,-7.6,2.18,deg,0.85,3.45,w=0.92)  # curved bow-bay sash
        for deg in (-52,-26,0,26,52):  # spool balustrade cap on bow
            d=math.radians(deg); s.column(u+2.05*math.sin(d),-7.6-2.05*math.cos(d),4.25,5.05,r=0.055)
        s.rail(((u-1.9,-9.35),(u+1.9,-9.35)),4.3,5.1,n=13)
        s.win(((-7.5,-7),(7.5,-7)),(u+7.5)/15,1.25,4.7,7.3); s.win(((-7.5,-7),(7.5,-7)),(u+7.5)/15,1.05,8.2,10.0)
    s.win(((-7.5,-7),(7.5,-7)),0.5,1.7,0.5,3.15,"door")  # paired panelled doors
    panel_seg(s,((-7.5,-7),(7.5,-7)),0.5,1.7,3.22,3.72,"stained",0.08)  # stained-glass transom
    bars(s,((-7.5,-7),(7.5,-7)),0.5,1.7,3.22,3.72,nv=3,nh=1); s.win(((-7.5,-7),(7.5,-7)),0.5,1.25,4.7,7.3); s.win(((-7.5,-7),(7.5,-7)),0.5,1.05,8.2,10.0)
    # arcaded open porch centre-south, two levels of columns/balustrade
    s.box(-3.4,3.4,-10.2,-7,0,0.75,mat="trim"); s.box(-3.4,3.4,-10.2,-7,3.95,4.3,mat="trim"); s.box(-3.4,3.4,-10.2,-7,7.45,7.8,mat="trim")
    for u in (-3.1,-1.05,1.05,3.1):
        s.column(u,-9.9,0.75,3.95,r=0.16); s.column(u,-9.9,4.3,7.45,r=0.13)
    for u in (-2.05,0,2.05):
        s.win(((-3.4,-10.05),(3.4,-10.05)),(u+3.4)/6.8,1.65,1.0,3.85,"arch")
    s.rail(((-3.4,-10.0),(3.4,-10.0)),4.35,5.15,n=25)
    for t in (0.18,0.5,0.82): diag(s,((-3.4,-10.0),(3.4,-10.0)),t,1.9,4.4,5.1)  # porch X railing
    for v in (-4,0,4):
        for h0,h1 in [(0.9,3.4),(4.7,7.3),(8.2,10.0)]:
            s.win(((7.5,-7),(7.5,8)),(v+7)/15,1.15,h0,h1); s.win(((-7.5,8),(-7.5,-7)),(8-v)/15,1.15,h0,h1)
    for u in (-4,0,4): s.win(((7.5,8),(-7.5,8)),(7.5-u)/15,1.15,4.7,7.3)
    for u in (-3,0,3): s.win(((-5,13.5),(5,13.5)),(u+5)/10,1.2,1.0,3.1)
    # stage-3 materials/refinement
    s.band(-7.5,7.5,-7,8,0,0.85,mat="brick",off=0.05)  # brick basement
    for u in (-6.6,-3.9,3.9,6.6): diag(s,((-7.5,-7),(7.5,-7)),(u+7.5)/15,1.7,7.85,10.05)  # 3rd-floor cross-timbering, front
    for v in (-5.6,-1.9,1.9,5.6):
        diag(s,((7.5,-7),(7.5,8)),(v+7)/15,1.7,7.85,10.05); diag(s,((-7.5,8),(-7.5,-7)),(8-v)/15,1.7,7.85,10.05)
    for h in (3.85,7.45,10.15): s.band(-7.5,7.5,-7,8,h,h+0.38,mat="trim",off=0.13)  # string courses
    for u in (-7.5,-2.6,2.6,7.5): s.box(u-0.2,u+0.2,-7.22,-6.88,0.85,10.6,mat="trim")  # heavy vertical timbering front
    for v in (-7,8):
        for u in (-7.5,7.5): s.box(u-0.24,u+0.24,v-0.24,v+0.24,0.85,10.6,mat="trim")
    s.brackets(((-7.5,-7),(7.5,-7)),10.35,n=15)
    for u,v in [(-4,2),(0,5),(4,1)]: s.chimney(u,v,11.8,14.2,w=0.9,mat="brick")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three storeys eave 10.6m, low hip ridge 13.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=5,texture_from_stage=3,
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
