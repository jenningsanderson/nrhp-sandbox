#!/usr/bin/env python3
"""Raton Armory (96000260), 901 S. 3rd St., Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (east gym facade, north foyer entries, south office wing). 1941 WPA armory, one-story plus basement, reinforced concrete, concrete walls with large window bays, barrel-vault roof in rolled asphalt, north foyer with stepped flat roof and three recessed entries, south office wing with stepped flat roof, parapet and concrete coping forming T-plan leg, faces S. 3rd St. with east side exposed basement, five large concrete piers dividing gym window bays, glass-block windows, chimney midway on south side, grey painted scored concrete, string course below parapet. Nomination title: Raton Convention-Recreation Center, built as Raton Armory.
MATCH: REASSIGNED to Overture-named 'Raton Convention Center' 1,354.6 m2, dist 25.3 m, T-plan outline; nomination title/current gymnasium-convention use confirms identity. Nearest unnamed 742.2 m2 warehouse east rejected.
Frame: u NE at 52.8deg, v NW; gym block u[6.7,27.0] v[-27.8,6.8], foyer/office leg west to u=-30.1, north entries at v=12.7.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="96000260"; NAME="Raton Armory"; GERS="bfda4198-9d81-4537-b552-b205ec5d64c9"
ANG=52.8; EAVE=7.0; TOTAL=8.9
WALL=[0.73, 0.73, 0.71, 1]; ROOF=[0.43, 0.43, 0.41, 1]; ACCENT=[0.19, 0.26, 0.33, 1]; TRIM=[0.87, 0.87, 0.83, 1]; TEXTURE="stucco"  # grey scored concrete, rolled-asphalt vault, glass block
ANCHOR=(-104.44370720,36.89239422)
FOOTPRINTS=[
 {'gersId': 'bfda4198-9d81-4537-b552-b205ec5d64c9', 'version': 2, 'outline': [[-104.4435982, 36.8926101], [-104.443651, 36.8926408], [-104.4436696, 36.8926217], [-104.4437109, 36.8925805], [-104.4437644, 36.8925207], [-104.4437116, 36.8924916], [-104.4437257, 36.892475], [-104.4436747, 36.8924461], [-104.443824, 36.8922906], [-104.4438473, 36.8923043], [-104.4439021, 36.89225], [-104.4438817, 36.8922359], [-104.4439251, 36.892189], [-104.443874, 36.8921542], [-104.443822, 36.8921979], [-104.4437416, 36.8921563], [-104.44355, 36.8923678], [-104.4434114, 36.8922892], [-104.4432746, 36.8924366], [-104.4435841, 36.8926261], [-104.4435982, 36.8926101]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000150000002064b4e9631c5ac026ca390c417242409df529c7641c5ac0a389c10d42724240af8e2d15651c5ac09799886d417242403d1867c2651c5ac00f46ec13407242404348cca2661c5ac063c0481e3e724240c6b656c5651c5ac034fa2c2a3d72424043797a00661c5ac0b1bfec9e3c72424002a4912a651c5ac0ac787eac3b724240844bc79c671c5ac09dc3109436724240bf7a81fe671c5ac0434afd06377242400c885ae4681c5ac091ed7c3f35724240bf32ca8e681c5ac0986835c934724240e897d244691c5ac0ec6cc83f33724240dc627e6e681c5ac099fedb1b32724240b3cf6394671c5ac0aa07718a33724240fbf72a43661c5ac0cfb5792d3272424003098a1f631c5ac07280aa1b397242401c6b35da601c5ac0794952883672424070896d9c5e1c5ac07160cd5c3b724240a3a190ae631c5ac02c877192417242402064b4e9631c5ac026ca390c41724240",-104.44370720,36.89239422)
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
    s.walls(6.7,27.0,-27.8,6.8,0,EAVE)
    barrel_v(s,6.55,27.15,-27.95,6.95,7.0,8.95)  # smooth barrel-vault gym roof, not sawtooth slabs
    parapet(s,-6.0,6.7,-13.0,12.7,5.2,drop=0.55)  # foyer stepped flat roof behind parapet
    parapet(s,-30.1,-6.0,-5.0,12.7,4.8,drop=0.55)  # office wing parapet + coping
    s.box(-2.0,6.7,8.0,12.7,5.2,5.85,mat='wall')  # foyer parapet step
    # Openings/features
    E=((27.0,-27.8),(27.0,6.8))
    row(s,E,(0.12,0.31,0.5,0.69,0.88),3.9,2.0,6.5)  # five glass-block bays between piers
    for hh in (3.1,4.2,5.3): s.box(26.92,27.12,-27.5,6.5,hh,hh+0.16,mat='trim')  # glass-block coursing
    N=((-30.1,12.7),(6.7,12.7))
    row(s,N,(0.14,0.3,0.46),1.5,1.2,3.6)
    for t in (0.72,0.84,0.96):  # three recessed foyer entries with frames
        s.win(N,t,1.7,0.1,3.3,'door')
        u=-30.1+36.8*t; s.box(u-1.25,u+1.25,12.62,12.95,3.3,3.75,mat='trim')
    row(s,((-30.1,-5.0),(-6.0,-5.0)),(0.16,0.38,0.6,0.84),1.4,1.2,3.5)
    row(s,((6.7,-27.8),(27.0,-27.8)),(0.2,0.5,0.8),1.4,2.4,5.8)
    # Materials/refinement + stage-6 judge fixes
    for i in range(6): s.box(26.85,27.35,-27.6+i*6.85,-26.7+i*6.85,0,7.35,mat='trim')
    s.band(-6.0,6.7,-13.0,12.7,4.85,5.2,mat='trim',off=0.08)  # string course on foyer only (was one rectangle spanning empty SW corner: floating artifact)
    s.band(-30.1,-6.0,-5.0,12.7,4.45,4.8,mat='trim',off=0.08)  # string course on office wing only
    s.chimney(-18.0,-3.0,4.8,7.5,1.35)  # chimney midway on south side, full scale (was token)
    row(s,((-30.1,12.7),(-30.1,-5.0)),(0.25,0.55,0.85),1.35,1.2,3.5)  # office west windows
    s.box(-30.25,-29.95,-5.2,12.9,4.8,5.05,mat='trim')  # office coping
    s.steps(((-30.1,12.7),(6.7,12.7)),0.84,w=5.5,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Gym eave 7.0 m/total 8.9 m at barrel vault crown, foyer/office 4.8-5.2 m, from form/photos; Overture height 5.13 m flagged as low for gym.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
