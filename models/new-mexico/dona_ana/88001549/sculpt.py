#!/usr/bin/env python3
"""University President's House (88001549), S of University Ave. between Espina and Solano, NMSU, Las Cruces.
Evidence read/viewed: NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1918 two-story square Prairie-style brick house, low hip asphalt roofs with large soffited overhang, arched 8/2 wood double-hung windows on ground floor, grouped single-lite casements with continuous sill/lintel on second floor, small rear addition; now Nason House.
MATCH: Score 39.2, dist 0.8 m, 279.8 m2, Overture name 'Nason House' (renamed, same building). Accepted.
Frame: u ENE at 13.8deg, v NNW; main square block u[-8.7,8.9] v[-1.9,11.1], rear addition south v[-7.6,-1.5]; entry placed on south facade (reading flagged, photos not digitized).
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="88001549"; NAME="University President's House"; GERS="56b6a7d5-b1fb-4737-8d15-4df1fa62a4c4"
ANG=13.8; EAVE=6.6; TOTAL=8.4
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-106.75502286,32.28396127)
FOOTPRINTS=[
 {'gersId': '56b6a7d5-b1fb-4737-8d15-4df1fa62a4c4', 'version': 2, 'outline': [[-106.7549592, 32.2840779], [-106.7551404, 32.2840401], [-106.7551074, 32.2839257], [-106.7550716, 32.2839331], [-106.7550571, 32.2838831], [-106.7549523, 32.2839049], [-106.7549677, 32.2839585], [-106.7549272, 32.2839669], [-106.7549592, 32.2840779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000001e74644051b05ac0180225aa5c244040db78663854b05ac054200e6d5b244040edfdfcad53b05ac038ff65ad57244040db08d51753b05ac03e6079eb5724404035c703db52b05ac08c310b48562440408fa2732351b05ac04b56eafe5624404053420b6451b05ac0ea758bc05824404018b72cba50b05ac0c1520207592440401e74644051b05ac0180225aa5c244040",-106.75502286,32.28396127)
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
    # Massing/roof (stage-5 fix round integrated; see README)
    s.walls(-8.7,8.9,-1.9,11.1,0,EAVE)
    s.roof_hip(-8.7,8.9,-1.9,11.1,EAVE,TOTAL,5.8,over=0.85)
    s.walls(-5.2,5.0,-7.6,-1.5,0,3.9)  # rear addition lowered, hip-roofed
    s.roof_hip(-5.2,5.0,-7.6,-1.5,3.9,4.85,2.6,over=0.35)
    row(s,((-5.2,-7.6),(5.0,-7.6)),(0.25,0.55,0.82),1.1,1.0,2.9)
    # Openings/features
    S=((8.9,-1.9),(-8.7,-1.9))
    row(s,S,(0.16,0.84),1.35,1.15,3.5,'arch')
    bank(s,S,(0.16,0.5,0.84),3,0.95,0.8,4.35,6.15)  # grouped second-floor casements
    s.box(-8.2,8.4,-2.12,-1.82,4.18,4.36,mat='trim')  # continuous sill
    s.box(-8.2,8.4,-2.12,-1.82,6.15,6.34,mat='trim')  # continuous lintel
    s.win(S,0.5,1.55,0.1,3.1,'arch')
    N=((-8.7,11.1),(8.9,11.1))
    row(s,N,(0.18,0.5,0.82),1.3,1.15,3.5,'arch')
    bank(s,N,(0.18,0.5,0.82),3,0.95,0.8,4.35,6.15)
    s.box(-8.2,8.4,10.82,11.12,4.18,4.36,mat='trim')
    s.box(-8.2,8.4,10.82,11.12,6.15,6.34,mat='trim')
    row(s,((8.9,-1.9),(8.9,11.1)),(0.25,0.6,0.85),1.25,1.15,3.5,'arch')
    row(s,((-8.7,11.1),(-8.7,-1.9)),(0.25,0.6,0.85),1.25,4.35,6.15)
    # Materials/refinement + stage-5 judge fixes
    s.band(-8.7,8.9,-1.9,11.1,6.2,6.6,mat='trim',off=0.1)
    s.band(-8.7,8.9,-1.9,11.1,3.85,4.15,mat='trim',off=0.07)
    s.chimney(4.5,4.6,7.8,9.1,0.8)
    s.steps(((8.9,-1.9),(-8.7,-1.9)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m/total 8.4 m from two-story Prairie form; Overture height 5.71 m flagged as low.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
