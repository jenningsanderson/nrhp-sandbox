#!/usr/bin/env python3
"""Foster Hall (88001547), SE corner of S. Horseshoe and Sweet, NMSU, Las Cruces.
Evidence read/viewed: NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1930 2.5-story Spanish Colonial Baroque masonry/stucco hall, hip mission-tile roof with overhang and rafter extensions, 2/2 metal double-hung windows, relief over north main first-floor fenestration, ornate arched entry with glazed polychrome tile, cornice urns at ends above entry, large south addition. Main facade north.
MATCH: Score 62.6, dist 2.4 m, Overture name exact 'Foster Hall', 2,556.9 m2 merged outline including large south addition confirmed by nomination. Accepted with merged-outline flag.
Frame: u ENE at 12.2deg, v NNW; north main facade v=31.5, original block north/central, south addition to v=-32.3.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="88001547"; NAME="Foster Hall"; GERS="bc6e0d11-5580-491b-8437-b183c4185b8d"
ANG=12.2; EAVE=9.2; TOTAL=11.6
WALL=[0.97, 0.93, 0.84, 1]; ROOF=[0.68, 0.36, 0.23, 1]; ACCENT=[0.18, 0.45, 0.50, 1]; TRIM=[0.96, 0.92, 0.84, 1]; TEXTURE="stucco"  # stucco lightened, mission tile, polychrome tile entry
ANCHOR=(-106.75298680,32.28138034)
FOOTPRINTS=[
 {'gersId': 'bc6e0d11-5580-491b-8437-b183c4185b8d', 'version': 2, 'outline': [[-106.7533297, 32.2813376], [-106.7532513, 32.2810327], [-106.7530926, 32.2810619], [-106.7531006, 32.281093], [-106.7529639, 32.2811181], [-106.7529593, 32.2811002], [-106.7528447, 32.2811212], [-106.7528498, 32.2811408], [-106.7526699, 32.2811738], [-106.7526997, 32.2812897], [-106.7527259, 32.2812848], [-106.7527406, 32.2813418], [-106.7527668, 32.281337], [-106.7527884, 32.2814214], [-106.7529076, 32.2813995], [-106.7529138, 32.2814238], [-106.7529539, 32.2814164], [-106.7529605, 32.2814417], [-106.7528601, 32.2814602], [-106.752864, 32.2814753], [-106.7528525, 32.2814774], [-106.7528628, 32.2815172], [-106.7528757, 32.2815149], [-106.7528887, 32.2815651], [-106.7528652, 32.2815695], [-106.7528959, 32.281689], [-106.7533275, 32.2816097], [-106.7532966, 32.2814896], [-106.7532713, 32.2814942], [-106.7532453, 32.2813929], [-106.7531397, 32.2814123], [-106.7531664, 32.2815165], [-106.7530496, 32.2815379], [-106.7530342, 32.281478], [-106.7530427, 32.2814764], [-106.7530359, 32.28145], [-106.7530202, 32.2814529], [-106.7530022, 32.281383], [-106.7531764, 32.281351], [-106.75318, 32.2813651], [-106.7533297, 32.2813376]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000029000000c026c68d36b05ac04c91d7de02244040d9caf04435b05ac0a4cd27e1f823404004f74dab32b05ac068531ad6f923404045e6dbcc32b05ac03811fddafa23404064647f8f30b05ac026e88aadfb234040052e347c30b05ac014f36217fb234040e25d899b2eb05ac02c1b8cc7fb2340403673edb02eb05ac020c9f66bfc234040c04b5fbe2bb05ac0fbbec980fd23404060cd5c3b2cb05ac0d019074d012440408ad640a92cb05ac0536eec2301244040c5d7e8e62cb05ac0b7ff120203244040efe0cc542db05ac0cf13cfd902244040b9b365af2db05ac080b2ce9d052440403bba5ba32fb05ac02dce18e60424404041ed5cbd2fb05ac074a8f0b10524404052f98d6530b05ac06e47dd730524404082ab3c8130b05ac0869d184806244040a7fd20dc2eb05ac0141049e3062440407d957cec2eb05ac0de10f461072440408f8d40bc2eb05ac014c8917307244040001874e72eb05ac079a16fc108244040005d8f1d2fb05ac0196b24ae08244040ca0116542fb05ac0f51840530a244040fa1285f12eb05ac08a0629780a244040b8f248722fb05ac04c5299620e2440405beb8b8436b05ac041de61c90b244040084cf10236b05ac00215e9d907244040fca0d39835b05ac0c0817f00082440406857c62b35b05ac0ce69bbae042440406f34db7033b05ac098987851052440408c1cd8e033b05ac0676490bb082440400411f3f631b05ac0d18a146f0924404040715bb631b05ac091459a7807244040753f02da31b05ac0444c2e6b07244040b1cd7cbd31b05ac0c7bab88d062440408d0ea37b31b05ac0a36e0ca6062440403ab4233031b05ac03f53af5b042440409e87c90a34b05ac034d93f4f032440401500e31934b05ac02e5e87c503244040c026c68d36b05ac04c91d7de02244040",-106.75298680,32.28138034)
T,_th=uv_transform(ANG)
def flat(s,u0,u1,v0,v1,h,mat="wall",cap="roof",h0=0.0):
    s.walls(u0,u1,v0,v1,h0,h,mat=mat)
    s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h-0.16,h,mat=cap)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def porch(s,u0,u1,v0,v1,deck,roofh,edge,n=5):
    s.box(u0,u1,v0,v1,0,deck,mat="trim")
    s.box(u0-0.18,u1+0.18,v0-0.18,v1+0.18,roofh,roofh+0.16,mat="roof")
    for i in range(n):
        t=0.05+0.9*(i/(n-1) if n>1 else 0.5)
        if edge=="S": s.column(u0+(u1-u0)*t,v0+0.15,deck,roofh,0.1)
        elif edge=="N": s.column(u0+(u1-u0)*t,v1-0.15,deck,roofh,0.1)
        elif edge=="W": s.column(u0+0.15,v0+(v1-v0)*t,deck,roofh,0.1)
        else: s.column(u1-0.15,v0+(v1-v0)*t,deck,roofh,0.1)
# --- stage-5 roof/feature primitives (this building's forms only) ---
def parapet(s,u0,u1,v0,v1,h,mat="wall",cap="roof",drop=0.55):
    """Flat roof behind a raised parapet: wall plane to h, inset roof
    plane drop below coping, trim coping band at top."""
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0+0.45,u1-0.45,v0+0.45,v1-0.45,h-drop-0.14,h-drop,mat=cap)
    s.band(u0,u1,v0,v1,h-0.22,h,mat="trim",off=0.07)
def _quad(s,pts,mat="roof"):
    s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts])
def mansard(s,u0,u1,v0,v1,h0,h1,inset,mat="roof"):
    """Steep mansard frustum with flat top (not a hip/pyramid)."""
    a,b,c,d=u0+inset,u1-inset,v0+inset,v1-inset
    n=max(2,int((u1-u0)/3)); m=max(2,int((v1-v0)/3))
    for i in range(n):
        ua,ub=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
        ta,tb=a+(b-a)*i/n,a+(b-a)*(i+1)/n
        _quad(s,[(ua,v0,h0),(ub,v0,h0),(tb,c,h1),(ta,c,h1)],mat)
        _quad(s,[(ub,v1,h0),(ua,v1,h0),(ta,d,h1),(tb,d,h1)],mat)
    for i in range(m):
        va,vb=v0+(v1-v0)*i/m,v0+(v1-v0)*(i+1)/m
        ta,tb=c+(d-c)*i/m,c+(d-c)*(i+1)/m
        _quad(s,[(u1,va,h0),(u1,vb,h0),(b,tb,h1),(b,ta,h1)],mat)
        _quad(s,[(u0,vb,h0),(u0,va,h0),(a,ta,h1),(a,tb,h1)],mat)
    s.box(a,b,c,d,h1-0.12,h1,mat=mat)
def gambrel_u(s,u0,u1,v0,v1,eave,top,mat="roof"):
    """Gambrel roof, ridge along u: steep lower + shallow upper slopes."""
    vm=(v0+v1)/2; q=(v1-v0)*0.22; hm=eave+(top-eave)*0.72
    n=max(3,int((u1-u0)/3))
    for sgn in (-1,1):
        ve=vm+sgn*(v1-v0)/2; vk=vm+sgn*q
        for i in range(n):
            ua,ub=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n
            _quad(s,[(ua,ve,eave),(ub,ve,eave),(ub,vk,hm),(ua,vk,hm)],mat)
            _quad(s,[(ua,vk,hm),(ub,vk,hm),(ub,vm,top),(ua,vm,top)],mat)
    for u in (u0,u1):
        s.B.g.triangle("wall",P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),top))
def barrel_v(s,u0,u1,v0,v1,he,hc,mat="roof",n=9):
    """Barrel vault: arc across v, axis along u, segmented smooth."""
    pts=[]
    for i in range(n+1):
        t=i/n; v=v0+(v1-v0)*t
        h=he+(hc-he)*math.sin(math.pi*t)**0.85
        pts.append((v,h))
    for i in range(n):
        (va,ha),(vb,hb)=pts[i],pts[i+1]
        for k in range(6):
            ua,ub=u0+(u1-u0)*k/6,u0+(u1-u0)*(k+1)/6
            _quad(s,[(ua,va,ha),(ub,va,ha),(ub,vb,hb),(ua,vb,hb)],mat)
    for u in (u0,u1):
        for i in range(n):
            (va,ha),(vb,hb)=pts[i],pts[i+1]
            s.B.g.triangle("wall",P(s.T(u,va),he),P(s.T(u,vb),he),P(s.T(u,(va+vb)/2),(ha+hb)/2))
def bank(s,seg,centres,per,spacing,w,h0,h1,kind="rect"):
    """Grouped classroom windows: per-window banks at given centres (t)."""
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    for c in centres:
        for k in range(per):
            s.win(seg,c+(k-(per-1)/2)*spacing/L,w,h0,h1,kind)
def vigas(s,seg,n,h,mat="accent"):
    a,b=seg
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,h-0.14,h+0.08,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th)
    # Massing/roof (stage-6 fix round integrated; see README)
    s.walls(-26.0,15.6,12.0,31.5,0,EAVE)
    s.roof_hip(-26.0,15.6,12.0,31.5,EAVE,TOTAL,7.5,over=0.55)
    parapet(s,-23.5,15.6,0.5,18.0,5.6,drop=0.55,cap='trim')  # pale flat roof, not tile  # south addition demoted hard: lower, plainer, parapeted (was dominant slab)
    parapet(s,-32.5,24.3,-32.3,0.5,5.2,drop=0.55,cap='trim')
    # Openings/features
    N=((-26.0,31.5),(15.6,31.5))
    bank(s,N,(0.18,0.36,0.64,0.82),2,1.35,1.2,1.2,4.0)  # paired 2/2 metal sash
    row(s,N,(0.08,0.18,0.28,0.38,0.5,0.62,0.72,0.82,0.92),1.25,5.1,8.0)
    s.win(N,0.5,2.3,0.1,3.9,'arch')
    S=((24.3,-32.3),(-32.5,-32.3))
    row(s,S,(0.14,0.32,0.5,0.68,0.86),1.1,1.15,3.1)  # addition windows smaller/fewer, one tall row + clerestory
    row(s,S,(0.14,0.32,0.5,0.68,0.86),1.0,3.7,4.75)
    row(s,((24.3,-32.3),(24.3,0.5)),(0.3,0.65),1.05,1.15,3.1)
    row(s,((-32.5,0.5),(-32.5,-32.3)),(0.3,0.65),1.05,1.15,3.1)
    # Materials/refinement + stage-6 judge fixes
    s.band(-26.0,15.6,12.0,31.5,8.65,9.2,mat='trim',off=0.1)  # cornice of raised original hall
    s.box(-8.6,-1.8,31.48,31.92,4.05,5.15,mat='accent')  # glazed polychrome-tile entry surround (teal accent)
    s.win(N,0.5,2.7,0.05,4.35,'arch')
    for k in range(5): s.box(-7.9+k*1.35,-7.35+k*1.35,31.9,32.02,4.35,4.9,mat='trim')  # tile relief blocks
    s.box(-9.6,-0.8,31.45,31.95,8.2,8.72,mat='trim')  # relief over north first-floor fenestration / cornice
    for u in (-9.6,-0.8):  # cornice urns at each end above entry
        s.cyl(u,31.7,0.36,8.72,9.45,mat='trim',seg=10)
        s.cone(u,31.7,0.45,9.45,10.2,mat='trim',seg=10)
    s.steps(((-26.0,31.5),(15.6,31.5)),0.5,w=3.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 10.8 m from 2.5-story form; Overture height 9.61 m between eave and ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
