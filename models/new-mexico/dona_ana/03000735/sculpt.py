#!/usr/bin/env python3
"""Phillips Chapel CME Church (03000735), 638 N. Tornillo St., Las Cruces.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (front/rear/north elevations). 1912 one-story adobe vernacular church, 29x38 ft nave plus 8 ft hexagonal rear apse, buttresses flanking the west front facade, pedimented board-and-batten gable, medium-pitch asphalt shingle roof, open eaves, two-leaf entry flanked by narrow 2/2 windows, three side windows, small apse windows, 2001 southeast addition.
MATCH: REASSIGNED from nearest candidate: top candidate a3573aaa (score 36.3, 3.7 m, 72.0 m2) and 252.3 m2 neighbour rejected as wrong buildings; chosen 5th candidate is Overture-named 'Phillips Chapel Christian Methodist Episcopal Church', religious/church, 119.1 m2, 32.3 m north of NRHP point, outline with tapered east apse matching 29x38 ft + apse dimensions. Name+form+size evidence outweighs distance.
Frame: u along nave axis at 14.4deg (west front at u=-9.4, apse east to u=6.1), v across 8.4 m width.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="03000735"; NAME="Phillips Chapel CME Church"; GERS="8509d75a-7f8b-4953-b03b-8c3a1953a925"
ANG=14.4; EAVE=3.4; TOTAL=5.35
WALL=[0.85, 0.67, 0.49, 1]; ROOF=[0.40, 0.38, 0.36, 1]; ACCENT=[0.30, 0.22, 0.16, 1]; TRIM=[0.93, 0.87, 0.75, 1]; TEXTURE="stucco"  # adobe, medium asphalt shingles lightened (roof read oversized/dark), dark trim/cross
ANCHOR=(-106.77448370,32.31553015)
FOOTPRINTS=[
 {'gersId': '8509d75a-7f8b-4953-b03b-8c3a1953a925', 'version': 2, 'outline': [[-106.7745913, 32.3155445], [-106.7745674, 32.3154724], [-106.7744373, 32.3155008], [-106.7744172, 32.3155298], [-106.7744266, 32.3155597], [-106.7744624, 32.3155737], [-106.7745913, 32.3155445]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000085163e792b15ac062f71dc3632840400ee3248392b15ac033654c66612840405d13776190b15ac051ee8854622840406fdd280d90b15ac0ebf4cd4763284040c209963490b15ac0c1b79f4264284040d4febdca90b15ac0267d10b864284040085163e792b15ac062f71dc363284040",-106.77448370,32.31553015)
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
    s.walls(-9.4,3.3,-4.2,4.2,0,EAVE)
    s.roof_gable(-9.4,3.3,-4.2,4.2,EAVE,TOTAL,axis='u',over=0.18)  # medium pitch, tight eaves: roof no longer oversized
    s.prism([(3.3,-4.2),(6.1,-1.6),(6.0,1.8),(3.1,4.2)],0,3.05,cap='roof')  # hexagonal rear apse
    s.cone(4.65,0.0,2.15,3.05,3.85,mat='roof',seg=6)  # apse roof lowered with main roof
    mansard(s,-10.15,-9.05,-4.6,-3.0,0,3.35,0.42,mat='wall')  # buttresses flanking west front, stepped
    mansard(s,-10.15,-9.05,3.0,4.6,0,3.35,0.42,mat='wall')
    # Openings/features
    F=((-9.4,4.2),(-9.4,-4.2)); row(s,F,(0.2,0.8),0.85,1.15,2.85)
    s.win(F,0.5,1.45,0.1,2.55,'door')
    row(s,((-9.4,4.2),(3.3,4.2)),(0.22,0.5,0.78),0.95,1.05,2.95)  # three side windows
    row(s,((3.3,-4.2),(-9.4,-4.2)),(0.22,0.5,0.78),0.95,1.05,2.95)
    s.win(((6.1,-1.6),(6.0,1.8)),0.5,0.7,1.3,2.6)
    s.win(((3.3,-4.2),(6.1,-1.6)),0.5,0.6,1.3,2.5)
    s.win(((6.0,1.8),(3.1,4.2)),0.5,0.6,1.3,2.5)
    # Materials/refinement + stage-6 judge fixes
    s.B.g.triangle('trim',P(s.T(-9.72,-3.3),3.42),P(s.T(-9.72,3.3),3.42),P(s.T(-9.72,0.0),4.85))  # pedimented board-and-batten gable
    for k in range(9): s.box(-9.82,-9.66,-2.9+k*0.72,-2.72+k*0.72,3.45,4.4-abs(k-4)*0.2,mat='accent')  # battens
    s.column(-9.72,0.0,4.85,5.7,0.055,mat='accent')
    s.box(-10.05,-9.39,-0.07,0.07,5.32,5.45,mat='accent')  # cross
    s.band(-9.4,3.3,-4.2,4.2,3.18,3.42,mat='trim',off=0.07)
    s.steps(((-9.4,4.2),(-9.4,-4.2)),0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m/total 5.2 m from one-story form, 11 ft interior ceiling in nomination and photo proportion; Overture height 2.71 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
