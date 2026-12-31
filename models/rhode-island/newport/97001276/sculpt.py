#!/usr/bin/env python3
"""Bell, Isaac, Jr., House (97001276), Newport, Newport County, RI.
Evidence: NHL nomination: 'built 1881-83 McKim, Mead and White, Shingle Style; red brick first floor, upper floors shingles in wave and diamond patterns; sweeping gables, small-paned windows with stylized fan motifs; Bellevue Ave (east) facade first-and-second-floor porches with slender bamboo supports; main entrance brackets fanciful dolphins; south semi-circular two-story tower; east facade pair of large third-story gables; north one great gable, diamond-pattern shingles; west two dominant gables; granite foundation; porch along south and east, shingled porch roof seamless to rooftop'. Photos: east elevation c.1930 pair of gables/round NE porch, and 1973 NW view south porch, round tower, tall chimney.
Match: Chosen 3c6a3857 v3 score 137.1 point-in-footprint + polygon-overlap 1.00, named 'Isaac Bell House', area 560.3m2. Same GERS/footprint/address as 72000022 Bell, Isaac, House: shared footprint noted, this model sculpted on 97001276 (NHL) nomination evidence alone, one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate); stage-5 fix (judge 3.2 HELD): porches opened (slender bamboo supports, open/glazed bays, shingled porch roofs), round tower/NE porch glazed, red-brick first floor proud-band corrected, diamond/wave shingle bands, fan-motif sash; SHARED-GERS GROUP with 72000022 flagged, not a duplicate."""
import base64, json, math, struct, sys
from pathlib import Path
REF="97001276"; NAME="Bell, Isaac, Jr., House"; GERS="3c6a3857-bae7-4a80-889d-4a3612c313a0"
ANG=-4; EAVE=9.2; TOTAL=14.2
WALL=[0.5, 0.4, 0.32]; ROOF=[0.44, 0.38, 0.32]; ACCENT=[0.15, 0.18, 0.2]; TRIM=[0.56, 0.3, 0.22]; TEXTURE="clapboard"
EXTRA={"brick":[0.56,0.30,0.22],"granite":[0.50,0.50,0.48],"bamboo":[0.74,0.64,0.44],"shingle-dark":[0.40,0.32,0.25],"shingle-light":[0.62,0.52,0.40]}
ANCHOR=(-71.30918914, 41.47944017)
FOOTPRINTS=[
 {'gersId': '3c6a3857-bae7-4a80-889d-4a3612c313a0', 'version': 3, 'outline': [[-71.3090528, 41.4794026], [-71.3090424, 41.4794909], [-71.3090278, 41.4794915], [-71.3090119, 41.4795], [-71.3090011, 41.4795129], [-71.3089993, 41.4795286], [-71.3090035, 41.4795435], [-71.3090177, 41.4795541], [-71.3090345, 41.4795588], [-71.309244, 41.4795725], [-71.3092413, 41.4795955], [-71.309341, 41.4796021], [-71.3093517, 41.479511], [-71.309274, 41.4795059], [-71.309278, 41.4794716], [-71.3092574, 41.4794703], [-71.3092628, 41.4794239], [-71.3092709, 41.4794245], [-71.3092693, 41.4794381], [-71.3093279, 41.479442], [-71.3093307, 41.4794182], [-71.3093128, 41.479417], [-71.3093151, 41.479398], [-71.3093115, 41.4793866], [-71.3093015, 41.4793772], [-71.3092852, 41.4793713], [-71.3092726, 41.4793575], [-71.3092393, 41.4793554], [-71.3092219, 41.4793672], [-71.3092177, 41.4793597], [-71.3092089, 41.4793539], [-71.3091987, 41.4793506], [-71.3091716, 41.4793488], [-71.3091606, 41.4793519], [-71.3091511, 41.4793569], [-71.3091447, 41.4793621], [-71.3090198, 41.4793539], [-71.3090144, 41.4794001], [-71.3090528, 41.4794026]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000270000002f2f6585c7d351c0064f7c105dbd4440f344c659c7d351c0641d33f55fbd444082a3891cc7d351c0e19a3bfa5fbd4440ca24d9d9c6d351c04c37894160bd444065bb8cacc6d351c04cc1bfad60bd444029ffffa4c6d351c0933f733161bd44405fb69db6c6d351c033c170ae61bd4440a6d82cf2c6d351c0d4145c0762bd44407cb5a338c7d351c02741c92e62bd4440fe9e58a7cad351c0cec7b5a162bd4440a484059ccad351c086e7a56263bd4440f793313eccd351c0e54b039a63bd4440919d126bccd351c04089cf9d60bd444033e02c25cbd351c0995e077360bd4440d4d7f335cbd351c02eae4c535fbd4440f2c28cdfcad351c0a0f364485fbd4440a4f732f6cad351c0dcb529c35dbd4440b0462c18cbd351c0593332c85dbd4440094a7611cbd351c06bfa473a5ebd4440628f3f07ccd351c0172aff5a5ebd44408609fe12ccd351c0b80d59935dbd4440fd0eeac7cbd351c0be1248895dbd44402daa8fd1cbd351c048e2e5e95cbd4440b63176c2cbd351c00092448a5cbd4440a4c68498cbd351c05a396a3b5cbd4440c2c82654cbd351c00c12ec095cbd444021a34d1fcbd351c0d1cb28965bbd4440d408a293cad351c09c148b845bbd44403feda64acad351c0366387e75bbd44400a360939cad351c09c429da85bbd444075482014cad351c0e3daf5775bbd4440ce1d58e9c9d351c0b328475c5bbd444087b6ad77c9d351c03cb02d4d5bbd44408d8d8a49c9d351c042e32e675bbd44406f01b221c9d351c0544e20915bbd4440d50eda06c9d351c09038bfbc5bbd444041b4fbfac6d351c0e3daf5775bbd44408e7f55e4c6d351c07d9983fb5cbd44402f2f6585c7d351c0064f7c105dbd4440",-71.30918914,41.47944017)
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

    # u east (Bellevue front u=10), v north; main block + east/south porches, NE round porch, SW round tower
    s.walls(-7,10,-7,12,0,9.2); s.roof_gable(-7,10,-7,12,9.2,13.8,axis="v")
    s.box(10,13.7,-7,12,0,0.35,mat="granite"); s.box(10,13.7,-7,12,3.35,3.65,mat="roof")  # east porch decks, open bays
    s.roof_shed_u(10,14.0,-7.3,12.3,7.0,6.15)  # shingled east porch roof flowing from main wall
    s.box(-7,10,-10.3,-7,0,0.35,mat="granite"); s.roof_shed_v(-7,10,-10.6,-6.7,4.15,5.7)  # south porch, open
    for v in range(-6,13,3):
        s.column(13.45,v,0.35,3.35,r=0.07,mat="bamboo"); s.column(13.45,v,3.65,6.35,r=0.07,mat="bamboo")  # slender bamboo supports, 2 floors
    for u in range(-6,10,3): s.column(u,-10.05,0.35,4.3,r=0.07,mat="bamboo")
    s.rail(((13.45,-7),(13.45,12)),3.7,4.45,n=25); s.rail(((-7,-10.05),(10,-10.05)),0.4,1.15,n=25)
    s.cyl(13.2,11.2,3.0,0,0.4,mat="granite",seg=14); s.cyl(13.2,11.2,2.8,3.35,3.7,mat="roof",seg=14); s.cone(13.2,11.2,3.35,6.4,9.4,seg=14)  # NE rounded porch, open/glazed
    for deg in (20,55,90,125,160):
        arcwin(s,13.2,11.2,2.85,deg,0.7,3.15,w=1.15); arcwin(s,13.2,11.2,2.7,deg,3.95,6.15,w=1.05)
        d=math.radians(deg); s.column(13.2+2.95*math.sin(d),11.2-2.95*math.cos(d),0.35,6.4,r=0.07,mat="bamboo")
    s.cyl(-9.3,-5.3,3.7,0,7.8,seg=14); s.cone(-9.3,-5.3,4.05,7.8,11.0,seg=14)  # SW semi-circular tower/study
    # stage-2 identity/openings
    for vc in (0.5,7.5):  # pair of large east third-storey gables
        s.walls(6.5,10.4,vc-2.7,vc+2.7,7.8,11.2); s.roof_gable(6.5,10.4,vc-2.7,vc+2.7,11.2,14.2,axis="u")
        for dv in (-1.5,0,1.5): s.win(((10.4,vc-2.7),(10.4,vc+2.7)),(dv+2.7)/5.4,1.05,8.6,10.9)
        s.win(((10.4,vc-2.7),(10.4,vc+2.7)),0.5,1.5,11.5,12.5,"arch")  # fan/lunette motif
    for i in range(7):
        v=-5.4+i*2.7; s.win(((10,-7),(10,12)),(v+7)/19,1.25,4.9,7.6)
    for v in (-4.5,-1.5,1.5,8,10.5): s.win(((10,-7),(10,12)),(v+7)/19,1.6,0.55,3.2)  # glazed bays behind open east porch
    for deg in (-110,-75,-40,-5,30):  # south semi-circular tower glazing, two storeys
        arcwin(s,-9.3,-5.3,3.78,deg,0.8,3.3,w=1.15); arcwin(s,-9.3,-5.3,3.78,deg,4.1,6.9,w=1.15)
    for dv in (-1.3,0,1.3): s.win(((10,-7),(10,12)),(5+dv+7)/19,1.1,0.5,3.25)
    s.win(((10,-7),(-7,-7)),0.30,1.45,0.3,2.95,"door")  # south entrance, dolphin brackets stage 3
    for u in (-5,-1,3,7):
        s.win(((10,-7),(-7,-7)),(10-u)/17,1.15,4.9,7.6); s.win(((-7,12),(10,12)),(u+7)/17,1.15,4.9,7.6); s.win(((-7,12),(10,12)),(u+7)/17,1.15,1.0,3.4)
    s.win(((-7,12),(10,12)),0.5,2.2,8.4,11.6)  # north great-gable window bank
    for v in (-4,0,4,8): s.win(((-7,12),(-7,-7)),(12-v)/19,1.15,4.9,7.6)
    # stage-3 materials/refinement
    s.band(-7,10,-7,12,0,3.4,mat="brick",off=0.02)  # red brick first floor, behind proud glazing
    s.band(-7,10,-7,12,0,0.7,mat="granite",off=0.05)  # granite foundation
    for h in (3.4,6.6,9.0): s.band(-7,10,-7,12,h,h+0.28,mat="shingle-dark",off=0.04)  # wooden string cornices
    for h in (5.0,7.7): s.band(-7,10,-7,12,h,h+0.55,mat="shingle-light",off=0.03)  # wave/diamond shingle bands
    for i in range(16):  # diamond shingle motifs, east + south
        v=-6+i*1.15; panel_seg(s,((10,-7),(10,12)),(v+7)/19,0.5,5.12,5.45,"shingle-dark",0.06)
        u=-6+i*1.0; panel_seg(s,((10,-7),(-7,-7)),(10-u)/17,0.5,7.82,8.15,"shingle-dark",0.06)
    for i in range(7):  # fan-motif lunettes over east sash
        v=-5.4+i*2.7; s.win(((10,-7),(10,12)),(v+7)/19,1.05,7.65,8.25,"arch")
    # stage-7 dolphin entrance brackets: curved stacked bodies, snouts, tail flukes
    for cx in (3.55,5.25):
        for i,(dz,dy) in enumerate(((0,0),(0.32,0.16),(0.62,0.38),(0.88,0.66))):
            s.box(cx-0.20,cx+0.20,-7.85+dy,-7.05,2.55+dz,2.85+dz,mat="shingle-light")
        s.cone(cx,-7.95,0.24,2.35,2.75,seg=8)  # dolphin snout/head drop
        s.box(cx-0.42,cx+0.42,-7.30,-7.02,3.42,3.62,mat="shingle-light")  # tail fluke
    s.box(3.2,5.6,-7.55,-7.05,3.55,3.82,mat="shingle-dark")  # bracket cap/entablature
    s.chimney(-2,9,11.6,15.4,w=1.15,mat="brick"); s.chimney(5,-3,11.2,14.8,w=1.05,mat="brick"); s.chimney(-5,2,10.8,14.0,w=0.95,mat="brick")
    # stage-7: true diamond + wave shingle patterning (not just banding)
    for i in range(14):  # diamonds, east upper wall: paired triangles
        v=-5.8+i*1.3
        tri_seg(s,((10,-7),(10,12)),(v+7)/19,0.72,7.95,8.45,"shingle-dark",0.065)
        tri_seg(s,((10,-7),(10,12)),(v+7)/19,0.72,8.95,8.45,"shingle-light",0.065)
    for i in range(13):  # diamonds, south upper wall
        u=-6+i*1.3
        tri_seg(s,((10,-7),(-7,-7)),(10-u)/17,0.72,7.95,8.45,"shingle-dark",0.065)
        tri_seg(s,((10,-7),(-7,-7)),(10-u)/17,0.72,8.95,8.45,"shingle-light",0.065)
    for i in range(11):  # north great-gable diamond field
        u=-5.5+i*1.1
        tri_seg(s,((-7,12),(10,12)),(u+7)/17,0.62,10.1,10.55,"shingle-dark",0.065)
        tri_seg(s,((-7,12),(10,12)),(u+7)/17,0.62,11.0,10.55,"shingle-light",0.065)
    for i in range(18):  # wave/scallop shingle course, east + south, staggered
        v=-6.2+i*1.05; hh=5.95 if i%2 else 6.25
        panel_seg(s,((10,-7),(10,12)),(v+7)/19,0.85,hh,hh+0.34,"shingle-dark",0.06)
        u=-6.2+i*0.95; hh2=6.25 if i%2 else 5.95
        panel_seg(s,((10,-7),(-7,-7)),(10-u)/17,0.85,hh2,hh2+0.34,"shingle-light",0.06)
    # stage-7: south tower glazing legible - brick first floor, string courses,
    # fan lunettes + mullions over both storeys of curved sash
    s.cyl(-9.3,-5.3,3.82,0,3.4,mat="brick",seg=14)
    s.cyl(-9.3,-5.3,3.88,3.4,3.68,mat="shingle-dark",seg=14)
    s.cyl(-9.3,-5.3,3.88,7.35,7.8,mat="shingle-dark",seg=14)
    s.cyl(-9.3,-5.3,3.90,0,0.7,mat="granite",seg=14)
    for deg in (-110,-75,-40,-5,30):
        arcwin(s,-9.3,-5.3,3.92,deg,0.85,3.25,w=1.25)
        arcwin(s,-9.3,-5.3,3.92,deg,4.15,6.85,w=1.25)
    s.box(10,13.4,9.6,12.3,6.15,6.5,mat="roof")  # tie NE round porch roof to main block
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three storeys eave 9.2m, gables 14.2m, tall chimneys above; Overture h6.1 rejected as porch/mean.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
