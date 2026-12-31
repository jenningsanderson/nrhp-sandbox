#!/usr/bin/env python3
"""Casa del Gavilan (100001882), 570 NM 21 S, 5.7 mi. S of Cimmaron, Cimmaron.
Evidence read/viewed: NPS nomination Section 7 read; floor plan, photo key and interior/exterior images in Text PDF viewed (Photos endpoint placeholder). 1912 one-story Pueblo Revival house, white stucco, about 9,300 sq ft around an enclosed courtyard, varying roof heights and multi-level pueblo silhouette, raised parapets, exposed vigas, rounded window openings, eleven mostly tall chimneys, east main entrance and public rooms, north bedroom wing, south kitchen wing, guest house southwest, 1970s porte-cochere at main entrance.
MATCH: Matches file had ZERO candidates. Reassigned from same-release Overture dump: main courtyard footprint 751.7 m2 centred about 27 m from NRHP point, only large building within 297 m, 27-point courtyard outline matching floor plan; guest house 199.7 m2 southwest modelled as second FOOTPRINT. Isolation+size+plan evidence.
Frame: u east, v north (grid axes); main ring masses inside u[-25.9,22.8] v[-24.1,16.0] around courtyard void; guest house centred near (-22.6,-10.9).
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="100001882"; NAME="Casa del Gavilan"; GERS="0d013877-075f-4df0-8d4c-e6b020c424f8"
ANG=0.0; EAVE=4.8; TOTAL=6.3
WALL=[1.0, 0.99, 0.96, 1]; ROOF=[0.90, 0.86, 0.78, 1]; ACCENT=[0.26, 0.17, 0.11, 1]; TRIM=[0.94, 0.9, 0.82, 1]; TEXTURE="stucco"  # white stucco (lightened: read tan), pale flat roofs, dark wood vigas
ANCHOR=(-104.97705635,36.43607352)
FOOTPRINTS=[
 {'gersId': '0d013877-075f-4df0-8d4c-e6b020c424f8', 'version': 1, 'outline': [[-104.9770228, 36.4359482], [-104.9769866, 36.4359482], [-104.9769866, 36.4359438], [-104.9769048, 36.4359438], [-104.9769048, 36.4360437], [-104.9768015, 36.4360437], [-104.9768015, 36.4361019], [-104.9769048, 36.4361019], [-104.9769048, 36.4361882], [-104.9769725, 36.4361882], [-104.9769866, 36.4361882], [-104.97712, 36.4361882], [-104.97712, 36.4362179], [-104.9772568, 36.4362179], [-104.9772568, 36.4361909], [-104.9773453, 36.4361909], [-104.9773453, 36.4361213], [-104.9772421, 36.4361213], [-104.9772421, 36.43613], [-104.9769866, 36.43613], [-104.9769866, 36.4360129], [-104.9770228, 36.4360129], [-104.9770228, 36.4360134], [-104.9771589, 36.4360134], [-104.9771589, 36.4358554], [-104.9770228, 36.4358554], [-104.9770228, 36.4359482]]},
 {'gersId': '87005c89-051f-4bb5-b993-ffe8565ead85', 'version': 2, 'outline': [[-104.9773105, 36.4359768], [-104.9773105, 36.4358608], [-104.9772327, 36.4358608], [-104.9772327, 36.4359881], [-104.9771965, 36.4359881], [-104.9771965, 36.4360388], [-104.9773816, 36.4360388], [-104.9773816, 36.4360081], [-104.9773842, 36.4360081], [-104.9773842, 36.4359768], [-104.9773105, 36.4359768]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001b000000915ca38a873e5ac002e08e26cd37424056e8cdf2863e5ac002e08e26cd37424056e8cdf2863e5ac06df2a501cd3742408cd3b59b853e5ac06df2a501cd3742408cd3b59b853e5ac03c90ab47d0374240c24b70ea833e5ac03c90ab47d0374240c24b70ea833e5ac09a1ce32fd23742408cd3b59b853e5ac09a1ce32fd23742408cd3b59b853e5ac057f3d203d5374240d925aab7863e5ac057f3d203d537424056e8cdf2863e5ac057f3d203d53742401f115322893e5ac057f3d203d53742401f115322893e5ac00437f7fcd5374240cbf21a608b3e5ac00437f7fcd5374240cbf21a608b3e5ac00a28791ad53742408e194dd38c3e5ac00a28791ad53742408e194dd38c3e5ac0654ba0d2d23742408ff172228b3e5ac0654ba0d2d23742408ff172228b3e5ac0f9669b1bd337424056e8cdf2863e5ac0f9669b1bd337424056e8cdf2863e5ac02b114d45cf374240915ca38a873e5ac02b114d45cf374240915ca38a873e5ac013cf7e49cf374240b49f7bc5893e5ac013cf7e49cf374240b49f7bc5893e5ac07b64181cca374240915ca38a873e5ac07b64181cca374240915ca38a873e5ac002e08e26cd374240",-104.97705635,36.43607352)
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
        s.box(u-0.18,u+0.18,v-0.18,v+0.18,h-0.22,h+0.14,mat=mat)  # chunky viga ends, read at scale

def build():
    s=UVSculptor(PTS,T,_th)
    # Massing/roof (stage-6 fix round integrated; see README)
    parapet(s,-25.9,13.6,6.2,16.0,4.8,drop=0.7)  # flat roofs behind raised parapets, multi-level pueblo silhouette
    parapet(s,13.6,22.8,-3.3,12.7,5.2,drop=0.7)
    parapet(s,3.0,13.6,-14.3,-3.3,4.4,drop=0.7)
    parapet(s,-9.2,3.0,-24.1,-6.6,4.2,drop=0.7)
    parapet(s,-25.9,-16.6,-6.6,6.2,4.5,drop=0.7)
    parapet(s,-29.0,-14.0,-22.0,-5.0,3.8,drop=0.6)  # guest house
    # Openings/features
    E=((22.8,-3.3),(22.8,12.7))
    row(s,E,(0.12,0.28,0.72,0.88),1.55,0.95,3.55,'arch')  # larger rounded openings (were sparse/tiny)
    s.win(E,0.5,1.7,0.1,3.0,'door')
    row(s,((-25.9,16.0),(13.6,16.0)),(0.08,0.22,0.36,0.5,0.64,0.78,0.92),1.5,0.95,3.55,'arch')
    row(s,((13.6,-3.3),(22.8,-3.3)),(0.25,0.55,0.85),1.45,0.95,3.5,'arch')
    row(s,((-25.9,6.2),(-25.9,16.0)),(0.3,0.7),1.45,0.95,3.4,'arch')
    row(s,((3.0,-14.3),(3.0,-3.3)),(0.3,0.7),1.4,0.95,3.3,'arch')
    row(s,((13.6,-14.3),(-9.2,-14.3)),(0.1,0.3,0.5,0.7,0.9),1.5,0.95,3.35,'arch')
    row(s,((-9.2,-24.1),(3.0,-24.1)),(0.18,0.42,0.66,0.88),1.45,0.95,3.25,'arch')
    row(s,((-29.0,-22.0),(-14.0,-22.0)),(0.25,0.55,0.82),1.35,0.95,3.0,'arch')
    row(s,((-29.0,-5.0),(-14.0,-5.0)),(0.22,0.5,0.78),1.05,1.1,2.95,'arch')
    s.win(((-14.0,-22.0),(-14.0,-5.0)),0.5,1.25,0.1,2.7,'door')
    # Materials/refinement + stage-6 judge fixes
    for u,v in ((-20,11),(-6,11),(7,11),(18,5),(8,-9),(-3,-15),(-21,-13),(18,-1),(-13,11),(18,10),(-22,-18)):
        s.chimney(u,v,4.4,6.3,0.72)  # eleven chimneys per Section 7
    vigas(s,((22.8,-3.3),(22.8,12.7)),11,4.55)  # exposed viga ends, east front, denser
    vigas(s,((-25.9,16.0),(13.6,16.0)),20,4.15)
    vigas(s,((-9.2,-24.1),(3.0,-24.1)),8,3.55)
    vigas(s,((13.6,-14.3),(-9.2,-14.3)),12,3.8)
    porch(s,22.8,27.6,-3.5,3.5,0.18,3.45,'E',n=5)  # porte-cochere enlarged, flat roof on posts
    s.box(22.7,27.75,-3.65,3.65,3.45,3.85,mat='wall')  # porte-cochere parapeted roof slab
    vigas(s,((27.6,-3.5),(27.6,3.5)),7,3.3)
    s.band(13.6,22.8,-3.3,12.7,4.85,5.2,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m/total 6.2 m at parapets/chimneys from one-story pueblo form and images; no Overture height for main house. Inference flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
