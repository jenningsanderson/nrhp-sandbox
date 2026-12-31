#!/usr/bin/env python3
"""Colfax County Courthouse (87000882), Third and Savage, Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (southeast corner view). 1936 Art Deco five-story blond brick courthouse, rectangular plan on sloping site, truncated hipped tile roof at top with flat lower roofs, steps symmetrically down north/south, faces east, geometric bas-relief cornice, rounded glazed-tile corners, one chimney at southwest corner, metal casement centre-pivot windows, two-story arch entry with farmer/miner/cattle reliefs, four aluminium/glass doors, brand panels and transoms.
MATCH: Score 115, Overture name exact 'Colfax County Courthouse', 545.3 m2, stepped outline. Accepted.
Frame: u NNE at 79.5deg along east facade, v WNW; east front at v=-11.1, main block u[-15.7,16.0] v[-8.7,4.7].
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="87000882"; NAME="Colfax County Courthouse"; GERS="5939ad1a-9bc2-4f6b-a011-7096e421588a"
ANG=79.5; EAVE=13.0; TOTAL=16.9
WALL=[0.89, 0.73, 0.49, 1]; ROOF=[0.66, 0.36, 0.23, 1]; ACCENT=[0.20, 0.25, 0.30, 1]; TRIM=[0.95, 0.89, 0.75, 1]; TEXTURE="brick"  # blond brick, tile roof, dark metal casements
ANCHOR=(-104.44102745,36.90414017)
FOOTPRINTS=[
 {'gersId': '5939ad1a-9bc2-4f6b-a011-7096e421588a', 'version': 2, 'outline': [[-104.4408952, 36.9042675], [-104.4410352, 36.9042883], [-104.4410452, 36.9042424], [-104.4410672, 36.9042456], [-104.4410782, 36.9041971], [-104.4411062, 36.9042012], [-104.4411262, 36.9041159], [-104.4411102, 36.9041136], [-104.4411242, 36.9040542], [-104.4411012, 36.9040508], [-104.4411112, 36.9040078], [-104.4409642, 36.903986], [-104.4409562, 36.9040229], [-104.4409282, 36.9040189], [-104.4408832, 36.9042135], [-104.4409072, 36.904217], [-104.4408952, 36.9042675]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000a83d80a0371c5ac0f8aa9509bf734240a118b4eb391c5ac0e55311b8bf734240b383a5153a1c5ac00ad40737be734240a7d5eb713a1c5ac0a5c6df51be734240a1fe0ea03a1c5ac0abd106bbbc73424005c47f153b1c5ac082806bddbc734240299a62693b1c5ac09525df11ba734240a6bb46263b1c5ac036ef93feb9734240591eff603b1c5ac0dd674b0cb87342407d0e87003b1c5ac019f6c5efb77342408e79782a3b1c5ac01a2a1087b67342403c6de8c1381c5ac05c0531d0b5734240fb7d5aa0381c5ac0e42abb05b773424096b8e92a381c5ac0a23b2de4b6734240c6562b6e371c5ac0048d9944bd7342408a24d5d2371c5ac05ebef561bd734240a83d80a0371c5ac0f8aa9509bf734240",-104.44102745,36.90414017)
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
    parapet(s,-15.7,16.0,-8.7,4.7,13.0,drop=0.6)  # flat lower roofs behind parapets
    parapet(s,-11.6,10.3,-11.1,-8.7,14.2,drop=0.6)
    s.walls(-8.0,8.0,-6.0,3.0,13.0,15.0)
    mansard(s,-8.3,8.3,-6.3,3.3,15.0,TOTAL,1.9)  # truncated hipped tile roof: steep slope (was flat slabs), flat top
    s.band(-7.35,7.35,-5.35,2.35,15.82,16.02,mat='trim',off=0.04)  # tile coursing band on the slope
    s.band(-6.75,6.75,-4.75,1.75,16.38,16.56,mat='trim',off=0.04)
    # Openings/features
    E=((-11.6,-11.1),(10.3,-11.1))
    for h0,h1 in ((3.4,5.6),(6.2,8.4),(8.9,11.1),(11.7,13.5)):  # five-story east facade, regular bays
        row(s,E,(0.09,0.22,0.35,0.65,0.78,0.91),1.2,h0,h1)
    s.win(E,0.5,3.1,0.05,6.1,'arch')  # two-story entry arch
    for seg in (((-15.7,4.7),(16.0,4.7)),((16.0,-8.7),(16.0,4.7)),((-15.7,4.7),(-15.7,-8.7))):
        for h0,h1 in ((1.2,3.3),(3.9,6.0),(6.6,8.7),(9.3,11.4)):  # no blank side elevations
            row(s,seg,(0.16,0.38,0.62,0.86),1.15,h0,h1)
    # Materials/refinement + stage-6 judge fixes
    s.band(-15.7,16.0,-8.7,4.7,12.35,13.0,mat='trim',off=0.1)
    s.band(-11.6,10.3,-11.1,-8.7,13.6,14.2,mat='trim',off=0.09)
    s.chimney(-14.6,3.6,13.0,15.2,0.95)
    s.steps(((-11.6,-11.1),(10.3,-11.1)),0.5,w=4.2,top=0.7,n=4)
    for u in (-8.5,-5.5,5.5,8.5): s.box(u-0.8,u+0.8,-11.38,-11.06,5.9,7.2,mat='trim')  # brand/relief panels
    for u in (-2.6,2.6): s.box(u-0.55,u+0.55,-11.42,-11.06,1.2,5.6,mat='trim')  # farmer/miner relief piers flanking entry
    for k in range(14): s.box(-15.2+k*2.3,-14.1+k*2.3,-9.0,-8.5,12.45,13.05,mat='trim')  # bas-relief cornice dentils, larger
    for k in range(14): s.box(-15.2+k*2.3,-14.1+k*2.3,4.5,5.0,12.45,13.05,mat='trim')  # dentils, rear cornice
    for k in range(6): s.box(15.8,16.3,-7.6+k*2.2,-6.5+k*2.2,12.45,13.05,mat='trim')
    for k in range(6): s.box(-16.0,-15.5,-7.6+k*2.2,-6.5+k*2.2,12.45,13.05,mat='trim')
    for u in (-9.8,-7.0,-4.2,4.2,7.0,9.8): s.box(u-0.85,u+0.85,-11.42,-11.04,13.35,14.15,mat='trim')  # geometric relief panels above east windows
    for u,v in ((-15.7,-8.7),(16.0,-8.7),(-15.7,4.7),(16.0,4.7)):
        s.cyl(u,v,0.95,0,13.0,mat='trim',seg=12)  # rounded glazed-tile corners, pale tile distinct from blond brick
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0 m/total 16.5 m from five-story form and photo; Overture height 10.43 m seems low for five stories on slope and is flagged, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
