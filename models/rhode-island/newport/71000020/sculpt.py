#!/usr/bin/env python3
"""Clarke Street Meeting House (71000020), Newport, Newport County, RI.
Evidence: 1735 Cotton Palmer: '62 feet long 42 broad 26 between joints with a proper and proportionate spire'; 'simple, gabled, clapboarded rectangle with a tower and spire partially indented in the east gable end'; seven bays along sides, four in ends, entrance originally north side. 1847 Central Baptist: 'lengthening the house to ninety-three feet and enclosing the tower in the body of the church... added Greek Revival exterior detail... spire remained... wings added 1874-75... spire taken down in 1946'. Photos: pedimented Greek Revival east front to Clarke St, square tower stage above roof with small finial, tall sash side windows, clapboard, stone base.
Match: REASSIGNED provisional: top candidate d1907ab0 'JPT Film & Events Center' (score 90, point-in, 530.4m2) REJECTED - same footprint also point-claimed by Newport Artillery Armory 72000029 (23 Clarke St); it is the theatre building north at Touro corner, not the meeting house (13-17 Clarke) nor the armory (Artillery Company museum footprint further south in pool). Chosen 84eb9c91 v3 'Central Baptist Church' score 29.6, dist 35.4m, area 541.6m2: Central Baptist is the meeting house's documented 1847-1950 name/owner, plan 29x21m = lengthened 93ft house + wings, between JPT (north) and armory (south) on Clarke St, published coords 41.48944,-71.31417 / 15 Clarke St. NRHP point is misplaced north into JPT.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged HELD), stage-5 judge fix (candidate)."""
import json, math, sys
from pathlib import Path
REF="71000020"; NAME="Clarke Street Meeting House"; GERS="84eb9c91-5442-4ce7-9824-217d20495919"
ANG=-2; EAVE=8.0; TOTAL=17.2
WALL=[0.84, 0.80, 0.70]; ROOF=[0.34, 0.34, 0.36]; ACCENT=[0.12, 0.15, 0.16]; TRIM=[0.92, 0.90, 0.84]; TEXTURE="clapboard"
EXTRA={}  # pale clapboard=wall, white trim, dark roof/stage
ANCHOR=(-71.31376245, 41.48926833)
FOOTPRINTS=[
 {'gersId': '84eb9c91-5442-4ce7-9824-217d20495919', 'version': 3, 'outline': [[-71.3135847, 41.4892009], [-71.31358, 41.4893268], [-71.3136332, 41.4893279], [-71.3136321, 41.4893574], [-71.3138875, 41.4893627], [-71.3138885, 41.4893348], [-71.3139287, 41.4893357], [-71.3139332, 41.489213], [-71.3138986, 41.4892123], [-71.3139, 41.4891759], [-71.313642, 41.4891706], [-71.3136409, 41.489202], [-71.3135847, 41.4892009]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000d000000aac18fc511d451c03e5695229ebe4440802bd9b111d451c03687b542a2be4440263cfc9012d451c09bc2ef4ba2be4440741e5f8c12d451c01e876643a3be4440e3c798bb16d451c0ee30dc6fa3be4440cb85cabf16d451c0b965d185a2be4440a7f1666817d451c0f4215e8da2be44403bc8467b17d451c097e315889ebe4440a75027ea16d451c085a636829ebe4440b98d06f016d451c0e53ede509dbe4440bb29e5b512d451c0159568249dbe4440080c48b112d451c0a391cf2b9ebe4440aac18fc511d451c03e5695229ebe4440",-71.31376245,41.48926833)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.8])  # ~1.8m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6,shed_v_step=1.6)
    def winU(v,u,w,h0,h1,kind="rect",mat="accent"):
        s.win(((u-1.5,v),(u+1.5,v)),0.5,min(w,1.25),h0,h1,kind,mat=mat)
    def winV(u,v,w,h0,h1,kind="rect",mat="accent"):
        s.win(((u,v-1.5),(u,v+1.5)),0.5,min(w,1.25),h0,h1,kind,mat=mat)
    def cap(u0,u1,v0,v1,h,mat="roof"):
        n=max(1,int((u1-u0)/1.6))
        for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat=mat)
    def hip(u0,u1,v0,v1,eave,ridge,inset):
        # panelized hipped roof: segmented slopes along u, triangular ends
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(2,int((u1-u0)/1.6))
        for i in range(n):
            x0,x1=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
            r0=a+(b-a)*i/n; r1=a+(b-a)*(i+1)/n
            s.B.roof_quad("roof",(s.T(x0,v0),eave),(s.T(x1,v0),eave),(s.T(r1,vm),ridge),(s.T(r0,vm),ridge))
            s.B.roof_quad("roof",(s.T(x1,v1),eave),(s.T(x0,v1),eave),(s.T(r0,vm),ridge),(s.T(r1,vm),ridge))
        from sculpt_lib import P
        s.B.g.triangle("roof",P(s.T(u1,v0),eave),P(s.T(u1,v1),eave),P(s.T(b,vm),ridge))
        s.B.g.triangle("roof",P(s.T(u0,v1),eave),P(s.T(u0,v0),eave),P(s.T(a,vm),ridge))
    def mansard(u0,u1,v0,v1,eave,top,inset):
        mid=(eave+top)/2; mi=inset*0.45
        for (h0,i0,h1,i1) in ((eave,0.0,mid,mi),(mid,mi,top,inset)):
            # four sloped faces, segmented along their length
            for (p,q,r,t) in (((u0+i0,v0+i0),(u1-i0,v0+i0),(u1-i1,v0+i1),(u0+i1,v0+i1)),
                              ((u1-i0,v1-i0),(u0+i0,v1-i0),(u0+i1,v1-i1),(u1-i1,v1-i1)),
                              ((u1-i0,v0+i0),(u1-i0,v1-i0),(u1-i1,v1-i1),(u1-i1,v0+i1)),
                              ((u0+i0,v1-i0),(u0+i0,v0+i0),(u0+i1,v0+i1),(u0+i1,v1-i1))):
                nn=max(2,int(math.dist(p,q)/1.6))
                for i in range(nn):
                    def mix(A,Bb,f): return (A[0]+(Bb[0]-A[0])*f,A[1]+(Bb[1]-A[1])*f)
                    s.B.roof_quad("roof",(s.T(*mix(p,q,i/nn)),h0),(s.T(*mix(p,q,(i+1)/nn)),h0),
                                  (s.T(*mix(t,r,(i+1)/nn)),h1),(s.T(*mix(t,r,i/nn)),h1))
        cap(u0+inset,u1-inset,v0+inset,v1-inset,top,mat="roof")
    def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,gmat="wall"):
        # panelized gable roof: slopes segmented both directions for painter sorting
        from sculpt_lib import P as _P
        if axis=="u":
            vm=(v0+v1)/2; nu=max(2,int((u1-u0)/1.6)); nv=4
            for i in range(nu):
                x0,x1=u0-over+(u1-u0+2*over)*i/nu,u0-over+(u1-u0+2*over)*(i+1)/nu
                for j in range(nv):
                    va,vb=v0-over+(vm-v0+over)*j/nv,v0-over+(vm-v0+over)*(j+1)/nv
                    ha,hb=eave+(ridge-eave)*j/nv,eave+(ridge-eave)*(j+1)/nv
                    s.B.roof_quad("roof",(s.T(x0,va),ha),(s.T(x1,va),ha),(s.T(x1,vb),hb),(s.T(x0,vb),hb))
                    wa,wb=v1+over-(v1+over-vm)*j/nv,v1+over-(v1+over-vm)*(j+1)/nv
                    s.B.roof_quad("roof",(s.T(x1,wa),ha),(s.T(x0,wa),ha),(s.T(x0,wb),hb),(s.T(x1,wb),hb))
            for u in (u0,u1):
                for j in range(nv):
                    va,vb=v0+(vm-v0)*j/nv,v0+(vm-v0)*(j+1)/nv
                    ha,hb=eave+(ridge-eave)*j/nv,eave+(ridge-eave)*(j+1)/nv
                    s.B.g.triangle(gmat,_P(s.T(u,va),ha),_P(s.T(u,vb),hb),_P(s.T(u,vm),ridge))
                    wa,wb=v1-(v1-vm)*j/nv,v1-(v1-vm)*(j+1)/nv
                    s.B.g.triangle(gmat,_P(s.T(u,wa),ha),_P(s.T(u,vm),ridge),_P(s.T(u,wb),hb))
        else:
            um=(u0+u1)/2; nv=max(2,int((v1-v0)/1.6)); nu=4
            for i in range(nv):
                y0,y1=v0-over+(v1-v0+2*over)*i/nv,v0-over+(v1-v0+2*over)*(i+1)/nv
                for j in range(nu):
                    ua,ub=u0-over+(um-u0+over)*j/nu,u0-over+(um-u0+over)*(j+1)/nu
                    ha,hb=eave+(ridge-eave)*j/nu,eave+(ridge-eave)*(j+1)/nu
                    s.B.roof_quad("roof",(s.T(ua,y1),ha),(s.T(ua,y0),ha),(s.T(ub,y0),hb),(s.T(ub,y1),hb))
                    wa,wb=u1+over-(u1+over-um)*j/nu,u1+over-(u1+over-um)*(j+1)/nu
                    s.B.roof_quad("roof",(s.T(wa,y0),ha),(s.T(wa,y1),ha),(s.T(wb,y1),hb),(s.T(wb,y0),hb))
            for v in (v0,v1):
                for j in range(nu):
                    ua,ub=u0+(um-u0)*j/nu,u0+(um-u0)*(j+1)/nu
                    ha,hb=eave+(ridge-eave)*j/nu,eave+(ridge-eave)*(j+1)/nu
                    s.B.g.triangle(gmat,_P(s.T(ua,v),ha),_P(s.T(um,v),ridge),_P(s.T(ub,v),hb))
                    wa,wb=u1-(u1-um)*j/nu,u1-(u1-um)*(j+1)/nu
                    s.B.g.triangle(gmat,_P(s.T(wa,v),ha),_P(s.T(wb,v),hb),_P(s.T(um,v),ridge))


    def rq(p,q,r,t,mat="roof",n=None):
        # panelized quad p-q-r-t, each (u,v,h); painter-sorted panels
        nn=n or max(1,int(max(math.dist(p[:2],q[:2]),math.dist(t[:2],r[:2]))/1.6))
        for i in range(nn):
            def mix(A,B,f): return (A[0]+(B[0]-A[0])*f,A[1]+(B[1]-A[1])*f,A[2]+(B[2]-A[2])*f)
            a,b,c,d=mix(p,q,i/nn),mix(p,q,(i+1)/nn),mix(t,r,(i+1)/nn),mix(t,r,i/nn)
            s.B.roof_quad(mat,(s.T(a[0],a[1]),a[2]),(s.T(b[0],b[1]),b[2]),
                          (s.T(c[0],c[1]),c[2]),(s.T(d[0],d[1]),d[2]))
    def braceU(u0,h0,u1,h1,v,mat="accent",w=0.20,t=0.10):
        # diagonal brace strip in the u-h plane at fixed v
        du,dh=u1-u0,h1-h0; L=math.hypot(du,dh) or 1; pu,ph=-dh/L*w/2,du/L*w/2
        for vv in (v-t,v+t):
            rq((u0-pu,vv,h0-ph),(u0+pu,vv,h0+ph),(u1+pu,vv,h1+ph),(u1-pu,vv,h1-ph),mat=mat,n=2)
    def braceV(v0,h0,v1,h1,u,mat="accent",w=0.20,t=0.10):
        # diagonal brace strip in the v-h plane at fixed u
        dv,dh=v1-v0,h1-h0; L=math.hypot(dv,dh) or 1; pv,ph=-dh/L*w/2,dv/L*w/2
        for uu in (u-t,u+t):
            rq((uu,v0-pv,h0-ph),(uu,v0+pv,h0+ph),(uu,v1+pv,h1+ph),(uu,v1-pv,h1-ph),mat=mat,n=2)
    def archU(v,u,w,h0,h1,mat="accent"):
        # wide arch void/glazing on a v=const face, proud of the wall behind
        s.win(((u-w/2-0.6,v),(u+w/2+0.6,v)),0.5,w,h0,h1,"arch",mat=mat)
    def archV(u,v,w,h0,h1,mat="accent"):
        s.win(((u,v-w/2-0.6),(u,v+w/2+0.6)),0.5,w,h0,h1,"arch",mat=mat)

    # u east (east gable front u~15 to Clarke St), v north
    s.walls(-14,15,-7.5,7.5,0,8.0)
    gable(-14,15,-7.5,7.5,8.0,11.6,axis="u",over=0.4)
    # Side wings lowered + shortened (west portion only, lean-to roofs below
    # the tall sash): east bays' tall windows stand clear, west bays read as
    # single tall sash above the wing roof -- no wing clips a window.
    for sgn in (1,-1):
        s.walls(-12,4,min(sgn*7.5,sgn*10.0),max(sgn*7.5,sgn*10.0),0,4.0)
        rq((-12.2,sgn*7.3,4.7),(4.2,sgn*7.3,4.7),(4.2,sgn*10.3,3.9),(-12.2,sgn*10.3,3.9))
        from sculpt_lib import P as _P
        for u in (-12,4):
            s.B.g.triangle("wall",_P(s.T(u,sgn*7.5),4.0),_P(s.T(u,sgn*10.0),4.0),
                           _P(s.T(u,sgn*7.5),4.7))
        for u in (-9,-5,-1,3): winU(sgn*10.08,u,1.2,1.2,3.4)
    # Square tower stage (dark shingled, as photographed) + small octagonal
    # spire/finial on a flat cap with corner pinnacles -- not a pyramid cap.
    s.walls(9.5,13.5,-2.2,2.2,8.0,13.8,mat="roof")
    s.box(9.2,13.8,-2.5,2.5,13.8,14.05,mat="trim")
    for (u,v) in ((9.5,-2.2),(9.5,2.2),(13.5,-2.2),(13.5,2.2)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,14.05,14.75,mat="trim")
        s.cone(u,v,0.24,14.75,15.25,mat="roof",seg=8)
    s.cyl(11.5,0,1.05,14.05,14.55,mat="roof",seg=8)    # octagonal spire base
    s.cone(11.5,0,1.15,14.55,16.55,mat="roof",seg=8)   # small spire
    s.cyl(11.5,0,0.09,16.55,17.2,mat="trim",seg=8)     # finial
    s.cyl(11.5,0,0.22,16.7,16.95,mat="trim",seg=8)
    s.box(14.6,15.6,-6.5,6.5,0,0.7,mat="trim")          # east entrance platform

    # Greek Revival east front: pediment, pilasters, centre window, side doors
    winV(15.08,0,1.7,3.2,7.2); winV(15.08,0,1.2,8.7,10.5)
    braceV(-7.5,8.05,0,11.45,u=15.28,mat="trim",w=0.28)
    braceV(7.5,8.05,0,11.45,u=15.28,mat="trim",w=0.28)
    for v in (-4.2,4.2):
        winV(15.08,v,1.4,0.7,3.3,kind="door")
        s.box(14.9,15.45,v-1.05,v+1.05,3.45,3.75,mat="trim")  # door entablature
        winV(15.08,v,1.35,4.3,6.9)
        s.box(14.85,15.3,v-2.0,v-1.55,0,8.0,mat="trim")
        s.box(14.85,15.3,v+1.55,v+2.0,0,8.0,mat="trim")
    s.steps(((15.4,-4.2),(15.4,4.2)),0.5,w=5.0,top=0.7,n=3)
    for u in (-10,-6,-2,2):                            # sash above wing roofs
        winU(7.58,u,1.4,5.1,7.15); winU(-7.58,u,1.4,5.1,7.15)
    for u in (6,10):                                   # full tall sash, clear
        winU(7.58,u,1.45,2.0,7.15); winU(-7.58,u,1.45,2.0,7.15)
    for v in (-4,0,4): winV(-14.08,v,1.45,2.2,6.8)
    winV(-14.08,0,1.2,8.5,10.4)
    winV(13.58,0,1.35,10.2,12.9); winV(9.42,0,1.35,10.2,12.9)   # tower stage
    winU(2.28,11.5,1.35,10.2,12.9); winU(-2.28,11.5,1.35,10.2,12.9)
    s.band(-14,15,-7.5,7.5,0,1.0,mat="roof",off=0.12)  # stone foundation
    s.band(-14,15,-7.5,7.5,7.55,8.05,mat="trim",off=0.20)  # entablature
    s.band(9.5,13.5,-2.2,2.2,13.45,13.85,mat="trim",off=0.16)
    s.band(9.5,13.5,-2.2,2.2,9.7,10.0,mat="trim",off=0.14)
    for v in (-7.5,7.5): s.box(14.8,15.35,v-0.35,v+0.35,0,8.0,mat="trim")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Original spec 62x42ft, 26ft between joints; lengthened to 93ft 1847, tower enclosed, spire taken down 1946 - modelled as photographed: gable eave 8m, square tower stage + truncated spirelet to 15.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # Deterministic exact candidate: catch_value_error + set_bm_root stop
    # write_model's out-of-tree path-reporting crash (file already written)
    # from aborting before the explicit palette below is applied, so a
    # rerun reproduces candidate.gltf byte-for-byte, palette included.
    geom=build().B.g
    ranges={}
    if EXTRA:  # signature colours beyond wall/roof/trim/accent (e.g. clock)
        acc=geom.materials.setdefault("accent",{"positions":[],"normals":[],"uvs":[],"indices":[]})
        for name in EXTRA:
            b=geom.materials.pop(name,None)
            if not b: continue
            start=len(acc["indices"])//3; off=len(acc["positions"])//3
            acc["positions"]+=b["positions"]; acc["normals"]+=b["normals"]; acc["uvs"]+=b["uvs"]
            acc["indices"]+=[i+off for i in b["indices"]]
            ranges[name]=(start,len(acc["indices"])//3)
    res=write_model(SPEC,geom,HERE,"candidate",stage=5,
                    texture_from_stage=3,wall_color_from_stage=3,
                    catch_value_error=True,set_bm_root=True)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    if ranges:  # split merged signature triangles into their own material
        import base64,struct
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        acc_idx=[i for i,m in enumerate(d["materials"]) if m["name"]=="accent"][0]
        prim=[pr for pr in d["meshes"][0]["primitives"] if pr["material"]==acc_idx][0]
        ia=d["accessors"][prim["indices"]]; bv=d["bufferViews"][ia["bufferView"]]
        off=bv.get("byteOffset",0)+ia.get("byteOffset",0)
        idx=list(struct.unpack_from(f"<{ia['count']}I",buf,off))
        keep=idx[:]
        for name,(a,b) in sorted(ranges.items(),key=lambda kv:-kv[1][0]):
            del keep[a*3:b*3]
        def add_indices(data):
            while len(buf)%4: buf.append(0)
            o=len(buf); buf.extend(struct.pack(f"<{len(data)}I",*data))
            d["bufferViews"].append({"buffer":0,"byteOffset":o,"byteLength":4*len(data),"target":34963})
            d["accessors"].append({"bufferView":len(d["bufferViews"])-1,"componentType":5125,
                                   "count":len(data),"type":"SCALAR"})
            return len(d["accessors"])-1
        prim["indices"]=add_indices(keep)
        for name,(a,b) in ranges.items():
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name]+[1],
                                        "roughnessFactor":0.6,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append(
                {"attributes":dict(prim["attributes"]),
                 "indices":add_indices(idx[a*3:b*3]),"material":len(d["materials"])-1})
        d["buffers"][0]["byteLength"]=len(buf)
        d["buffers"][0]["uri"]=("data:application/octet-stream;base64,"
                                +base64.b64encode(bytes(buf)).decode())
    d.setdefault("extras",{})["stage"]=5
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
