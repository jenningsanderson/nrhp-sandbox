#!/usr/bin/env python3
"""Our Lady of Purification Catholic Church (85001386), Camino Real and 2nd St., Dona Ana.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (facade/tower, side elevation). Mid-19th-century adobe cruciform church, thick walls, originally flat viga/latilla roof, undulating parapet with dentil brick coping added 1920s, metal cross replacing small bell tower, two nichos in facade, large poured-concrete bell tower on east side c.1930, 6/6 windows, stone/cinder buttresses at transept corners and rear, twin-leaf entrance with small window above; 74.5 ft long, 23 ft nave, 40.5 ft transept.
MATCH: Top candidate score 57.3, dist 3.9 m, 141.2 m2, Overture name 'Our Lady of Purification Catholic Church Historic Site', cruciform outline 21.9x11.6 m fitting nomination dimensions. Larger named modern church northwest rejected. Accepted.
Frame: u SE at -54.4deg along nave (south facade u=13.5, rear u=-8.3), v NE; transept u[-4.1,1.1] v[-5.9,5.7], bell tower east side near facade.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="85001386"; NAME="Our Lady of Purification Catholic Church"; GERS="59dcefce-a060-40b4-8f54-7968a039382c"
ANG=-54.4; EAVE=5.0; TOTAL=9.5
WALL=[0.96, 0.93, 0.86, 1]; ROOF=[0.66, 0.58, 0.48, 1]; ACCENT=[0.32, 0.24, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-106.81703390,32.38716190)
FOOTPRINTS=[
 {'gersId': '59dcefce-a060-40b4-8f54-7968a039382c', 'version': 2, 'outline': [[-106.817048, 32.3871397], [-106.8169718, 32.3870491], [-106.8169253, 32.3870789], [-106.8170043, 32.3871677], [-106.8169783, 32.3871846], [-106.8170112, 32.3872208], [-106.8170362, 32.3872035], [-106.8170652, 32.3872355], [-106.8171076, 32.3872085], [-106.8170778, 32.3871755], [-106.8171063, 32.3871558], [-106.8170748, 32.3871232], [-106.817048, 32.3871397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000c8d0b1834ab45ac0db3d2fcb8d31404046b0164449b45ac01e392dd38a31404099b10d8148b45ac05f3c28cd8b3140403f4c67cc49b45ac0a5c810b68e314040ab025a5f49b45ac0e641d5438f314040ce1d58e949b45ac05d2a8073903140407ba933524ab45ac0c8b260e28f314040c82cd6cb4ab45ac0d42cd0ee9031404009d4ac7d4bb45ac0da1d520c903140406952af004bb45ac0fe277ff78e314040c2f638784bb45ac076ba3d528e314040b0181af44ab45ac0edc2c5408d314040c8d0b1834ab45ac0db3d2fcb8d314040",-106.81703390,32.38716190)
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
    parapet(s,1.0,13.5,-2.5,3.0,5.0,drop=0.75)  # flat viga roof behind parapet
    parapet(s,-4.1,1.1,-5.9,5.7,5.0,drop=0.75)  # transept
    parapet(s,-8.3,-3.6,-2.6,2.3,4.6,drop=0.7)
    s.walls(10.0,13.5,3.0,6.4,0,8.4)
    s.pyramid(11.75,4.7,2.0,1.95,8.4,9.5)
    for u,v in ((-4.1,-5.9),(-4.1,5.7),(1.1,-5.9),(1.1,5.7),(-8.3,-2.6),(-8.3,2.3)):
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,3.6,mat='wall')
    # Openings/features
    F=((13.5,-2.5),(13.5,3.0))
    s.win(F,0.5,1.7,0.1,3.1,'door')
    s.win(F,0.5,0.85,3.55,4.55,'arch')
    row(s,F,(0.14,0.86),0.7,2.9,4.1,'arch')
    row(s,((1.0,3.0),(13.5,3.0)),(0.3,0.65),0.95,1.5,3.6)
    row(s,((13.5,-2.5),(1.0,-2.5)),(0.35,0.7),0.95,1.5,3.6)
    s.win(((13.5,3.0),(13.5,6.4)),0.5,1.0,5.6,7.6,'arch')
    s.win(((10.0,6.4),(13.5,6.4)),0.5,1.0,5.6,7.6,'arch')
    row(s,((-4.1,-5.9),(1.1,-5.9)),(0.5,),1.0,1.6,3.7)
    row(s,((1.1,5.7),(-4.1,5.7)),(0.5,),1.0,1.6,3.7)
    # Materials/refinement + stage-5 judge fixes
    for i in range(9):  # undulating parapet with dentil coping, facade
        hh=5.0+0.42*abs(math.sin(i*math.pi/4))
        s.box(13.32,13.72,-2.45+i*0.62,-1.95+i*0.62,5.0,hh,mat='wall')
        s.box(13.3,13.74,-2.45+i*0.62,-1.95+i*0.62,hh,hh+0.14,mat='trim')
    vigas(s,((13.5,-2.5),(13.5,3.0)),7,4.62)  # viga ends under parapet
    for vv in (-1.55,1.55): s.win(((13.5,-2.5),(13.5,3.0)),(vv+2.5)/5.5,0.72,3.15,4.35,'arch')  # facade nichos
    s.column(7.0,0.25,5.0,6.7,0.06,mat='accent')
    s.box(6.55,7.45,0.17,0.33,6.05,6.22,mat='accent')
    s.column(11.75,4.7,9.5,10.7,0.055,mat='accent')
    s.box(11.35,12.15,4.62,4.78,10.15,10.3,mat='accent')
    s.steps(((13.5,-2.5),(13.5,3.0)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/parapet 5.0 m, total 9.5 m at bell tower/cross, from photos and Overture height 5.33 m for nave; tower height inference.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
