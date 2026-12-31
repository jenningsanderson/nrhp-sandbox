#!/usr/bin/env python3
"""Dunbar, Paul Laurence, Elementary School (100000630), 325 Holguin Rd., Vado.
Evidence read/viewed: NPS nomination Section 7 read; exterior/interior photos and floor plan in Text PDF viewed (Photos endpoint placeholder). 1926 rectangular red-brick school with mottled white bands, symmetrical east facade with centre entrance and a window each side, low-pitch hip asphalt roof, gabled vents north/south, north/south banks of four windows, rear centre entrance with bank of four each side, three chimneys, concrete steps/ramp, double steel doors with transom.
MATCH: Score 90 point-in-footprint, 375.3 m2; outline main N-S block plus north wing matches floor plan. Accepted.
Frame: u northward at 88.8deg (main block u[-25.6,6.6]), v westward; east main facade at v=-8.1, rear west at v=2.5, north wing u[6.6,12.5] v[-0.7,6.3].
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="100000630"; NAME="Dunbar, Paul Laurence, Elementary School"; GERS="1afa326a-20a4-4322-b327-d1bcc54da206"
ANG=88.8; EAVE=3.6; TOTAL=5.8
WALL=[0.6, 0.27, 0.21, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.2, 0.21, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-106.66276955,32.11830134)
FOOTPRINTS=[
 {'gersId': '1afa326a-20a4-4322-b327-d1bcc54da206', 'version': 4, 'outline': [[-106.6628335, 32.1184155], [-106.6628349, 32.1183611], [-106.6627947, 32.1183603], [-106.6628018, 32.1180707], [-106.6626892, 32.1180687], [-106.662682, 32.1183594], [-106.6627608, 32.1183608], [-106.6627595, 32.1184142], [-106.6628335, 32.1184155]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005e4c33dd6baa5ac074eb353d280f40406f8912e36baa5ac02ecfde74260f4040941d763a6baa5ac087d2286e260f4040b7ae3d586baa5ac0d38ed1f01c0f4040655af67f69aa5ac033970ae01c0f40407769c36169aa5ac04c169c66260f4040884446ac6aaa5ac06f905a72260f40404167d2a66aaa5ac0e5304e32280f40405e4c33dd6baa5ac074eb353d280f4040",-106.66276955,32.11830134)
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
    s.walls(-25.6,6.6,-8.1,2.5,0,EAVE)
    s.roof_hip(-25.6,6.6,-8.1,2.5,EAVE,TOTAL,4.6,over=0.35)
    s.walls(6.6,12.5,-0.7,6.3,0,3.4)
    s.roof_hip(6.6,12.5,-0.7,6.3,3.4,4.5,2.8,over=0.3)
    # Openings/features
    E=((-25.6,-8.1),(6.6,-8.1))
    bank(s,E,(0.2,0.8),2,1.6,1.35,1.05,3.05)  # symmetrical east facade
    s.win(E,0.5,1.7,0.15,2.75,'door')
    W=((6.6,2.5),(-25.6,2.5))
    bank(s,W,(0.21,0.79),4,1.35,1.1,1.05,3.05)  # rear banks of four
    s.win(W,0.5,1.4,0.15,2.7,'door')
    bank(s,((6.6,-8.1),(6.6,2.5)),(0.5,),4,1.55,1.2,1.05,3.05)  # north bank of four
    bank(s,((-25.6,2.5),(-25.6,-8.1)),(0.5,),4,1.55,1.2,1.05,3.05)  # south bank of four
    row(s,((6.6,6.3),(12.5,6.3)),(0.3,0.7),1.15,1.1,2.9)
    # Materials/refinement + stage-5 judge fixes
    s.band(-25.6,6.6,-8.1,2.5,3.22,3.58,mat='trim',off=0.07)  # mottled white banding
    s.band(-25.6,6.6,-8.1,2.5,0.92,1.08,mat='trim',off=0.06)
    for uu in (-24.2,5.2):  # gabled roof vents, north/south ends
        s.box(uu-0.75,uu+0.75,-3.55,-2.05,4.35,5.15,mat='wall')
        s.pyramid(uu,-2.8,0.95,0.95,5.15,5.75)
    for u in (-20.0,-9.5,1.0): s.chimney(u,-2.8,4.2,5.5,0.75)
    s.steps(((-25.6,-8.1),(6.6,-8.1)),0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m/total 4.8 m from one-story form and photo proportion; Overture height 3.41 m is below modelled ridge, flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
