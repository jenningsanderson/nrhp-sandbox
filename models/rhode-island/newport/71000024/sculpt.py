#!/usr/bin/env python3
"""Lucas--Johnston House (71000024), Newport, Newport County, RI.
Evidence: 1713/1737: 'house is now square in appearance and has a gable-on-hip roof'; 'on the west, Ionic pedimented doorway and a modillion cornice composed of flat blocks which break out around the windows'; four-over-four rooms, central hallway between two chimneys, east chimney 12'6x11ft base, ceilings 8'9/7'10, rooms 14x16 to 16x21ft. Plat/first-floor plan in Photos PDF: house ~38x40ft at Division (west) / Mary (north) corner, entrance steps west to Division, garden south, driveway east.
Match: Assumptive flagged: top candidate 91123e7a v3 score 34.5, dist 5.5m, area 142.2m2, margin small over east neighbour 13801cce (31.5, 96.1m2). Chosen by size/plan convergence: documented ~38x40ft plan = ~141m2 exactly matches chosen footprint; east candidate too small for four-over-four spacious rooms. Published coords 41.48861,-71.31250 fall in Division St west of chosen footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 83 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged HELD), stage-5 judge fix (candidate)."""
import json, math, sys
from pathlib import Path
REF="71000024"; NAME="Lucas--Johnston House"; GERS="91123e7a-c230-456f-9af0-ce7c82364f7a"
ANG=83; EAVE=6.8; TOTAL=11.7
WALL=[0.84, 0.80, 0.70]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.13, 0.16, 0.17]; TRIM=[0.94, 0.92, 0.86]; TEXTURE="clapboard"
EXTRA={"brick":[0.52,0.29,0.22]}  # brick chimneys (documented brick-filled walls)
ANCHOR=(-71.31226423, 41.48859800)
FOOTPRINTS=[
 {'gersId': '91123e7a-c230-456f-9af0-ce7c82364f7a', 'version': 3, 'outline': [[-71.31214, 41.488636], [-71.3122912, 41.488649], [-71.3122929, 41.4886381], [-71.3123067, 41.4886393], [-71.3123182, 41.488564], [-71.3123044, 41.4885628], [-71.3123058, 41.4885539], [-71.3121546, 41.4885409], [-71.31214, 41.488636]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000900000080f10c1afad351c0fad2db9f8bbe444008b53a94fcd351c08f1ce90c8cbe444079115c9bfcd351c0308a79b18bbe444096b43dd5fcd351c02a858abb8bbe444085bc7905fdd351c06000e14389be4440671998cbfcd351c06605d03989be4440795677d1fcd351c0a86a27ef88be4440f1924957fad351c013211a8288be444080f10c1afad351c0fad2db9f8bbe4440",-71.31226423,41.48859800)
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

    # u north, v west (Ionic doorway west v~4 to Division St, rear east v~-10)
    # Exterior from Section 7 + plat/floor plans only (no exterior photo):
    # no dormers or other unevidenced features are modelled.
    s.walls(-5.3,5.3,-9.8,4.0,0,6.8)
    # One coherent gable-on-hip roof: side slopes rise to a ridge along v,
    # end hip slopes are truncated by small vertical gablets at the ridge
    # ends, triangular hip cheeks close every corner -- no floating slab.
    rq((-5.6,-10.1,6.8),(-5.6,4.3,6.8),(0,0.8,10.6),(0,-6.8,10.6))   # south slope
    rq((5.6,4.3,6.8),(5.6,-10.1,6.8),(0,-6.8,10.6),(0,0.8,10.6))     # north slope
    from sculpt_lib import P as _P
    for (ve,vg) in ((4.3,0.8),(-10.1,-6.8)):            # west / east hip ends
        rq((-5.6,ve,6.8),(5.6,ve,6.8),(1.8,vg,9.38),(-1.8,vg,9.38))
        s.B.g.triangle("roof",_P(s.T(-5.6,ve),6.8),_P(s.T(-1.8,vg),9.38),_P(s.T(0,vg),10.6))
        s.B.g.triangle("roof",_P(s.T(5.6,ve),6.8),_P(s.T(0,vg),10.6),_P(s.T(1.8,vg),9.38))
        s.B.g.triangle("wall",_P(s.T(-1.8,vg),9.38),_P(s.T(1.8,vg),9.38),_P(s.T(0,vg),10.6))
    s.box(-0.18,0.18,-6.9,0.9,10.52,10.72,mat="roof")   # ridge cap
    winU(0.88,0,0.85,9.45,10.25); winU(-6.88,0,0.85,9.45,10.25)  # gablet lights
    s.box(-1.6,1.6,4.0,5.4,0,0.55,mat="trim")            # west entrance platform

    for u in (-3.4,3.4):  # west front sash, both floors (proud glazing)
        winU(4.08,u,1.15,1.2,3.4); winU(4.08,u,1.15,4.4,6.3)
    winU(4.08,0,1.4,0.55,3.3,kind="door")                # Ionic pedimented doorway
    s.box(-1.7,1.7,4.0,5.25,3.55,3.9,mat="trim")
    s.B.g.triangle("trim",_P(s.T(-1.7,5.25),3.9),_P(s.T(1.7,5.25),3.9),_P(s.T(0,5.25),4.75))
    for u in (-1.25,1.25): s.column(u,4.85,0.55,3.55,r=0.13)
    s.steps(((-1.6,5.4),(1.6,5.4)),0.5,w=2.4,top=0.55,n=3)
    for v in (-7.5,-2.9,1.5):
        winV(5.38,v,1.15,1.2,3.4); winV(5.38,v,1.15,4.4,6.3)    # north (Mary St)
        winV(-5.38,v,1.15,1.2,3.4); winV(-5.38,v,1.15,4.4,6.3)  # south garden
    for u in (-3.4,0,3.4): winU(-9.88,u,1.15,1.2,3.4); winU(-9.88,u,1.15,4.4,6.3)
    s.band(-5.3,5.3,-9.8,4.0,0,0.8,mat="brick",off=0.12)  # brick foundation
    s.band(-5.3,5.3,-9.8,4.0,6.45,6.85,mat="trim",off=0.22)  # modillion cornice
    for u in [x*0.8-4.8 for x in range(13)]:
        s.box(u-0.11,u+0.11,3.95,4.35,6.05,6.5,mat="trim")   # modillions W
        s.box(u-0.11,u+0.11,-10.15,-9.75,6.05,6.5,mat="trim")
    # two brick chimneys on the ridge (east stack over the great chimney)
    for (v0,v1) in ((1.1,2.5),(-7.5,-6.1)):
        s.box(-0.75,0.75,v0,v1,9.0,11.5,mat="brick")
        s.box(-0.92,0.92,v0-0.17,v1+0.17,11.5,11.7,mat="trim")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two storeys (ceilings 8'9in + 7'10in) + garret under gable-on-hip; eave 6.8m, ridge 10.6m, chimney caps 11.7m; Overture h6.2 close to eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
