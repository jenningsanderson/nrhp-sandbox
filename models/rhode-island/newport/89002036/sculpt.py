#!/usr/bin/env python3
"""Witherbee School (89002036), Middletown, Newport County, RI.
Evidence: Nomination: '1-1/2-story, small (25 x 42'), gable-roofed schoolhouse... 3 by 3 bays... decoratively cut cedar shingles... deep basement of mortared rubblestone... ridge runs north and south; southern gable-end forms entrance front. Standing forward are a 1-story projecting bay and a tower, with connecting portico. Projection topped by pediment mirroring end gable. Tower two stories, intended to hold a bell... classroom walls west, north, east each two windows... bands of plain cedar shingles alternate with roundcut... attic gable ends half round windows.' Photo 1 south front: tower left with steep pyramid roof and louvered openings, pedimented projecting bay right, portico centre, patterned shingles, chimney behind.
Match: Chosen named 'Witherbee School' 7e260e2e v2 score 54.0 name-sim 1.00, dist 11.0m, area 109.5m2, plan 8.5x13.3m matching documented 25x42ft (7.6x12.8m) plus tower/bay. Nearer unnamed e82840d1 36.6/3.4m area 159.7m2 rejected: too large/merged and unnamed vs name-exact size-convergent footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 19 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.3 HELD): paired louvered tower openings front+sides, bay pediment mirroring end gable, arched entrance treatment, shingle bands toned to alternating plain/round-cut cedar (not white), brick chimney, stone-grey basement."""
import base64, json, math, struct, sys
from pathlib import Path
REF="89002036"; NAME="Witherbee School"; GERS="7e260e2e-6f31-4cdc-85de-2beef554c813"
ANG=19; EAVE=4.9; TOTAL=8.6
WALL=[0.86, 0.8, 0.68]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.13, 0.17, 0.21]; TRIM=[0.94, 0.92, 0.86]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.27,0.20],"stone":[0.55,0.52,0.47],"shingle-alt":[0.70,0.62,0.50]}
ANCHOR=(-71.28891820, 41.50643460)
FOOTPRINTS=[
 {'gersId': '7e260e2e-6f31-4cdc-85de-2beef554c813', 'version': 2, 'outline': [[-71.2888449, 41.5063899], [-71.2888966, 41.5065035], [-71.2889915, 41.5064793], [-71.2889398, 41.5063657], [-71.2888449, 41.5063899]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000500000073c7516f7cd251c02ac35d62d1c044403d3b2a487dd251c09fe74f1bd5c044409b5434d67ed251c0edcc4e50d4c04440d1e05bfd7dd251c078a85c97d0c0444073c7516f7cd251c02ac35d62d1c04440",-71.28891820,41.50643460)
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

    # u across south front, v north rear; tower west (u<0), projecting bay east
    s.walls(-3.8,3.8,-6.4,6.4,0,4.9); s.roof_gable(-3.8,3.8,-6.4,6.4,4.9,8.6,axis="v")
    s.walls(-4.6,-1.9,-8.6,-5.6,0,7.0); s.pyramid(-3.25,-7.1,1.65,1.85,7.0,10.4)  # bell tower
    s.walls(1.2,4.4,-8.4,-5.8,0,3.9); s.roof_gable(1.2,4.4,-8.4,-5.8,3.9,5.9,axis="v")  # pedimented projecting bay
    # stage-2 identity/openings
    s.win(((-3.8,-6.4),(3.8,-6.4)),0.5,1.15,0.35,2.85,"door")
    s.win(((-4.6,-8.6),(-1.9,-8.6)),0.5,1.05,1.1,3.1)
    for du in (-0.62,0.62):  # paired louvered bell openings, tower front
        s.win(((-4.6,-8.6),(-1.9,-8.6)),0.5+du/2.7,0.72,4.85,6.65,"arch")
        louvre(s,((-4.6,-8.6),(-1.9,-8.6)),0.5+du/2.7,0.6,5.0,6.45)
    for seg in (((-4.6,-5.6),(-4.6,-8.6)),((-1.9,-8.6),(-1.9,-5.6))):  # tower side louvres
        s.win(seg,0.5,0.85,4.85,6.65,"arch"); louvre(s,seg,0.5,0.72,5.0,6.45)
    s.win(((1.2,-8.4),(4.4,-8.4)),0.5,1.35,1.0,3.3)
    tri_seg(s,((1.2,-8.4),(4.4,-8.4)),0.5,3.1,3.95,5.75,"trim",0.06)  # bay pediment mirroring end gable
    tri_seg(s,((1.2,-8.4),(4.4,-8.4)),0.5,2.55,4.05,5.45,"wall",0.09)
    s.win(((1.2,-8.4),(4.4,-8.4)),0.5,0.7,4.25,5.0,"arch")  # pediment lunette
    s.win(((-3.8,-6.4),(3.8,-6.4)),0.5,1.5,2.9,3.75,"arch")  # arched entrance transom treatment
    s.win(((-3.8,-6.4),(3.8,-6.4)),0.5,1.3,5.9,6.9,"arch")  # half-round attic window (arch approx)
    s.win(((3.8,6.4),(-3.8,6.4)),0.5,1.3,5.9,6.9,"arch")
    for v in (-3.2,2.8):
        s.win(((3.8,-6.4),(3.8,6.4)),(v+6.4)/12.8,1.25,1.5,4.1); s.win(((-3.8,6.4),(-3.8,-6.4)),(6.4-v)/12.8,1.25,1.5,4.1)
    for u in (-1.9,1.9): s.win(((3.8,6.4),(-3.8,6.4)),(3.8-u)/7.6,1.25,1.5,4.1)
    # connecting portico between tower and bay
    s.box(-1.9,1.2,-8.7,-6.2,3.15,3.5,mat="roof")
    for u in (-1.7,1.0): s.column(u,-8.45,0,3.15,r=0.11)
    s.steps(((-3.8,-6.4),(3.8,-6.4)),0.5,w=1.9,top=0.35,n=3)
    # stage-3 materials/refinement
    s.band(-3.8,3.8,-6.4,6.4,0,1.0,mat="stone",off=0.05)  # stone-grey rubblestone basement
    s.band(-4.6,-1.9,-8.6,-5.6,0,1.0,mat="stone",off=0.05)
    for h in (1.55,2.35,3.15,3.95): s.band(-3.8,3.8,-6.4,6.4,h,h+0.34,mat="shingle-alt",off=0.03)  # round-cut cedar bands, toned
    for h in (1.55,2.35,3.15,3.95): s.band(-4.6,-1.9,-8.6,-5.6,h,h+0.34,mat="shingle-alt",off=0.03)
    s.band(-4.6,-1.9,-8.6,-5.6,6.65,7.05,mat="trim",off=0.14)
    s.chimney(2.6,3.5,7.2,9.6,w=0.8,mat="brick")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 storeys eave 4.9m, ridge 8.6m, bell tower pyramid to 10.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
