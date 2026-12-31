#!/usr/bin/env python3
"""Air Science (88001546), NE corner of N. Horseshoe and Espina St., NMSU, Las Cruces.
Evidence read/viewed: NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1907 Trost and Trost three-story California Mission Revival masonry/stucco building (brick plastered over), French tile hip roof with overhang and rafter extensions, arched entry with relief crest/keystone, single door with sidelites and arched transom, arched second-floor windows, large oval vents below overhang, rectangular plan; now William Conroy Honors Center.
MATCH: Score 36.7, dist 3.3 m, 260.7 m2, Overture name 'William Conroy Honors Center' (renamed, same building). NMSU Center for the Arts north rejected. Accepted.
Frame: u SSE at -77.1deg along long block u[-10.0,9.6], v ENE; Horseshoe/east facade at v=8.1 (facade reading flagged, photos not digitized).
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="88001546"; NAME="Air Science"; GERS="a3c9657c-cd27-4f2e-8f96-14e722923ceb"
ANG=-77.1; EAVE=8.5; TOTAL=10.5
WALL=[0.94, 0.88, 0.76, 1]; ROOF=[0.66, 0.34, 0.22, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-106.75580534,32.28325906)
FOOTPRINTS=[
 {'gersId': 'a3c9657c-cd27-4f2e-8f96-14e722923ceb', 'version': 2, 'outline': [[-106.7557447, 32.2833632], [-106.7558852, 32.2833361], [-106.7558599, 32.2832422], [-106.7558387, 32.2831634], [-106.7556982, 32.2831904], [-106.7557447, 32.2833632]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000600000005a8041f5eb05ac0e871ce3e45244040f261516c60b05ac05aa3795b44244040e7b6330260b05ac06decc84741244040466348a95fb05ac04b36c3b23e24404059a9fb5b5db05ac0454541953f24404005a8041f5eb05ac0e871ce3e45244040",-106.75580534,32.28325906)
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
    s.walls(-10.0,9.6,-5.4,8.1,0,EAVE)
    s.roof_hip(-10.0,9.6,-5.4,8.1,EAVE,TOTAL,5.2,over=0.55)
    # Openings/features
    E=((-10.0,8.1),(9.6,8.1))
    for h0,h1,kind in ((1.15,3.35,'rect'),(4.25,6.9,'arch')):  # three-story fenestration, regular bays
        row(s,E,(0.12,0.27,0.72,0.87),1.25,h0,h1,kind)
        row(s,((9.6,-5.4),(-10.0,-5.4)),(0.13,0.32,0.52,0.72,0.88),1.2,h0,h1,kind)
        row(s,((9.6,8.1),(9.6,-5.4)),(0.28,0.55,0.82),1.15,h0,h1,kind)
        row(s,((-10.0,-5.4),(-10.0,8.1)),(0.28,0.55,0.82),1.15,h0,h1,kind)
    row(s,E,(0.12,0.27,0.5,0.72,0.87),1.2,7.05,8.15,'arch')  # third level
    s.win(E,0.5,1.7,0.05,3.45,'arch')  # arched entry, sidelites/transom
    # Materials/refinement + stage-5 judge fixes
    s.band(-10.0,9.6,-5.4,8.1,8.05,8.5,mat='trim',off=0.09)
    for t in (0.22,0.5,0.78):
        s.win(((-10.0,8.1),(9.6,8.1)),t,1.05,7.15,8.05,'disc')
    s.box(-1.45,1.25,8.08,8.45,3.6,4.55,mat='trim')  # relief crest/keystone panel over entry
    s.win(E,0.5,0.8,4.65,5.45,'disc')
    vigas(s,((-10.0,8.1),(9.6,8.1)),13,8.28,mat='accent')  # rafter extensions under tile overhang
    s.steps(((-10.0,8.1),(9.6,8.1)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 10.5 m from three-story form; Overture height 6.02 m flagged as low. Inference.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
