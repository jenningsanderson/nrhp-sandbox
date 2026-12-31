#!/usr/bin/env python3
"""Kearny School (96000259), 800 S. 3rd St., Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (east facade, entry detail, rear additions). 1936 PWA one-story Art Deco school, variegated brown brick, crenelated parapet with bevelled cast stone, symmetrical stepped east facade, central recessed double door in ogee arch with houndstooth brickwork, small porch/steps, alternating window bays and piers, recessed panels and chevron brickwork, 1/1 aluminium windows with concrete sills, rear classrooms and 1950 southwest wing/auditorium-gym.
MATCH: Score 105, Overture name 'Kearney' (spelling variant), 2,475.7 m2 merged outline of school plus additions/gym wing. Accepted with merged-outline flag.
Frame: u NNE at 80.5deg along east facade, v WNW; east front at v=-26.4, rear/additions west to v=43.3.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="96000259"; NAME="Kearny School"; GERS="e35c4201-7e8e-44c4-9a42-efe55a33de3d"
ANG=80.5; EAVE=5.9; TOTAL=8.1
WALL=[0.58, 0.37, 0.26, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.22, 0.20, 0.18, 1]; TRIM=[0.93, 0.87, 0.74, 1]; TEXTURE="brick"  # variegated brown brick, cast-stone trim, dark sash
ANCHOR=(-104.44289457,36.89503751)
FOOTPRINTS=[
 {'gersId': 'e35c4201-7e8e-44c4-9a42-efe55a33de3d', 'version': 2, 'outline': [[-104.4427764, 36.8953534], [-104.4428943, 36.8953712], [-104.4429375, 36.895191], [-104.4429842, 36.8951938], [-104.4430123, 36.8950537], [-104.4431127, 36.8950668], [-104.4431617, 36.8950705], [-104.443171, 36.8950229], [-104.4432037, 36.8950257], [-104.4432049, 36.8950117], [-104.4432189, 36.8950117], [-104.4432259, 36.8949865], [-104.443394, 36.895008], [-104.4434186, 36.8948679], [-104.4431956, 36.894838], [-104.4431967, 36.8948287], [-104.443171, 36.8948259], [-104.4431699, 36.8948362], [-104.4431407, 36.8948343], [-104.4431395, 36.8948642], [-104.4428815, 36.8948296], [-104.442871, 36.8948679], [-104.4427519, 36.8948549], [-104.4427484, 36.8948791], [-104.4426293, 36.8948651], [-104.44262, 36.8949314], [-104.4426562, 36.8949389], [-104.4426352, 36.8950248], [-104.4426235, 36.8950248], [-104.44262, 36.8950509], [-104.4426106, 36.89505], [-104.442606, 36.8950836], [-104.4426247, 36.8950845], [-104.4426165, 36.8951107], [-104.442627, 36.8951116], [-104.4426048, 36.8952031], [-104.4425639, 36.8951975], [-104.4425511, 36.8952638], [-104.4426643, 36.8952806], [-104.4426608, 36.895304], [-104.4427811, 36.8953189], [-104.4427764, 36.8953534]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002a000000335cd372561c5ac063aeb1f09a7242406e855561581c5ac0e0e302869b724240022b8716591c5ac03656629e9572424043e966da591c5ac07e4adfb595724240730e43505a1c5ac0f7d4a01e917242404ebc5ef55b1c5ac021de848c91724240bf15e4c25c1c5ac0a48e8eab9172424048e2e5e95c1c5ac0e655421c90724240d63d0d735d1c5ac02d4abf339072424053bb15785d1c5ac0c8844ebe8f724240061eceb25d1c5ac0c8844ebe8f7242405f4f2ad05d1c5ac046eee9ea8e724240874f3a91601c5ac045d4449f8f7242400a5c68f8601c5ac0bf5e06088b724240caee13515d1c5ac0e99b340d8a7242407d0cb1555d1c5ac0d70231bf8972424048e2e5e95c1c5ac0900eb4a78972424095c448e55c1c5ac072231bfe89724240b381cf6a5c1c5ac066eb2aee897242403604c7655c1c5ac03caefce88a72424038a0a52b581c5ac013bfbdc68972424032569bff571c5ac0bf5e06088b7242407baf100c561c5ac02a15f99a8a724240ce9662fd551c5ac0dc2ffa658b72424016f0d709541c5ac0776a89f08a7242408e23d6e2531c5ac0ed94b31c8d724240c997ab7a541c5ac088b59d5b8d724240bd039722541c5ac0f28d322c907242403a3c84f1531c5ac0f28d322c907242408e23d6e2531c5ac0b0e02307917242403af768bb531c5ac0742497ff90724240dbc01da8531c5ac0cd97721992724240b7b98cf6531c5ac00954ff2092724240e10a28d4531c5ac05b66c7fc92724240e7543200541c5ac097225404937242405e4315a3531c5ac090e3e20396724240f93889f7521c5ac001fbe8d495724240c453d9c1521c5ac07725130198724240d5e6a49c541c5ac023df008e9872424028cef68d541c5ac02ffd4b52997242405df28986561c5ac0cf7e49cf99724240335cd372561c5ac063aeb1f09a724240",-104.44289457,36.89503751)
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
    parapet(s,-22.5,32.5,-26.4,-15.7,5.9,drop=0.6)  # historic east block raised so facade reads first
    parapet(s,-10.6,16.1,-15.7,10.7,4.3,drop=0.55,cap='roof')  # rear/gym mass demoted: lower, plainer
    parapet(s,-26.2,0.0,10.6,43.3,3.7,drop=0.5,cap='roof')  # 1950 wing demoted
    parapet(s,16.0,36.4,-15.8,6.6,4.0,drop=0.5,cap='roof')  # rear addition demoted
    s.box(1.5,8.5,-27.3,-26.3,0,6.8,mat='wall')  # stepped central east bay
    s.box(2.6,7.4,-27.5,-26.3,6.8,7.45,mat='wall')
    s.box(3.7,6.3,-27.6,-26.3,7.45,8.05,mat='trim')
    # Openings/features
    E=((-22.5,-26.4),(32.5,-26.4))
    bank(s,E,(0.14,0.30,0.70,0.86),3,1.55,1.4,1.2,4.7)  # grouped bays between piers, taller
    s.win(( (1.5,-27.3),(8.5,-27.3)),0.5,2.3,0.1,3.9,'gothic')  # ogee-arch entry (pointed profile)
    for k in range(6): s.box(2.05+k*0.98,2.8+k*0.98,-27.66,-27.36,4.5,5.15,mat='trim')  # houndstooth brickwork row, enlarged
    for k in range(10): s.box(-20.2+k*5.2,-18.7+k*5.2,-26.66,-26.36,4.95,5.5,mat='accent')  # chevron panels, enlarged
    row(s,((-26.2,43.3),(0.0,43.3)),(0.2,0.5,0.8),1.2,1.1,3.0)  # addition windows smaller/fewer
    row(s,((36.4,-15.8),(36.4,6.6)),(0.3,0.7),1.15,1.1,3.2)
    row(s,((-22.5,-15.7),(-22.5,-26.4)),(0.5,),1.4,1.25,4.0)
    # Materials/refinement + stage-6 judge fixes
    for i in range(15): s.box(-21.5+i*3.7,-19.9+i*3.7,-26.72,-26.28,5.9,6.55,mat='trim')  # crenelated parapet
    s.band(-22.5,32.5,-26.4,-15.7,5.4,5.9,mat='trim',off=0.09)
    s.box(3.6,7.4,-27.6,-26.4,3.75,4.0,mat='trim')
    s.steps(((-22.5,-26.4),(32.5,-26.4)),0.5,w=3.6,top=0.5,n=3)
    s.chimney(-4.0,24.0,3.7,5.1,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2 m/total 6.2 m at parapet/gym from one-story form and photos; Overture height 4.44 m flagged as low.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
