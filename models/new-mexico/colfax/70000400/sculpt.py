#!/usr/bin/env python3
"""Mills House (70000400), 509 1st St., Springer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (southwest exterior, interior). Three-story adobe house painted white, dark metal mansard roof (Overture roof_shape=mansard), faces south, two-story wooden porch enclosing three sides, green trim, four chimneys, paired windows with shutters, dormers to third story, double-door entrance with rose-glass transom, larger west wing.
MATCH: Score 115, Overture name exact 'Mills House', 397.5 m2, mansard roof_shape agrees. Accepted.
Frame: u east at -0.2deg (main block u[-19.4,6.1]), v north; south facade v=-8.1, porches south/east/west.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="70000400"; NAME="Mills House"; GERS="db5f1ad8-4979-41d5-8151-17696942f140"
ANG=-0.2; EAVE=6.8; TOTAL=10.4
WALL=[1.0, 0.99, 0.96, 1]; ROOF=[0.22, 0.25, 0.28, 1]; ACCENT=[0.13, 0.40, 0.27, 1]; TRIM=[0.96, 0.95, 0.91, 1]; TEXTURE="stucco"  # white-painted adobe, dark metal mansard, green trim
ANCHOR=(-104.59225992,36.35729414)
FOOTPRINTS=[
 {'gersId': 'db5f1ad8-4979-41d5-8151-17696942f140', 'version': 3, 'outline': [[-104.5921922, 36.3573023], [-104.592192, 36.3573304], [-104.5922654, 36.3573306], [-104.5922652, 36.3573633], [-104.5924755, 36.3573639], [-104.5924761, 36.3572213], [-104.5921918, 36.3572205], [-104.5921916, 36.3572534], [-104.5921748, 36.3572534], [-104.5921746, 36.3573023], [-104.5921922, 36.3573023]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000090fc1c7ae6255ac08ea4ee14bc2d4240fb3c4679e6255ac0edeea600bd2d42405ae322ade7255ac0166e5402bd2d4240c5234cace7255ac03425a314be2d42409a0b5c1eeb255ac0b1a2ab19be2d4240584ae020eb255ac0a177746db92d4240667d6f78e6255ac0fa7abe66b92d4240d2bd9877e6255ac041b1ba7aba2d4240fbe02131e6255ac041b1ba7aba2d424067214b30e6255ac08ea4ee14bc2d424090fc1c7ae6255ac08ea4ee14bc2d4240",-104.59225992,36.35729414)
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
    s.walls(-19.4,6.1,-8.1,7.6,0,EAVE)
    mansard(s,-19.55,6.25,-8.25,7.75,EAVE,9.05,1.5)  # steep lower mansard slope (was shallow slab/hip)
    mansard(s,-18.05,4.75,-6.75,6.25,9.05,9.75,1.9)  # shallow upper mansard break + flat top
    s.band(-19.4,6.1,-8.1,7.6,6.55,6.85,mat='accent',off=0.09)  # green eave trim
    # Openings/features
    S=((6.1,-8.1),(-19.4,-8.1))
    row(s,S,(0.14,0.3,0.7,0.86),1.25,1.15,3.2)
    row(s,S,(0.14,0.3,0.5,0.7,0.86),1.25,4.15,6.15)
    s.win(S,0.5,1.7,0.15,3.0,'door')
    N=((-19.4,7.6),(6.1,7.6))
    row(s,N,(0.16,0.36,0.58,0.8),1.2,1.15,3.2)
    row(s,N,(0.16,0.36,0.58,0.8),1.2,4.15,6.15)
    row(s,((6.1,-8.1),(6.1,7.6)),(0.25,0.55,0.82),1.15,1.2,3.2)
    row(s,((-19.4,7.6),(-19.4,-8.1)),(0.25,0.55,0.82),1.15,4.15,6.15)
    # Materials/refinement + stage-6 judge fixes
    porch(s,-19.4,7.6,-9.9,-8.1,0.35,3.55,'S',n=9)  # two-story porch, south
    porch(s,6.1,7.9,-8.1,7.6,0.35,3.55,'E',n=6)  # east side
    porch(s,-21.2,-19.4,-8.1,7.6,0.35,3.55,'W',n=6)  # west side
    for vv in (-6.0,-2.0,2.0,6.0):
        s.column(7.55,vv,3.55,6.55,0.1); s.column(-20.85,vv,3.55,6.55,0.1)
    s.box(5.95,8.05,-8.25,7.75,6.55,6.78,mat='roof')
    s.box(-21.35,-19.25,-8.25,7.75,6.55,6.78,mat='roof')
    s.rail(((7.75,-8.0),(7.75,7.5)),3.9,4.75,n=11)
    s.rail(((-21.05,7.5),(-21.05,-8.0)),3.9,4.75,n=11)
    s.box(-19.6,7.8,-10.05,-7.95,6.55,6.78,mat='roof')
    s.box(-19.6,7.8,-10.08,-9.88,6.28,6.56,mat='accent')  # green porch fascia: porches read distinct from outline
    s.box(7.82,8.02,-8.25,7.75,6.28,6.56,mat='accent')
    s.box(-21.38,-21.18,-8.25,7.75,6.28,6.56,mat='accent')
    for i in range(9): s.column(-18.2+i*3.05,-9.55,3.55,6.55,0.1)
    s.rail(((-19.2,-9.7),(7.4,-9.7)),3.9,4.75,n=17)
    for u in (-15.0,-8.0,-1.0,3.5): s.dormer(u,-8.0,'S',7.0,1.15,1.7,1.6)  # dormers breaking steep mansard slope
    for u in (-12.0,-4.5,2.5): s.dormer(u,7.5,'N',7.0,1.15,1.7,1.6)
    for uu in (-15.9,-11.4,-3.4,1.1,5.0):  # green shutters flanking south paired windows
        s.box(uu-0.95,uu-0.68,-8.28,-8.08,1.15,3.2,mat='accent')
        s.box(uu+0.68,uu+0.95,-8.28,-8.08,1.15,3.2,mat='accent')
    for u,v in ((-16,3),(-8,-3),(0,3),(3,-4)): s.chimney(u,v,9.3,10.7,0.8)  # four chimneys above mansard
    s.band(-19.4,6.1,-8.1,7.6,6.45,6.8,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8 m/total 9.8 m from three-story mansard form and photo; Overture height 5.32 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
