#!/usr/bin/env python3
"""Longfellow School (96000262), 700 E. 4th ST., Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (south/east facade, entry with chimney, rear addition). 1939 WPA one-story Moderne school, near-twin of Columbian: smooth brown brick, flat roof, modified T-plan, gym behind centre, entry in middle of stepped facade facing E. 4th St., three classrooms north and five south (1960s south extension) marked by groups of five 1/1 windows, portal on two square concrete posts, curved office walls, square chimney north of gym, 1970s library rear southwest.
MATCH: REASSIGNED to Overture-named 'LongFellow Elementary School' 2,676.1 m2, education/school, 205.9 m from NRHP point (point offset/wrong). Merged additions in outline flagged.
Frame: u ESE at -9.2deg, v NNE along long facade; east front at u=16.4, gym behind centre west u[-21.4,-2.0].
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="96000262"; NAME="Longfellow School"; GERS="cac235a4-894d-4aab-9afa-52e70299b22c"
ANG=-9.2; EAVE=5.7; TOTAL=7.2
WALL=[0.59, 0.38, 0.27, 1]; ROOF=[0.47, 0.45, 0.43, 1]; ACCENT=[0.21, 0.20, 0.18, 1]; TRIM=[0.94, 0.86, 0.66, 1]; TEXTURE="brick"  # smooth brown brick, concrete coping/portal, dark sash
ANCHOR=(-104.43290907,36.89723535)
FOOTPRINTS=[
 {'gersId': 'cac235a4-894d-4aab-9afa-52e70299b22c', 'version': 2, 'outline': [[-104.4329915, 36.8969609], [-104.4330269, 36.8967805], [-104.432819, 36.8967543], [-104.4327606, 36.8970444], [-104.4327305, 36.8972369], [-104.4327376, 36.8972475], [-104.4327464, 36.8972496], [-104.4327305, 36.8973402], [-104.4327155, 36.8973423], [-104.4326995, 36.897377], [-104.432681, 36.8974584], [-104.4326429, 36.8976381], [-104.4328455, 36.8976664], [-104.4329119, 36.8973784], [-104.4330623, 36.8974025], [-104.433072, 36.8973685], [-104.4330835, 36.8973706], [-104.4331145, 36.8972128], [-104.4331552, 36.8972185], [-104.4331844, 36.8970756], [-104.4331366, 36.8970685], [-104.4331517, 36.8969857], [-104.4329915, 36.8969609]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000170000008bfcfa21b61b5ac037a5619dcf724240737275b6b61b5ac0639813b4c97242409885764eb31b5ac010864bd8c8724240d4ff8359b21b5ac0ac87d459d2724240d55e44dbb11b5ac0d921a3a8d8724240f8ef0bf9b11b5ac079758e01d97242408dddf41db21b5ac0af2c2c13d9724240d55e44dbb11b5ac06c312e0bdc7242403a3e5a9cb11b5ac0a1e8cb1cdc724240b75f3e59b11b5ac05f97e13fdd7242407026a60bb11b5ac09fc2b6eadf7242402f96d86bb01b5ac0619225cee572424021ae9cbdb31b5ac0e95b8bbbe672424026231dd4b41b5ac08311a04bdd7242405be8ef4ab71b5ac0a06cca15de7242400d349f73b71b5ac0f4fa93f8dc724240fb3bdba3b71b5ac02ab2310add724240193be125b81b5ac0bbc678ded7724240e98596d0b81b5ac0df6e490ed8724240cbc80f4bb91b5ac011058e5fd3724240d7ec9282b81b5ac0cae2fe23d37242403c6de8c1b81b5ac0663d6b6dd07242408bfcfa21b61b5ac037a5619dcf724240",-104.43290907,36.89723535)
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
    parapet(s,-2.0,16.4,-32.0,47.9,5.7,drop=0.6)  # historic block raised, flat roof behind parapet
    parapet(s,-2.0,16.4,-51.2,-32.0,3.9,drop=0.5,cap='roof')  # 1960s south extension demoted: lower, plainer, parapeted
    parapet(s,-21.4,-2.0,-21.4,21.4,6.0,drop=0.6)  # gym behind centre
    # Openings/features
    E=((16.4,-51.2),(16.4,47.9))
    bank(s,E,(0.30,0.41,0.60,0.71,0.82,0.93),5,1.28,1.1,1.3,4.45)  # historic classrooms x groups of five, taller
    bank(s,E,(0.08,0.19),5,1.28,0.9,1.15,3.15)  # south-extension banks smaller
    s.box(16.25,17.15,-6.6,3.4,0,5.35,mat='wall')  # stepped entry bay
    s.box(16.25,17.35,-5.4,2.2,5.35,6.0,mat='trim')
    s.win(((17.15,-6.6),(17.15,3.4)),0.5,2.4,0.1,3.6,'door')
    for vv in (-10.5,7.3): s.cyl(16.4,vv,2.3,0,5.05,mat='wall',seg=12)  # curved office walls, stepped below main
    row(s,((-21.4,21.4),(16.4,21.4)),(0.16,0.38,0.62,0.86),1.5,1.2,4.2)
    row(s,((-21.4,-21.4),(16.4,-21.4)),(0.3,0.65),1.2,1.15,3.1)  # rear/library side plainer
    row(s,((-21.4,-21.4),(-21.4,21.4)),(0.2,0.5,0.8),1.6,2.2,5.0)
    # Materials/refinement + stage-6 judge fixes
    s.band(-2.0,16.4,-32.0,47.9,5.25,5.7,mat='trim',off=0.09)  # coping on historic block only
    s.box(16.4,19.2,-5.4,2.2,3.85,4.18,mat='trim')  # entry portal roof
    s.box(18.62,19.08,-5.13,-4.67,0,3.85,mat='trim'); s.box(18.62,19.08,1.47,1.93,0,3.85,mat='trim')  # two square concrete posts
    s.chimney(-6.0,19.0,6.0,8.3,1.3)  # square chimney north of gym, full scale (was token)
    s.steps(((16.4,-51.2),(16.4,47.9)),0.5,w=3.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0 m/total 6.8 m at gym/chimney; Overture height 6.24 m between eave and total.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
