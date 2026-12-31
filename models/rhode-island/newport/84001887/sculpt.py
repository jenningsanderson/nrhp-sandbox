#!/usr/bin/env python3
"""Bailey Farm (84001887), Middletown, Newport County, RI.
Evidence: Nomination: 'story-and-a-half, center-chimney, frame 18th-century farmhouse whose gable roof was raised and architectural detailing carefully updated in the Greek Revival style in 1838'; 'three bays wide by two deep, clapboarded, broad Greek Revival cornices and return mouldings, channelled corner pilasters... pilasters flanking multi-paned sidelights of the front entrance beneath a flat Greek Revival pediment... 6/6 double hung sash'; outbuildings 'all have gable roofs, covered with shingles'. Photo 1 from north: barn/garages left, white house right behind stone wall.
Match: Chosen named 'Bailey Farm' e7aeff96 v2 score 55.0, polygon-overlap 1.00 + name-sim 1.00, area 126.2m2, 11.2x13.0m; dist 70.7m is to the farm polygon point, not the house. Complex of house+barn+sheds+second house: main Bailey House only modelled, footprint one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.3 HELD): ridge lowered 8.2->7.7m, upper sash in full eave dormer bodies (not flush in roof plane), brick centre chimney, stone foundation, Greek Revival cornice returns + entrance pilasters, 6/6 muntin bars."""
import base64, json, math, struct, sys
from pathlib import Path
REF="84001887"; NAME="Bailey Farm"; GERS="e7aeff96-d8bc-48ac-aa6a-ffdeb8c753be"
ANG=-4; EAVE=4.6; TOTAL=7.2
WALL=[0.92, 0.9, 0.84]; ROOF=[0.44, 0.42, 0.39]; ACCENT=[0.13, 0.17, 0.21]; TRIM=[0.96, 0.95, 0.92]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.27,0.20],"stone":[0.55,0.52,0.47],"shadow":[0.70,0.68,0.61],"shingle-a":[0.50,0.47,0.43],"shingle-b":[0.35,0.33,0.30]}
ANCHOR=(-71.26867587, 41.52129900)
FOOTPRINTS=[
 {'gersId': 'e7aeff96-d8bc-48ac-aa6a-ffdeb8c753be', 'version': 2, 'outline': [[-71.2686188, 41.5213578], [-71.2687427, 41.5213517], [-71.2687329, 41.5212402], [-71.2686091, 41.5212463], [-71.2686188, 41.5213578]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000005000000cf45e80c31d151c0db4136dabbc244407be2941433d151c0649b0aa7bbc24440fe367aeb32d151c0252eb6ffb7c244401dfa38e430d151c09cd4e132b8c24440cf45e80c31d151c0db4136dabbc24440",-71.26867587,41.52129900)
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

    # u east along south front, v north rear; documented house inset in footprint + rear ell
    s.walls(-5,5,-4.5,4.5,0,4.6); s.roof_gable(-5,5,-4.5,4.5,4.6,7.2,axis="u")  # stage-7: lower ridge, roof no longer dominates front
    s.walls(-3.5,1.5,4.5,6.4,0,3.4); s.roof_gable(-3.5,1.5,4.5,6.4,3.4,5.4,axis="u")  # rear ell/kitchen
    # stage-2 identity/openings
    for u in (-3.3,3.3):
        s.win(((-5,-4.5),(5,-4.5)),(u+5)/10,1.05,1.15,3.3); bars(s,((-5,-4.5),(5,-4.5)),(u+5)/10,1.05,1.15,3.3,nv=2,nh=5)  # 6/6 sash
    s.win(((-5,-4.5),(5,-4.5)),0.5,1.2,0.3,2.9,"door")
    for du in (-1.05,1.05): s.win(((-5,-4.5),(5,-4.5)),(du+5)/10,0.5,0.7,2.9)
    # stage-7: unevidenced front dormers REMOVED (no nomination/photo evidence);
    # raised-roof upper storey lit from gable ends (below), eave left clean
    s.box(-1.7,1.7,-5.05,-4.35,3.25,3.62,mat="trim")  # flat Greek Revival pediment
    tri_seg(s,((-5,-4.5),(5,-4.5)),0.5,3.3,3.62,4.15,"trim",0.12)
    for du in (-1.45,1.45): s.box(du-0.17,du+0.17,-4.78,-4.42,0.3,3.3,mat="trim")  # entrance pilasters
    for v in (-2.2,2.2):
        s.win(((5,-4.5),(5,4.5)),(v+4.5)/9,1.05,1.15,3.35); s.win(((-5,4.5),(-5,-4.5)),(4.5-v)/9,1.05,1.15,3.35)
    s.win(((5,-4.5),(5,4.5)),0.5,0.9,5.2,6.7); s.win(((-5,4.5),(-5,-4.5)),0.5,0.9,5.2,6.7)
    for u in (-3.3,0,3.3): s.win(((5,4.5),(-5,4.5)),(5-u)/10,1.0,1.2,3.3)
    s.win(((-3.5,6.4),(1.5,6.4)),0.5,1.0,0.3,2.5,"door")
    # stage-3 materials/refinement
    s.band(-5,5,-4.5,4.5,0,0.65,mat="stone",off=0.05)  # stone-grey foundation
    s.band(-5,5,-4.5,4.5,4.25,4.65,mat="trim",off=0.2)  # broad cornice
    for u in (-5,5):
        for v in (-4.5,4.5): s.box(u-0.2,u+0.2,v-0.2,v+0.2,0.65,4.25,mat="trim")  # channelled corner pilasters
    for u in (-5,5):  # Greek Revival cornice returns on gable ends
        s.box(u-0.22,u+0.22,-4.85,-3.4,4.25,4.68,mat="trim"); s.box(u-0.22,u+0.22,3.4,4.85,4.25,4.68,mat="trim")
    s.chimney(0,0,6.5,8.4,w=1.15,mat="brick")  # brick centre chimney
    # stage-7: gable-end upper sash enlarged with 6/6 bars (documented lighting),
    # rear ell fenestration, entrance sidelight bars, stone foundation kept
    for seg in (((5,-4.5),(5,4.5)),((-5,4.5),(-5,-4.5))):
        bars(s,seg,0.5,0.9,5.2,6.7,nv=2,nh=5)
    for du in (-1.05,1.05): bars(s,((-5,-4.5),(5,-4.5)),(du+5)/10,0.5,0.7,2.9,nv=1,nh=4)
    for u in (-2.6,-0.4): s.win(((-3.5,6.4),(1.5,6.4)),(u+3.5)/5,0.95,1.15,2.9)
    for v in (5.4,): s.win(((1.5,4.5),(1.5,6.4)),0.5,0.9,1.15,2.9); s.win(((-3.5,6.4),(-3.5,4.5)),0.5,0.9,1.15,2.9)
    s.band(-3.5,1.5,4.5,6.4,0,0.55,mat="stone",off=0.05)  # ell stone foundation
    # stage-9: legible channelled pilasters/cornice returns, true 6/6 side
    # sash, shingle-coursed roof (no dormers re-added; ridge stays 7.2 m)
    for seg in (((5,-4.5),(5,4.5)),((-5,4.5),(-5,-4.5))):  # side sash 6/6
        for v in (-2.2,2.2):
            tt=(v+4.5)/9 if seg[0][0]>0 else (4.5-v)/9
            bars(s,seg,tt,1.05,1.15,3.35,nv=2,nh=5)
    for u in (-3.3,0,3.3): bars(s,((5,4.5),(-5,4.5)),(5-u)/10,1.0,1.2,3.3,nv=2,nh=5)  # rear 6/6
    for u in (-2.6,-0.4): bars(s,((-3.5,6.4),(1.5,6.4)),(u+3.5)/5,0.95,1.15,2.9,nv=2,nh=5)
    for u in (-5,5):  # corner pilasters: wider shaft, capital/base, channel grooves
        for v,sg in ((-4.5,-1),(4.5,1)):
            s.box(u-0.27,u+0.27,min(v,v+sg*0.34),max(v,v+sg*0.34),0.65,4.25,mat="trim")
            s.box(u-0.34,u+0.34,min(v,v+sg*0.42),max(v,v+sg*0.42),3.95,4.28,mat="trim")  # capital
            s.box(u-0.34,u+0.34,min(v,v+sg*0.42),max(v,v+sg*0.42),0.60,0.95,mat="trim")  # base
            for gu in (-0.15,0,0.15):  # channelling shadow grooves, front/rear face
                s.box(u+gu-0.028,u+gu+0.028,min(v+sg*0.34,v+sg*0.40),max(v+sg*0.34,v+sg*0.40),1.0,3.9,mat="shadow")
            for gv in (-0.15,0,0.15):  # channelling on gable-end face
                sgx=1 if u>0 else -1
                s.box(min(u+sgx*0.27,u+sgx*0.33),max(u+sgx*0.27,u+sgx*0.33),v+gv-0.028,v+gv+0.028,1.0,3.9,mat="shadow")
    for du in (-1.45,1.45):  # entrance pilaster channelling + capitals
        s.box(du-0.24,du+0.24,-4.86,-4.40,3.05,3.32,mat="trim")
        for gu in (-0.09,0.09):
            s.box(du+gu-0.025,du+gu+0.025,-4.84,-4.76,0.45,3.0,mat="shadow")
    # broad cornice: deeper front/rear fascia, frieze, dentil row, long returns
    for v,sg in ((-4.5,-1),(4.5,1)):
        s.box(-5.38,5.38,min(v+sg*0.48,v-0.05),max(v+sg*0.48,v-0.05),4.30,4.66,mat="trim")
        s.box(-5.30,5.30,min(v+sg*0.34,v-0.05),max(v+sg*0.34,v-0.05),3.98,4.30,mat="trim")
        for i in range(22):  # dentils under cornice
            du=-5.0+i*0.476
            s.box(du-0.11,du+0.11,min(v+sg*0.42,v+sg*0.20),max(v+sg*0.42,v+sg*0.20),4.08,4.30,mat="shadow")
    for u in (-5,5):  # cornice returns wrapping gable ends, stepped
        sgx=1 if u>0 else -1
        for v0,v1 in ((-4.98,-2.55),(2.55,4.98)):
            s.box(min(u,u+sgx*0.40),max(u,u+sgx*0.40),v0,v1,4.30,4.66,mat="trim")
            s.box(min(u,u+sgx*0.30),max(u,u+sgx*0.30),v0+(0.35 if v0<0 else 0),v1-(0 if v0<0 else 0.35),3.98,4.30,mat="trim")
        for sgn in (-1,1):  # rake moulding stepping up gable slope
            for i in range(9):
                f=i/9; vv=sgn*(4.5-4.5*f); hh=4.62+2.52*f
                s.box(min(u,u+sgx*0.34),max(u,u+sgx*0.34),vv-0.30,vv+0.30,hh,hh+0.20,mat="trim")
    # shingle coursing: solid course-line relief boxes on both roof slopes
    # (bands sawtooth under painter sorting; boxes read in any renderer)
    for sgn in (-1,1):
        for i in range(1,7):
            f=i/7; vv=sgn*(4.82-4.82*f); hh=4.58+2.62*f
            s.box(-5.28,5.28,vv-0.07,vv+0.07,hh-0.02,hh+0.07,mat="shingle-b")
            s.box(-5.28,5.28,vv+sgn*0.34-0.05,vv+sgn*0.34+0.05,hh-0.19,hh-0.12,mat="shingle-a")
    s.box(-5.36,5.36,-0.20,0.20,7.16,7.36,mat="shingle-b")  # ridge cap
    for sgn in (-1,1):  # eaves fascia over cornice
        s.box(-5.36,5.36,sgn*4.72,sgn*4.98,4.52,4.74,mat="trim") if sgn>0 else s.box(-5.36,5.36,-4.98,-4.72,4.52,4.74,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5 storeys raised gable: eave 4.6m, ridge 7.2m, brick centre chimney above.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=9,texture_from_stage=5,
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
