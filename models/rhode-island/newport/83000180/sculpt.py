#!/usr/bin/env python3
"""Mawdsley, Capt. John, House (83000180), Newport, Newport County, RI.
Evidence: Nomination: 'two-and-one-half-story, five-bay-wide, clapboarded house capped by a gable-on-hip roof... rests on a fieldstone foundation and faces west'; c.1750-60 shell incorporating c.1680 rear house, two brick interior chimneys, 'modillion-and-dentil cornice, broken-out above the second-story windows, and panelled corner boards'; front 'two triangularly-pedimented dormers, flanking a middle dormer with broken-scroll pediment'; doorway c.1795 'leaded fanlight... broken pediment supported on applied, fluted columns', marble front steps, eight-panelled door. Photos are interiors (parlor/stair), exterior from text.
Match: Assumptive: nearest candidate 8aea6324 v3 score 25.6, dist 14.4m, area 102.7m2 (<=25m convergence, no name/address evidence in Overture); next candidates 24.3/15.7m and 23.3/16.7m are similar houses, so identity is flagged unsure-match, not confident. Plan 12.6x12.4m fits a five-bay 2.5-storey house with rear section.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 78 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 2.9 HELD): full pedimented dormer bodies with sash at eave, true intersecting gable-on-hip without blank band, brick chimneys, grey-brown fieldstone foundation; identity UNSURE kept, no GERS change."""
import base64, json, math, struct, sys
from pathlib import Path
REF="83000180"; NAME="Mawdsley, Capt. John, House"; GERS="8aea6324-9dbf-42e7-ba6a-4530d563824b"
ANG=78; EAVE=6.8; TOTAL=10.2
WALL=[0.88, 0.84, 0.74]; ROOF=[0.32, 0.3, 0.28]; ACCENT=[0.13, 0.17, 0.21]; TRIM=[0.95, 0.93, 0.88]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.27,0.20],"fieldstone":[0.52,0.48,0.42]}
ANCHOR=(-71.31156544, 41.48436531)
FOOTPRINTS=[
 {'gersId': '8aea6324-9dbf-42e7-ba6a-4530d563824b', 'version': 3, 'outline': [[-71.3115256, 41.4843366], [-71.3115015, 41.4844196], [-71.3116274, 41.4844401], [-71.3116516, 41.4843567], [-71.3115609, 41.4843419], [-71.3115631, 41.484334], [-71.311528, 41.4843283], [-71.3115256, 41.4843366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000800000079f71109f0d351c0bfa0e0bdfebd4440ebc9fca3efd351c04dc5217601be444067e20cb4f1d351c07c2f192202be4440c06f8d19f2d351c09b0c7d66ffbd4440970d219df0d351c08f4a56eafebd4440fc485ba6f0d351c0a12b11a8febd444073f22213f0d351c07e834078febd444079f71109f0d351c0bfa0e0bdfebd4440",-71.31156544,41.48436531)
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

    # u north along west facade, v west (front v=+5, rear v=-5)
    s.walls(-6,6,-5,5,0,6.8); s.roof_hip(-6,6,-5,5,6.8,8.8,3.4)
    s.roof_gable(-3.2,3.2,-2.4,2.4,8.5,10.2,axis="u")  # true intersecting gable over hip, no blank band
    s.band(-3.2,3.2,-2.4,2.4,8.42,8.62,mat="trim",off=0.05)  # gable-base cornice detail
    # stage-2 identity/openings
    for u in (-4.8,-2.4,2.4,4.8):
        s.win(((-6,5),(6,5)),(u+6)/12,1.0,1.2,3.25); s.win(((-6,5),(6,5)),(u+6)/12,1.0,4.05,5.95)
        bars(s,((-6,5),(6,5)),(u+6)/12,1.0,1.2,3.25); bars(s,((-6,5),(6,5)),(u+6)/12,1.0,4.05,5.95)
    s.win(((-6,5),(6,5)),0.5,1.25,0.35,2.9,"door"); s.win(((-6,5),(6,5)),0.5,1.5,2.95,3.55,"arch")
    s.steps(((-6,5),(6,5)),0.5,w=2.2,top=0.35,n=3)
    for du in (-0.95,0.95): s.column(du,5.35,0.3,3.7,r=0.11)
    s.box(-1.35,1.35,5.05,5.6,3.7,4.05,mat="trim")  # broken-pediment entablature block
    for u in (-3.6,3.6):
        s.dormer(u,4.82,"N",6.35,w=1.4,h=1.85,depth=2.3)  # full triangular-pedimented dormer body at eave
        tri_seg(s,((-6,5),(6,5)),(u+6)/12,1.55,8.28,8.85,"trim",0.10)
    s.dormer(0,4.82,"N",6.35,w=1.55,h=2.0,depth=2.3)  # centre broken-scroll dormer body
    for du in (-0.62,0.62): s.box(du-0.16,du+0.16,4.55,4.95,8.42,8.78,mat="trim")  # scroll blocks
    s.cyl(0,4.75,0.13,8.55,9.05,mat="trim",seg=8)  # centre finial
    for v in (-3,0,3):
        s.win(((6,-5),(6,5)),(v+5)/10,1.0,1.2,3.3); s.win(((6,-5),(6,5)),(v+5)/10,1.0,4.1,6.0)
        s.win(((-6,5),(-6,-5)),(5-v)/10,1.0,1.2,3.3); s.win(((-6,5),(-6,-5)),(5-v)/10,1.0,4.1,6.0)
    for u in (-4,-1.4,1.4,4):
        s.win(((6,-5),(-6,-5)),(6-u)/12,1.0,1.45,3.45); s.win(((6,-5),(-6,-5)),(6-u)/12,1.0,4.1,6.0)
    # stage-3 materials/refinement
    s.band(-6,6,-5,5,0,0.75,mat="fieldstone",off=0.05)  # grey-brown fieldstone foundation
    s.band(-6,6,-5,5,6.45,6.85,mat="trim",off=0.18)  # modillion/dentil cornice
    s.brackets(((-6,5),(6,5)),6.45,n=18)
    for u in (-6,6):
        for v in (-5,5): s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.75,6.45,mat="trim")
    s.chimney(-2.8,0,8.4,11.0,w=0.95,mat="brick"); s.chimney(2.8,0,8.4,11.0,w=0.95,mat="brick")
    # stage-7 polish (identity UNSURE kept, no GERS change): opening trim/features
    for u in (-4.8,-2.4,2.4,4.8):  # lintels + sills, front five bays, both floors
        for h0,h1 in ((1.2,3.25),(4.05,5.95)):
            panel_seg(s,((-6,5),(6,5)),(u+6)/12,1.24,h1,h1+0.16,"trim",0.08)
            panel_seg(s,((-6,5),(6,5)),(u+6)/12,1.24,h0-0.14,h0,"trim",0.08)
    diag(s,((-6,5),(6,5)),0.5,1.5,2.95,3.55)  # leaded fanlight radial glazing bars
    bars(s,((-6,5),(6,5)),0.5,1.25,0.35,2.9,nv=1,nh=3)  # eight-panel door divisions
    for u in (-3.6,0,3.6):  # dormer sash bars on dormer faces
        bars(s,((-6,5.02),(6,5.02)),(u+6)/12,0.85,6.6,7.9,nv=2,nh=3)
    for u in (-6,6):  # panelled corner-board grooves
        for v in (-5,5):
            for h in (1.6,2.8,4.0,5.2): s.box(u-0.20,u+0.20,v-0.20,v+0.20,h,h+0.09,mat="trim")
    for v in (-3,0,3):  # side sash bars to match front regularity
        bars(s,((6,-5),(6,5)),(v+5)/10,1.0,1.2,3.3); bars(s,((-6,5),(-6,-5)),(5-v)/10,1.0,4.1,6.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5 storeys: eave 6.8m, gable-on-hip ridge 10.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
