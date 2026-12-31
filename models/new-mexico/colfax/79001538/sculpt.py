#!/usr/bin/env python3
"""Cowan, R. H., Livery Stable (79001538), 220 Maxwell Ave., Springer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (west facade/south side, interiors). 1883 livery stable 50x140 ft, random ashlar sandstone, pitched green composition roof, west facade gable with rose window centred over entrance and inscription/date, big sliding glass/wood door flanked by 2/2 windows, shaped wood lintels, 12-inch roofline drop near midpoint, small high stall windows on north wall, hay-loft door under eaves at east end.
MATCH: Score 55.1, name-sim 0.83 'R.H. Cowan Livery Stable', 648.3 m2, 43.2x14.6 m outline matching nomination 42.7x15.2 m. Accepted.
Frame: u east at -0.4deg (west gable facade u=-21.6, east hay-loft end u=21.6), v north across 14.6 m.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="79001538"; NAME="Cowan, R. H., Livery Stable"; GERS="c3346160-14a3-4439-ae5f-145d2524457f"
ANG=-0.4; EAVE=5.0; TOTAL=7.6
WALL=[0.72, 0.52, 0.34, 1]; ROOF=[0.2, 0.4, 0.3, 1]; ACCENT=[0.3, 0.2, 0.13, 1]; TEXTURE="ashlar"
ANCHOR=(-104.59540950,36.35967122)
FOOTPRINTS=[
 {'gersId': 'c3346160-14a3-4439-ae5f-145d2524457f', 'version': 3, 'outline': [[-104.5956499, 36.3597383], [-104.5956509, 36.3596065], [-104.5951691, 36.3596042], [-104.5951681, 36.3597359], [-104.5956499, 36.3597383]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006717c2201f265ac02fcf94e70b2e42404fd5f3241f265ac0ea76f695072e4240bf05234017265ac08b40ab82072e4240d647f13b17265ac03bd972d30b2e42406717c2201f265ac02fcf94e70b2e4240",-104.59540950,36.35967122)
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
    s.walls(-21.6,21.6,-7.3,7.3,0,EAVE)
    s.roof_gable(-21.6,0.5,-7.3,7.3,EAVE,TOTAL,axis='u',over=0.35)  # west roof, higher
    s.roof_gable(0.5,21.6,-7.3,7.3,EAVE-0.3,TOTAL-0.3,axis='u',over=0.35,gable='roof')  # 12-inch roofline drop at midpoint
    # Openings/features
    W=((-21.6,-7.3),(-21.6,7.3))
    s.win(W,0.5,4.4,0.05,4.1,'door')  # big sliding west door
    s.box(-21.78,-21.6,-2.1,2.1,4.12,4.34,mat='accent')  # sliding-door track
    row(s,W,(0.15,0.85),1.3,1.2,3.45)
    s.win(W,0.5,1.7,5.15,6.85,'disc')  # rose window over entrance
    row(s,((-21.6,7.3),(21.6,7.3)),(0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.92),0.8,3.4,4.6)  # small high stall windows, north
    row(s,((21.6,-7.3),(-21.6,-7.3)),(0.18,0.42,0.66,0.88),1.05,1.3,3.2)
    s.win(((21.6,-7.3),(21.6,7.3)),0.5,1.7,3.5,5.3,'door')
    s.win(((21.6,-7.3),(21.6,7.3)),0.5,2.6,0.1,3.4,'door')
    # Materials/refinement + stage-5 judge fixes
    s.box(-21.84,-21.56,-2.9,2.9,4.42,5.02,mat='trim')  # inscription/date panel over door
    for k in range(9): s.box(-21.88,-21.8,-2.4+k*0.6,-2.12+k*0.6,4.58,4.86,mat='accent')
    s.band(-21.6,0.0,-7.3,7.3,4.75,5.0,mat='trim',off=0.06)
    s.band(0.0,21.6,-7.3,7.3,4.45,4.7,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0 m/total 7.6 m from 50 ft width, roof pitch and photo; Overture height 3.71 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
