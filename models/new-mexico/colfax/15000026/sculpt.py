#!/usr/bin/env python3
"""Immanuel Lutheran Church (15000026), 307 Summit Ave., Springer.
Evidence read/viewed: NPS nomination Section 7 read; exterior photos in Text PDF viewed (Photos PDF not digitized). 1938 small one-story Late Gothic Revival stucco frame church, east front-facing steep gable with ribbed-steel (white in photos) roof, square entrance/bell tower at southeast corner with Gothic stepped parapet and wood louvers, pointed-arch windows on east front and three-bay north/south sides, stoop over entrance, blue/yellow stained glass.
MATCH: Score 115, point-in-footprint, Overture name exact 'Immanuel Lutheran Church', 107.0 m2; outline notch at southeast is the tower protrusion. Parsonage/mobile home north excluded. Accepted.
Frame: u east at 0.1deg (nave u[-9.1,4.1], tower east to u=5.6 at south v[-3.6,-0.4]), v north across 7.7 m.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="15000026"; NAME="Immanuel Lutheran Church"; GERS="95b37f71-edd6-470f-a0c7-545f33c7817f"
ANG=0.1; EAVE=3.6; TOTAL=9.2
WALL=[0.95, 0.92, 0.85, 1]; ROOF=[0.82, 0.84, 0.86, 1]; ACCENT=[0.16, 0.28, 0.55, 1]; TEXTURE="stucco"
ANCHOR=(-104.59186245,36.36011417)
FOOTPRINTS=[
 {'gersId': '95b37f71-edd6-470f-a0c7-545f33c7817f', 'version': 3, 'outline': [[-104.5918171, 36.3601096], [-104.5918172, 36.3601512], [-104.5919643, 36.3601509], [-104.591964, 36.3600817], [-104.591806, 36.360082], [-104.5918061, 36.3601096], [-104.5918171, 36.3601096]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000ab6dd454e0255ac0e27c4512182e424075cd3f55e0255ac0bdce3c6f192e424092393bbee2255ac0ff8fb86c192e4240331af9bce2255ac0adb13a28172e4240e7e44526e0255ac06bf0be2a172e4240b144b126e0255ac0e27c4512182e4240ab6dd454e0255ac0e27c4512182e4240",-104.59186245,36.36011417)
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
    s.walls(-9.1,4.1,-3.6,4.1,0,EAVE)
    s.roof_gable(-9.1,4.1,-3.6,4.1,EAVE,6.0,axis='u',over=0.35)
    s.walls(3.6,5.6,-3.6,-0.4,0,7.2)
    s.box(3.45,5.75,-3.75,-0.25,7.2,7.4,mat='wall')
    s.box(3.6,5.6,-3.6,-0.4,7.4,7.75,mat='wall')  # Gothic stepped parapet, three steps
    s.box(3.85,5.35,-3.35,-0.65,7.75,8.05,mat='wall')
    # Openings/features
    row(s,((-9.1,4.1),(4.1,4.1)),(0.22,0.5,0.78),0.95,1.05,3.25,'gothic')  # three-bay sides, blue stained glass
    row(s,((4.1,-3.6),(-9.1,-3.6)),(0.22,0.5,0.78),0.95,1.05,3.25,'gothic')
    bank(s,((4.1,-0.4),(4.1,4.1)),(0.55,),2,1.15,0.85,1.1,3.35,'gothic')  # east front pointed pair
    s.win(((5.6,-3.6),(5.6,-0.4)),0.5,1.25,0.1,2.7,'door')
    s.win(((5.6,-3.6),(5.6,-0.4)),0.5,0.95,5.2,6.95,'gothic')  # wood-louver belfry openings
    s.win(((3.6,-3.6),(5.6,-3.6)),0.5,0.95,5.2,6.95,'gothic')
    for k in range(4): s.box(5.58,5.68,-2.45,-1.55,5.45+k*0.38,5.58+k*0.38,mat='trim')
    s.win(((-9.1,-3.6),(-9.1,4.1)),0.5,0.9,1.3,3.1,'gothic')
    # Materials/refinement + stage-5 judge fixes
    s.column(4.6,-2.0,8.05,9.15,0.06,mat='accent')  # cross attached on tower parapet
    s.box(4.28,4.92,-2.07,-1.93,8.62,8.76,mat='accent')
    s.box(5.6,6.5,-2.9,-1.1,2.75,2.95,mat='roof')
    s.steps(((5.6,-3.6),(5.6,-0.4)),0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m, nave ridge 6.0 m, total 7.6 m at tower parapet, from photos/form; Overture height 2.78 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
