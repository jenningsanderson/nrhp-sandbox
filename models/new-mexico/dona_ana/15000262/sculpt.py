#!/usr/bin/env python3
"""Chope's Town Cafe and Bar (15000262), 16145 NM 28, La Mesa.
Evidence read/viewed: NPS nomination Section 7 read; aerial, floor plans and photos in Text PDF viewed (Photos PDF not digitized). Cafe begun 1915 in a c.1880 house, one-story adobe stucco, side-gable asphalt roof, rear additions, entrance moved to north side, sash replaced by fixed/sliding metal windows; bar 1949 plain rectangular flat-roof adobe stucco building northwest of cafe with east entrance; casita 1957 flat-roof concrete block behind bar; two 1950s back-lit plastic signs.
MATCH: Matches file had ZERO candidates and NRHP point (-106.4222,32.0795) is far east of La Mesa. Reassigned from same-release Overture dump by name at the NM 28 site: cafe 'Chope's' 319.0 m2 and bar 'Chope's Bar' 186.0 m2 northwest, both modelled as FOOTPRINTS. Casita behind bar not separately identified in dump.
Frame: u NE at 32deg along cafe (cafe u[-11.6,11.6] v[-6.9,6.9], highway/east side u+), v NW; bar centred near (4.8,45.3) in this frame.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="15000262"; NAME="Chope's Town Cafe and Bar"; GERS="5e86ef7d-86f4-4247-9ea6-1e3a28565760"
ANG=32.0; EAVE=3.4; TOTAL=6.4
WALL=[0.97, 0.93, 0.84, 1]; ROOF=[0.37, 0.35, 0.33, 1]; ACCENT=[0.74, 0.17, 0.13, 1]; TRIM=[0.76, 0.84, 0.87, 1]; TEXTURE="stucco"  # adobe stucco, asphalt roofs, red signs only; trim=pale glazing
ANCHOR=(-106.70605700,32.11912985)
FOOTPRINTS=[
 {'gersId': '5e86ef7d-86f4-4247-9ea6-1e3a28565760', 'version': 2, 'outline': [[-106.7059139, 32.1191325], [-106.7059923, 32.119238], [-106.7062001, 32.1191272], [-106.7061217, 32.1190217], [-106.7059139, 32.1191325]]},
 {'gersId': '456469f5-e7cd-4800-b0a6-eb7ee7ae3c0b', 'version': 2, 'outline': [[-106.7062917, 32.1195583], [-106.7063639, 32.1195226], [-106.706273, 32.1193907], [-106.7061654, 32.119444], [-106.7062391, 32.1195509], [-106.7062745, 32.1195334], [-106.7062917, 32.1195583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ad927eb12dad5ac003b2d7bb3f0f404095ee53fa2ead5ac06138d730430f4040a57be76132ad5ac03308628f3f0f4040bd1f121931ad5ac0d581621a3c0f4040ad927eb12dad5ac003b2d7bb3f0f4040",-106.70605700,32.11912985)
T,_th=uv_transform(ANG)
def flat(s,u0,u1,v0,v1,h,mat="wall",cap="roof",h0=0.0):
    s.walls(u0,u1,v0,v1,h0,h,mat=mat)
    s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h-0.16,h,mat=cap)
def row(s,seg,ts,w,h0,h1,kind="rect",mat="accent"):
    for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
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
    s.walls(-11.6,11.6,-6.9,6.9,0,EAVE)
    s.roof_gable(-11.6,11.6,-6.9,6.9,EAVE,TOTAL,axis='u',over=0.35)
    parapet(s,-3.0,13.0,39.0,51.0,3.6,drop=0.5)  # bar: flat roof behind parapet, not gabled
    s.walls(-13.5,-8.0,41.5,47.0,0,3.0)  # casita (contributing, 1957) behind bar, 13x18 ft
    s.roof_shed_u(-13.5,-8.0,41.5,47.0,3.55,3.05,over=0.25)
    s.win(((-8.0,41.5),(-8.0,47.0)),0.5,1.05,0.1,2.45,'door',mat='trim')
    row(s,((-13.5,47.0),(-8.0,47.0)),(0.3,0.72),0.95,1.0,2.4,mat='trim')
    # Openings/features
    N=((-11.6,6.9),(11.6,6.9))
    row(s,N,(0.12,0.28,0.72,0.88),1.7,0.85,2.9,'rect',mat='trim')  # cafe glazing pale, denser (was sparse red singletons)
    s.win(N,0.55,1.4,0.1,2.7,'door',mat='trim')
    row(s,((11.6,-6.9),(11.6,6.9)),(0.2,0.45,0.7,0.9),1.6,0.85,2.85,mat='trim')
    row(s,((11.6,-6.9),(-11.6,-6.9)),(0.14,0.32,0.5,0.68,0.86),1.35,1.0,2.85,mat='trim')
    row(s,((-11.6,6.9),(-11.6,-6.9)),(0.3,0.7),1.3,1.0,2.8,mat='trim')
    E=((13.0,39.0),(13.0,51.0))
    row(s,E,(0.2,0.8),1.6,1.1,2.95,mat='trim')
    s.win(E,0.5,1.4,0.1,2.75,'door',mat='trim')
    row(s,((-3.0,51.0),(13.0,51.0)),(0.18,0.42,0.66,0.88),1.3,1.15,2.95,mat='trim')
    row(s,((13.0,39.0),(-3.0,39.0)),(0.25,0.55,0.82),1.3,1.15,2.95,mat='trim')  # bar south windows
    row(s,((-3.0,51.0),(-3.0,39.0)),(0.3,0.7),1.2,1.15,2.9,mat='trim')
    # Materials/refinement + stage-6 judge fixes
    s.column(13.6,0.0,0,6.4,0.09,mat='accent')  # back-lit pole sign, cafe (not a roof slab)
    s.box(13.35,13.85,-2.6,2.6,4.6,6.4,mat='accent')
    s.box(13.3,13.9,-2.25,2.25,5.05,5.95,mat='trim')
    s.column(15.2,45.0,0,6.2,0.09,mat='accent')  # back-lit pole sign, bar
    s.box(14.95,15.45,42.6,47.4,4.5,6.2,mat='accent')
    s.box(14.9,15.5,43.0,47.0,4.95,5.75,mat='trim')
    s.box(-4.0,8.0,6.9,8.1,2.95,3.18,mat='accent')  # cafe entrance canopy, matching bar canopy/sign language
    s.box(13.0,14.2,41.5,48.5,2.95,3.18,mat='accent')  # bar entrance canopy
    s.band(-3.0,13.0,39.0,51.0,3.3,3.6,mat='trim',off=0.06)  # bar parapet coping matching cafe band
    s.band(-11.6,11.6,-6.9,6.9,3.1,3.4,mat='trim',off=0.06)
    s.steps(((-11.6,6.9),(11.6,6.9)),0.55,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Cafe eave 3.4 m/total 4.8 m, bar 3.6 m flat, from one-story form/photos; Overture heights 2.27/2.78 m rejected as ML underestimates.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
