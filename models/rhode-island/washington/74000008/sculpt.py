#!/usr/bin/env python3
"""Block Island North Light (74000008), Sandy Point, New Shoreham, RI.
Evidence (nomination Section 7 read; photos viewed): 1867, 2.5-storey main
block 30x33 ft (9.14x10.06 m) of 18-inch granite, heavy Italianate masonry
window/entrance treatment, single-storey kitchen ell to rear, fireproof
3/4-inch iron tower dominating the northern gable over the central entrance,
Paris Fresnel lantern, light 61 ft above sea level.
Photo 1 (from NE): pale grey granite gabled block, light-toned metal roof,
segmental-arch sash (4 upper front with inner pair closer, centre door + 2
lower), small gable light, black iron tower ~30% of facade width with
railed gallery, glazed lantern, ball finial, stone chimney with arched cap
close behind tower; east elevation essentially blank ashlar above, one
small lower opening toward the rear. Detail photo: square tower base with
chamfered corners, two large corbel brackets flanking the gable light,
'1867' date panel dark on the base side (east) face, small arched tower
windows front and side.
Stage-5 fix (independent judge HELD 3/3/3/3/4=3.2): tower rebuilt narrower
(2.7 m chamfered base, 2.64 m octagonal shaft) seated over the gable on the
two large brackets instead of an oversized box intersecting the front roof
slope; invented side/ell/rear windows removed (only photo-supported
openings kept: front rhythm, gable light, tower windows, one small east
lower opening; west/ell/rear left blank as no evidence either way);
segmental-arch wider sash with heavy architraves and coherent quad-strip
glazing (no centroid-fan shards); date panel dark on base east face; ball
finial; stone chimney with arched cap; light metal roof; cooler grey
granite. Ell widened to 7.6 m (still inset from the 9.3 m footprint width;
no direct evidence for ell width, stated as assumption in README).
Match: named Overture 2026-12-16.0 footprint 5af55d42 v3 'Block Island North
Light', height 17.0, 9.3x15.4 m rectangle (144 m2); name+size+height
converge. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame u along the north front (7 deg), v north. Held, publishable false.
No procedural generator; explicit dimensions from evidence above."""
import base64, json, math, struct, sys
from pathlib import Path
REF="74000008"; NAME="Block Island North Light"; GERS="5af55d42-8ec2-46ec-b16a-7d6459509de6"
ANG=7; EAVE=7.6; TOTAL=17.0
WALL=[0.66,0.65,0.62,1]; ROOF=[0.70,0.72,0.73,1]; ACCENT=[0.07,0.07,0.08,1]; TRIM=[0.78,0.77,0.73,1]
# cooler pale-grey granite ashlar / light grey metal roof / black iron /
# pale stone architrave+trim; extra documented materials below
EXTRA={'glass':[0.13,0.17,0.20,1],'stone':[0.57,0.56,0.53,1],'ironpanel':[0.17,0.17,0.18,1]}
TEXTURE="ashlar"
ANCHOR=(-71.57584795,41.22757825)
FOOTPRINTS=[
 {'gersId':'5af55d42-8ec2-46ec-b16a-7d6459509de6','version':3,'outline':[[-71.5758039,41.2276525],[-71.5759144,41.2276424],[-71.575892,41.227504],[-71.5757815,41.2275141],[-71.5758039,41.2276525]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization, P
PANEL=[True,1.2]; install_panelization(Builder,PANEL)  # panelize walls 0.6-1.2 m
PTS=footprint_from_wkb("0103000000010000000500000031da99f8d9e451c0232d95b7239d4440e95212c8dbe451c06b97db62239d4440cb811e6adbe451c0c7dadfd91e9d44401409a69ad9e451c07f70992e1f9d444031da99f8d9e451c0232d95b7239d4440",*ANCHOR)
T,_th=uv_transform(ANG)

# --- helpers: coherent quad-strip openings (no fan shards), panelized roofs
def pane(s,face,plane,c,w,h0,h1,mat,off=0.08,rise=0.0):
    """Flat glazing/trim pane proud of an axis-aligned uv wall, built as
    vertical quad strips; segmental-arch top when rise>0. face N/S: plane=v,
    c along u; E/W: plane=u, c along v."""
    n=4
    for i in range(n):
        x0=-w/2+w*i/n; x1=-w/2+w*(i+1)/n
        t0=h1-rise*(2*x0/w)**2; t1=h1-rise*(2*x1/w)**2
        if face in "NS":
            sg=1 if face=="N" else -1
            pts=[(c+x0,plane+sg*off,h0),(c+x1,plane+sg*off,h0),
                 (c+x1,plane+sg*off,t1),(c+x0,plane+sg*off,t0)]
            if sg<0: pts=[pts[1],pts[0],pts[3],pts[2]]
        else:
            sg=1 if face=="E" else -1
            pts=[(plane+sg*off,c+x0,h0),(plane+sg*off,c+x1,h0),
                 (plane+sg*off,c+x1,t1),(plane+sg*off,c+x0,t0)]
            if sg>0: pts=[pts[1],pts[0],pts[3],pts[2]]
        s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts],u=1,v=1)
def sash(s,face,plane,c,w,h0,h1,rise=0.16):
    """Segmental-arch sash: heavy stone architrave, coherent dark glazing,
    centre mullion + meeting rail, stone sill. All proud of the wall."""
    pane(s,face,plane,c,w+0.34,h0-0.10,h1+0.17,'trim',off=0.07,rise=rise)
    pane(s,face,plane,c,w,h0,h1,'glass',off=0.13,rise=rise)
    pane(s,face,plane,c,0.07,h0,h1-rise*0.4,'trim',off=0.16)
    pane(s,face,plane,c,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,'trim',off=0.16)
    # sill
    if face in "NS":
        sg=1 if face=="N" else -1
        s.box(c-w/2-0.22,c+w/2+0.22,min(plane,plane+sg*0.20),max(plane,plane+sg*0.20),h0-0.24,h0-0.10,mat='trim')
    else:
        sg=1 if face=="E" else -1
        s.box(min(plane,plane+sg*0.20),max(plane,plane+sg*0.20),c-w/2-0.22,c+w/2+0.22,h0-0.24,h0-0.10,mat='trim')
def seg_roof_v(s,u0,u1,v0,v1,eave,ridge,over=0.3,mat='roof',gable='wall',step=1.25):
    """Panelized gable roof, ridge along v; gable walls as vertical strips."""
    um=(u0+u1)/2; n=max(1,math.ceil((v1-v0)/step))
    for i in range(n):
        a=v0+(v1-v0)*i/n-(over if i==0 else 0); b=v0+(v1-v0)*(i+1)/n+(over if i==n-1 else 0)
        s.B.roof_quad(mat,(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
        s.B.roof_quad(mat,(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
    for v in (v0,v1):
        m=max(1,math.ceil((u1-u0)/1.2))
        for i in range(m):
            a=u0+(u1-u0)*i/m; b=u0+(u1-u0)*(i+1)/m
            ha=ridge-(ridge-eave)*abs(a-um)/((u1-u0)/2); hb=ridge-(ridge-eave)*abs(b-um)/((u1-u0)/2)
            s.B.g.quad(gable,P(s.T(a,v),eave),P(s.T(b,v),eave),P(s.T(b,v),hb),P(s.T(a,v),ha),u=1,v=1)
def prism(s,pts,h0,h1,mat,cap=True):
    for i in range(len(pts)):
        s.seg(pts[i],pts[(i+1)%len(pts)],h0,h1,mat)
    if cap:
        cu=sum(p[0] for p in pts)/len(pts); cv=sum(p[1] for p in pts)/len(pts)
        for i in range(len(pts)):
            s.B.g.triangle(mat,P(s.T(cu,cv),h1),P(s.T(*pts[i]),h1),P(s.T(*pts[(i+1)%len(pts)]),h1))
def chamfer_sq(cu,cv,half,ch):
    return [(cu-half+ch,cv-half),(cu+half-ch,cv-half),(cu+half,cv-half+ch),
            (cu+half,cv+half-ch),(cu+half-ch,cv+half),(cu-half+ch,cv+half),
            (cu-half,cv+half-ch),(cu-half,cv-half+ch)]
def arched_cap(s,cu,cv,w,d,z0,rise,mat):
    """Half-round (arched) chimney cap extruded along v, quad strips."""
    n=6
    for i in range(n):
        a0=math.pi*i/n; a1=math.pi*(i+1)/n
        u0=cu+(w/2)*math.cos(a0); u1=cu+(w/2)*math.cos(a1)
        h0=z0+rise*math.sin(a0); h1=z0+rise*math.sin(a1)
        s.B.g.quad(mat,P(s.T(u0,cv-d/2),h0),P(s.T(u1,cv-d/2),h1),
                   P(s.T(u1,cv+d/2),h1),P(s.T(u0,cv+d/2),h0),u=1,v=1)
    for vv in (cv-d/2,cv+d/2):
        for i in range(n):
            a0=math.pi*i/n; a1=math.pi*(i+1)/n
            s.B.g.triangle(mat,P(s.T(cu,vv),z0),
                           P(s.T(cu+(w/2)*math.cos(a0),vv),z0+rise*math.sin(a0)),
                           P(s.T(cu+(w/2)*math.cos(a1),vv),z0+rise*math.sin(a1)))

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5)
    s.B.c=T(0,0)
    # main block at documented 9.2x10.05 m in north part of footprint,
    # ridge N-S, eave 7.6, ridge 10.7; panelized light-metal roof
    s.walls(-4.6,4.6,-2.4,7.65,0,7.6)
    seg_roof_v(s,-4.6,4.6,-2.4,7.65,7.6,10.7,over=0.3)
    # single-storey kitchen ell to rear (south), widened to 7.6 m
    s.walls(-3.8,3.8,-7.6,-2.4,0,3.4)
    seg_roof_v(s,-3.8,3.8,-7.6,-2.4,3.4,5.0,over=0.25)
    # --- iron tower over northern gable: chamfered square base (2.7 m,
    # ~29% of facade) seated on two large corbel brackets flanking the
    # gable light; base bottom 9.85 clears the roof slopes (no black shard
    # across the front slope), front face 0.2 m proud of the gable
    for sg in (-1,1):  # large stepped corbel brackets (detail photo)
        s.box(sg*0.88-0.38,sg*0.88+0.38,7.18,7.90,9.10,9.90,mat='accent')
        s.box(sg*0.88-0.31,sg*0.88+0.31,7.28,7.86,8.68,9.12,mat='accent')
        s.box(sg*0.88-0.23,sg*0.88+0.23,7.38,7.82,8.38,8.70,mat='accent')
    s.box(-1.26,1.26,7.30,7.90,9.52,9.90,mat='accent')  # arched lintel band between brackets
    prism(s,chamfer_sq(0,6.5,1.42,0.42),9.78,9.98,'accent')   # moulded base band
    prism(s,chamfer_sq(0,6.5,1.35,0.40),9.98,11.15,'accent')  # chamfered base
    prism(s,chamfer_sq(0,6.5,1.42,0.42),11.15,11.32,'accent') # band under shaft
    s.cyl(0,6.5,1.32,11.32,13.15,mat='accent',seg=8)          # octagonal shaft 2.64 m
    s.cyl(0,6.5,1.78,13.15,13.38,mat='accent',seg=8)          # gallery deck
    s.cyl(0,6.5,1.20,13.38,15.30,mat='glass',seg=8)           # coherent lantern glazing
    for i in range(8):                                          # lantern mullions
        a=2*math.pi*i/8+math.pi/8; u,v=1.21*math.cos(a),6.5+1.21*math.sin(a)
        s.box(u-0.055,u+0.055,v-0.055,v+0.055,13.38,15.30,mat='accent')
    s.cyl(0,6.5,1.27,13.38,13.56,mat='accent',seg=8)
    s.cyl(0,6.5,1.27,15.12,15.32,mat='accent',seg=8)
    s.cone(0,6.5,1.48,15.32,16.45,mat='accent',seg=8)         # lantern cap
    s.cyl(0,6.5,0.07,16.40,16.62,mat='accent',seg=8)          # finial stem
    x,y=T(0,6.5); s.B.g.sphere('accent',[x,16.76,-y],0.23,y_scale=1.0,segments=14,rings=10)  # ball finial
    s.cyl(0,6.5,0.035,16.92,17.0,mat='accent',seg=6)          # spike to Overture height
    # gallery railing: posts + two rails
    for i in range(16):
        a=2*math.pi*i/16; u,v=1.68*math.cos(a),6.5+1.68*math.sin(a)
        s.box(u-0.03,u+0.03,v-0.03,v+0.03,13.38,14.08,mat='accent')
    s.cyl(0,6.5,1.69,14.02,14.08,mat='accent',seg=16)
    s.cyl(0,6.5,1.69,13.70,13.75,mat='accent',seg=16)
    # stone chimney with arched cap on ridge close behind tower (photo)
    s.box(-0.44,0.44,2.75,3.63,9.7,12.05,mat='stone')
    s.box(-0.52,0.52,2.67,3.71,12.05,12.20,mat='stone')
    arched_cap(s,0,3.19,0.92,0.92,12.20,0.34,'stone')
    # --- openings: photo-supported only
    # north front (Photo 1): centre door, 2 lower, 4 upper (inner pair
    # closer), gable light between the brackets
    pane(s,'N',7.65,0,1.50,0.05,3.05,'trim',off=0.07,rise=0.22)
    pane(s,'N',7.65,0,1.16,0.15,2.90,'accent',off=0.13,rise=0.18)
    pane(s,'N',7.65,0,0.72,1.85,2.62,'glass',off=0.16,rise=0.12)
    for u in (-2.9,2.9): sash(s,'N',7.65,u,1.0,1.0,2.95)
    for u in (-3.3,-0.95,0.95,3.3): sash(s,'N',7.65,u,1.0,4.35,6.30)
    sash(s,'N',7.65,0,0.58,7.85,8.62,rise=0.12)               # gable light
    s.steps(((-4.6,7.65),(4.6,7.65)),0.5,w=1.7,top=0.3,n=2)
    # east elevation: blank ashlar above, one small lower opening to rear
    sash(s,'E',4.6,-1.2,0.72,1.25,2.45,rise=0.12)
    # west / ell / rear: no photographic evidence -> left blank (documented)
    # tower windows (detail photo): small arched, front + east side of shaft
    pane(s,'N',7.72,0,0.62,11.68,12.68,'ironpanel',off=0.03,rise=0.12)
    pane(s,'N',7.72,0,0.44,11.76,12.60,'glass',off=0.06,rise=0.10)
    pane(s,'E',1.22,6.5,0.62,11.68,12.68,'ironpanel',off=0.03,rise=0.12)
    pane(s,'E',1.22,6.5,0.44,11.76,12.60,'glass',off=0.06,rise=0.10)
    # '1867' date panel: dark panel on base east side face (detail photo)
    pane(s,'E',1.35,6.5,1.15,10.28,10.72,'ironpanel',off=0.035)
    # --- masonry bands: stone foundation, string course, cornice
    s.band(-4.6,4.6,-2.4,7.65,0,0.55,mat='stone',off=0.05)
    s.band(-3.8,3.8,-7.6,-2.4,0,0.45,mat='stone',off=0.05)
    s.band(-4.6,4.6,-2.4,7.65,3.55,3.76,mat='trim',off=0.06)
    s.band(-4.6,4.6,-2.4,7.65,7.28,7.62,mat='trim',off=0.08)
    s.band(-3.8,3.8,-7.6,-2.4,3.14,3.42,mat='trim',off=0.06)
    s.box(-0.13,0.13,-2.55,7.8,10.64,10.80,mat='trim')        # ridge caps
    s.box(-0.11,0.11,-7.75,-2.25,4.95,5.10,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 7.6 m (2.5 storeys), ridge 10.7 m, ball finial 17.0 m = Overture height 17.0; light documented 61 ft above sea level.',
 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=5,texture_from_stage=1)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:  # explicit documented baseColorFactor everywhere
        m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]
    if extra:  # append documented-material primitives (glass/stone/iron)
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],
                             bucket["uvs"],bucket["indices"])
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
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name],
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
