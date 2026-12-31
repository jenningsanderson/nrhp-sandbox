#!/usr/bin/env python3
"""Hygeia House (01001156), Beach Ave., New Shoreham, RI.
Evidence (nomination Section 7 read; Photo 1 viewed, Photo 2 rear blank/
overexposed in cache): 1885/1907 large clapboard wood-frame hotel, high
mansard roof, wrap-around porch, faces south over Harbor Pond; two storeys
front, three rear; main block four bays + centre entrance bay; mansard
stair tower east (1998, replacing rear tower); cut-stone foundation;
paired eave brackets, flat window frames/heavy molded lintels on consoles,
2/2 sash, shallow-gable dormers with segmental-arch windows, porch plain
columns and turned balusters on brick piers, arch-top front door; two
brick chimneys. Photo 1 (south front + east side): white clapboard, dark
mansard with 4 front dormers + tower dormer, truncated (flat-topped) tower
mansard near main-roof height, open raised porch deck on piers, thin porch
roof with white fascia, even bay rhythm, front width:height ~1.5:1.
Stage-5 fix (independent judge HELD 2/2/3/3/2=2.4, footprintProblem
unsure-match; identity provisional, NOT confirmed): proportions widened/
lowered within the footprint (12.45 m porch width, eave 5.9, mansard top
8.55, tower 8.85, chimney tops = total 9.25; ratio ~1.4:1, footprint
constrains closer approach to photo 1.5:1); tower mansard truncated flat;
even bay/dormer rhythm; smaller windows with flat frames, heavy lintels on
consoles, 2/2 read, coherent quad-strip glazing (no X/fan shards);
segmental-arch dormers under shallow gables; open porch deck on brick
piers with visible undercroft, thin porch roof/white fascia, taller
columns; real paired eave brackets; grey cut-stone foundation and rear
stone storey; brick chimneys with stone caps. Rear openings are from text
only (3-storey rear; rear photo blank) and labelled inferred in README.
Match (PROVISIONAL / assumptive, flagged unsure-match): nearest Block
Island Overture 2026-12-16.0 footprint 6991fd7d v2, unnamed, 12.5x9.5 m
rectangle (119 m2), centroid 11.6 m WSW of NRHP point, edge 6.1 m; next
candidates 40 m SE (255 m2), 52 m NE (192 m2), 57 m S (381 m2) -- too
large/far. No name/address convergence (nomination: Beach Ave., Plat 5
Lot 113 -- parcel check still owed), hence provisional identity, held,
publishable false. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u NW->SE along front (-42 deg), v NE (rear); front is -v, tower +u.
No procedural generator; explicit dimensions from evidence above."""
import base64, json, math, struct, sys
from pathlib import Path
REF="01001156"; NAME="Hygeia House"; GERS="6991fd7d-f1c1-4e15-88f4-496e4c9ce907"
ANG=-42; EAVE=5.9; TOTAL=9.25
WALL=[0.95,0.94,0.90,1]; ROOF=[0.16,0.16,0.18,1]; ACCENT=[0.10,0.12,0.14,1]; TRIM=[0.97,0.96,0.93,1]
# white clapboard / dark asphalt mansard / dark door / white trim+porch;
# extra documented materials below
EXTRA={'glass':[0.14,0.18,0.21,1],'stone':[0.52,0.50,0.47,1],'brick':[0.52,0.30,0.24,1]}
TEXTURE="clapboard"
ANCHOR=(-71.5713585,41.17793275)
FOOTPRINTS=[
 {'gersId':'6991fd7d-f1c1-4e15-88f4-496e4c9ce907','version':2,'outline':[[-71.5713765,41.1780024],[-71.5714525,41.1779383],[-71.5713405,41.1778631],[-71.5712645,41.1779272],[-71.5713765,41.1780024]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization, P
PANEL=[True,1.2]; install_panelization(Builder,PANEL)  # panelize walls 0.6-1.2 m
PTS=footprint_from_wkb("01030000000100000005000000fd4cbd6e91e451c0044e5bc8c8964440ebad81ad92e451c0599aa5aec69644405798bed790e451c025d5d237c49644406937fa988fe451c0d0888851c6964440fd4cbd6e91e451c0044e5bc8c8964440",*ANCHOR)
T,_th=uv_transform(ANG)

def pane(s,face,plane,c,w,h0,h1,mat,off=0.08,rise=0.0):
    """Coherent quad-strip pane proud of an axis-aligned uv wall (no fan
    shards); segmental-arch top when rise>0. N/S: plane=v, c along u;
    E/W: plane=u, c along v."""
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
def sash(s,face,plane,c,w,h0,h1,lintel=True):
    """2/2 sash: white flat frame, coherent glazing, centre+meeting bars,
    heavy molded lintel on small consoles (Section 7), sill."""
    pane(s,face,plane,c,w+0.20,h0-0.08,h1+0.08,'trim',off=0.07)
    pane(s,face,plane,c,w,h0,h1,'glass',off=0.13)
    pane(s,face,plane,c,0.06,h0,h1,'trim',off=0.16)                    # 2/2 vertical
    pane(s,face,plane,c,w,(h0+h1)/2-0.03,(h0+h1)/2+0.03,'trim',off=0.16)
    if face in "NS":
        sg=1 if face=="N" else -1; a,b=sorted([plane,plane+sg*0.20])
        s.box(c-w/2-0.16,c+w/2+0.16,a,b,h0-0.20,h0-0.08,mat='trim')    # sill
        if lintel:
            s.box(c-w/2-0.24,c+w/2+0.24,a,plane+sg*0.24 if sg>0 else plane,
                  h1+0.08,h1+0.30,mat='trim') if sg>0 else \
            s.box(c-w/2-0.24,c+w/2+0.24,plane-0.24,plane,h1+0.08,h1+0.30,mat='trim')
            for du in (-w/2-0.05,w/2+0.05):                              # consoles
                s.box(c+du-0.07,c+du+0.07,min(plane,plane+sg*0.18),
                      max(plane,plane+sg*0.18),h1-0.22,h1+0.08,mat='trim')
    else:
        sg=1 if face=="E" else -1; a,b=sorted([plane,plane+sg*0.20])
        s.box(a,b,c-w/2-0.16,c+w/2+0.16,h0-0.20,h0-0.08,mat='trim')
        if lintel:
            aa,bb=sorted([plane,plane+sg*0.24])
            s.box(aa,bb,c-w/2-0.24,c+w/2+0.24,h1+0.08,h1+0.30,mat='trim')
            for du in (-w/2-0.05,w/2+0.05):
                s.box(min(plane,plane+sg*0.18),max(plane,plane+sg*0.18),
                      c+du-0.07,c+du+0.07,h1-0.22,h1+0.08,mat='trim')
def mansard(s,u0,u1,v0,v1,eave,top,inset):
    """Panelized steep mansard frustum + flat (truncated) cap."""
    mid=(eave+top)/2; mi=inset*0.40
    for h0,i0,h1,i1 in [(eave,-0.20,mid,mi),(mid,mi,top,inset)]:
        A=[(u0+i0,v0+i0),(u1-i0,v0+i0),(u1-i0,v1-i0),(u0+i0,v1-i0)]
        B=[(u0+i1,v0+i1),(u1-i1,v0+i1),(u1-i1,v1-i1),(u0+i1,v1-i1)]
        for k in range(4):
            a,b,c,d=A[k],A[(k+1)%4],B[(k+1)%4],B[k]
            n=max(1,math.ceil(math.dist(a,b)/1.3))
            for i in range(n):
                f0,f1=i/n,(i+1)/n
                mix=lambda p,q,f:(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f)
                s.B.roof_quad('roof',(s.T(*mix(a,b,f0)),h0),(s.T(*mix(a,b,f1)),h0),
                              (s.T(*mix(d,c,f1)),h1),(s.T(*mix(d,c,f0)),h1))
    s.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.08,top,mat='roof')
def dormer(s,c,face,plane,base,w=0.95,h=1.30,depth=1.45):
    """Shallow-gable dormer, segmental-arch window (Section 7). face S:
    front at v=plane, body extends +v; N: extends -v; E: front at u=plane,
    body extends -u."""
    if face in "SN":
        sg=1 if face=="S" else -1; v1=plane+sg*depth
        s.walls(c-w/2,c+w/2,min(plane,v1),max(plane,v1),base,base+h,
                sides="EW"+("S" if face=="S" else "N"))
        # shallow gable roof, ridge along v, panelized in 2
        for i in range(2):
            a=plane+sg*depth*i/2-(0.12 if sg<0 and i==0 else 0)
            b=plane+sg*depth*(i+1)/2+(0.12 if sg>0 and i==1 else 0)
            lo,hi=min(a,b),max(a,b)
            s.B.roof_quad('roof',(s.T(c-w/2-0.12,lo),base+h),(s.T(c-w/2-0.12,hi),base+h),
                          (s.T(c,hi),base+h+0.32),(s.T(c,lo),base+h+0.32))
            s.B.roof_quad('roof',(s.T(c+w/2+0.12,hi),base+h),(s.T(c+w/2+0.12,lo),base+h),
                          (s.T(c,lo),base+h+0.32),(s.T(c,hi),base+h+0.32))
        s.B.g.triangle('wall',P(s.T(c-w/2,plane),base+h),P(s.T(c+w/2,plane),base+h),
                       P(s.T(c,plane),base+h+0.32))
        pane(s,face,plane,c,w*0.72,base+0.18,base+h-0.08,'trim',off=0.07,rise=0.14)
        pane(s,face,plane,c,w*0.58,base+0.26,base+h-0.16,'glass',off=0.13,rise=0.12)
        pane(s,face,plane,c,0.05,base+0.26,base+h-0.22,'trim',off=0.16)
    else:  # E
        u1=plane-depth
        s.walls(u1,plane,c-w/2,c+w/2,base,base+h,sides="NSE")
        for i in range(2):
            lo=u1+depth*i/2; hi=u1+depth*(i+1)/2+(0.12 if i==1 else 0)
            s.B.roof_quad('roof',(s.T(lo,c-w/2-0.12),base+h),(s.T(hi,c-w/2-0.12),base+h),
                          (s.T(hi,c),base+h+0.32),(s.T(lo,c),base+h+0.32))
            s.B.roof_quad('roof',(s.T(hi,c+w/2+0.12),base+h),(s.T(lo,c+w/2+0.12),base+h),
                          (s.T(lo,c),base+h+0.32),(s.T(hi,c),base+h+0.32))
        s.B.g.triangle('wall',P(s.T(plane,c-w/2),base+h),P(s.T(plane,c+w/2),base+h),
                       P(s.T(plane,c),base+h+0.32))
        pane(s,'E',plane,c,w*0.72,base+0.18,base+h-0.08,'trim',off=0.07,rise=0.14)
        pane(s,'E',plane,c,w*0.58,base+0.26,base+h-0.16,'glass',off=0.13,rise=0.12)
        pane(s,'E',plane,c,0.05,base+0.26,base+h-0.22,'trim',off=0.16)
def paired_brackets(s,face,plane,centres,top):
    """Real paired eave brackets: two stepped brackets per bay centre."""
    for c in centres:
        for du in (-0.20,0.20):
            if face=="S":
                s.box(c+du-0.08,c+du+0.08,plane-0.34,plane,top-0.52,top,mat='trim')
                s.box(c+du-0.08,c+du+0.08,plane-0.24,plane,top-0.72,top-0.50,mat='trim')
            elif face=="E":
                s.box(plane,plane+0.34,c+du-0.08,c+du+0.08,top-0.52,top,mat='trim')
                s.box(plane,plane+0.24,c+du-0.08,c+du+0.08,top-0.72,top-0.50,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5)
    s.B.c=T(0,0)
    # massing widened/lowered within 12.5x9.5 m footprint: main block
    # u -6.2..2.9, v -3.0..4.7, eave 5.9, mansard top 8.55
    s.walls(-6.2,2.9,-3.0,4.7,0,5.9)
    mansard(s,-6.2,2.9,-3.0,4.7,5.9,8.55,1.55)
    # east mansard stair tower u 2.9..5.1, eave 6.25, TRUNCATED mansard
    # (small inset, flat cap 1.2 m wide) top 8.85 near main-roof height
    s.walls(2.9,5.1,-3.0,2.6,0,6.25)
    mansard(s,2.9,5.1,-3.0,2.6,6.25,8.85,0.50)
    # two brick chimneys, stone caps, tops = stated total 9.25
    for u in (-3.9,0.4):
        s.box(u-0.34,u+0.34,0.55,1.23,7.9,9.02,mat='brick')
        s.box(u-0.43,u+0.43,0.46,1.32,9.02,9.14,mat='stone')
        s.box(u-0.20,u+0.20,0.69,1.09,9.14,9.25,mat='brick')
    # --- open wrap porch: thin deck on brick piers, visible undercroft
    s.box(-6.25,6.25,-4.75,-3.0,0.70,0.85,mat='trim')          # front deck slab
    s.box(5.1,6.25,-3.0,2.6,0.70,0.85,mat='trim')              # east return deck
    for u in (-6.0,-4.2,-2.4,-0.6,1.2,3.0,4.8,6.0):            # brick piers
        s.box(u-0.24,u+0.24,-4.85,-4.37,0,0.72,mat='brick')
    for v in (-1.6,0.4,2.35):
        s.box(5.78,6.26,v-0.24,v+0.24,0,0.72,mat='brick')
    # thin porch roof: white fascia band + shallow dark top barely visible
    s.box(-6.35,6.35,-4.88,-4.62,3.24,3.50,mat='trim')         # front fascia
    s.box(6.09,6.35,-4.88,2.72,3.24,3.50,mat='trim')           # east fascia
    for i in range(9):
        a=-6.35+12.7*i/9; b=-6.35+12.7*(i+1)/9
        s.B.roof_quad('roof',(s.T(a,-4.88),3.50),(s.T(b,-4.88),3.50),
                      (s.T(b,-2.92),3.82),(s.T(a,-2.92),3.82))
    for i in range(4):
        a=-3.0+5.72*i/4; b=-3.0+5.72*(i+1)/4
        s.B.roof_quad('roof',(s.T(6.35,a),3.50),(s.T(6.35,b),3.50),
                      (s.T(5.02,b),3.82),(s.T(5.02,a),3.82))
    # --- openings: even rhythm, 4 bays + centre entrance bay (main centre)
    bays=[-5.29,-3.47,0.17,1.99]; door_u=-1.65
    for u in bays:
        sash(s,'S',-3.0,u,0.78,1.45,3.02)
        sash(s,'S',-3.0,u,0.78,3.95,5.42)
    pane(s,'S',-3.0,door_u,1.34,0.82,3.18,'trim',off=0.07,rise=0.20)
    pane(s,'S',-3.0,door_u,1.08,0.85,3.08,'accent',off=0.13,rise=0.16)
    pane(s,'S',-3.0,door_u,0.66,2.05,2.92,'glass',off=0.16,rise=0.12)  # arch-top glass
    sash(s,'S',-3.0,4.0,0.72,1.45,3.02)                          # tower front
    sash(s,'S',-3.0,4.0,0.72,4.15,5.62)
    # tower east face: tall narrow windows offset toward front, both levels
    sash(s,'E',5.1,-1.2,0.62,1.35,3.02)
    sash(s,'E',5.1,-1.2,0.62,4.05,5.62)
    # west side (not photographed; inferred, even rhythm, labelled in README)
    for v in (-1.2,1.6):
        sash(s,'W',-6.2,v,0.78,1.45,3.02)
        sash(s,'W',-6.2,v,0.78,3.95,5.42)
    # rear (text only, inferred): three storeys, stone ground storey
    s.box(-6.2,2.9,4.62,4.80,0,2.25,mat='stone')
    for u in (-4.7,-1.65,1.4):
        sash(s,'N',4.80,u,0.78,0.55,1.95)
        sash(s,'N',4.7,u,0.78,2.85,4.25)
        sash(s,'N',4.7,u,0.78,4.65,5.55)
    # dormers: even, over the 4 window bays + tower front/east + rear
    for u in bays: dormer(s,u,'S',-3.18,6.05)
    dormer(s,4.0,'S',-3.18,6.40,w=0.90,h=1.22)
    dormer(s,-0.2,'E',5.28,6.40,w=0.90,h=1.22)
    for u in (-4.7,-1.65,1.4): dormer(s,u,'N',4.88,6.05)
    # porch columns (taller, to fascia), rails, stairs
    for u in (-6.0,-4.2,-2.4,-0.6,1.2,3.0,4.8,6.0):
        s.column(u,-4.62,0.85,3.26,r=0.095)
    for v in (-1.6,0.4,2.35): s.column(6.02,v,0.85,3.26,r=0.095)
    s.rail(((-6.1,-4.66),(-2.75,-4.66)),0.85,1.72,n=16)
    s.rail(((-0.55,-4.66),(6.1,-4.66)),0.85,1.72,n=30)
    s.rail(((6.12,-4.66),(6.12,-0.7)),0.85,1.72,n=16)
    s.rail(((6.12,1.3),(6.12,2.5)),0.85,1.72,n=6)
    s.steps(((-6.25,-4.75),(6.25,-4.75)),(door_u+6.25)/12.5,w=2.0,top=0.85,n=4)
    s.steps(((6.25,-3.0),(6.25,2.6)),0.5,w=1.7,top=0.85,n=4)
    # paired eave brackets at bay centres, front + tower east
    paired_brackets(s,'S',-3.0,bays+[door_u],5.9)
    paired_brackets(s,'S',-3.0,[4.0],6.25)
    paired_brackets(s,'E',5.1,[-1.2,0.9],6.25)
    # --- materials/refinement: grey cut-stone foundation, corner boards,
    # eave fascia bands (explicit colours in write_candidate)
    s.band(-6.2,2.9,-3.0,4.7,0,0.85,mat='stone',off=0.05)
    s.band(2.9,5.1,-3.0,2.6,0,0.85,mat='stone',off=0.05)
    for u,v in [(-6.2,-3.0),(-6.2,4.7),(5.1,-3.0),(5.1,2.6)]:
        s.box(u-0.10,u+0.10,v-0.10,v+0.10,0.85,5.9,mat='trim')
    s.band(-6.2,2.9,-3.0,4.7,5.66,5.92,mat='trim',off=0.06)
    s.band(2.9,5.1,-3.0,2.6,6.01,6.27,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 5.9 m (2 storeys front, 3 rear), mansard top 8.55 m, truncated tower mansard 8.85 m, chimney tops 9.25 m = total; Overture height null. Identity provisional (unsure-match).',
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
    if extra:  # append documented-material primitives (glass/stone/brick)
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
