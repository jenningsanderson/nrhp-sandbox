#!/usr/bin/env python3
"""Columbian School (96000261), 700 N. 2nd St., Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (east entry facade, north facade addition). 1939 WPA one-story Moderne school, smooth brown brick, flat roof with concrete-capped parapets, recessed centre entry in slightly stepped facade facing N. 2nd St. (east), gym/auditorium behind centre, three classrooms each side marked by groups of five 1/1 windows with yellow-brown panel above and brick sills, recessed end entries, office spaces flanking entry with curved walls, four vertical windows and roofs stepped below main, square brick chimney north side of gym, 1950 southwest/northwest and 1970 northeast additions.
MATCH: REASSIGNED from same-release Overture dump: top matches candidate 191.6 m2 house (score 35.8, 4.2 m) rejected as far too small for six-classroom-plus-gym school, surrounding candidates are houses; chosen 2,283.5 m2 footprint centred about 75 m south of NRHP point is the school campus building. Coordinator: matches file missed this footprint.
Frame: u ESE at -18.3deg, v NNE along east facade; east front at u=16.4, gym behind centre west, additions north/southwest.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="96000261"; NAME="Columbian School"; GERS="2863cef4-e7fa-430b-a6cf-601cb0aba82a"
ANG=-18.3; EAVE=5.7; TOTAL=6.4
WALL=[0.59, 0.38, 0.27, 1]; ROOF=[0.47, 0.45, 0.43, 1]; ACCENT=[0.21, 0.20, 0.18, 1]; TRIM=[0.94, 0.86, 0.66, 1]; TEXTURE="brick"  # smooth brown brick, concrete coping/yellow-brown panels, dark sash
ANCHOR=(-104.43792378,36.90961783)
FOOTPRINTS=[
 {'gersId': '2863cef4-e7fa-430b-a6cf-601cb0aba82a', 'version': 2, 'outline': [[-104.4375711, 36.9097204], [-104.4375216, 36.9098407], [-104.4377459, 36.9098997], [-104.4377682, 36.9098455], [-104.4379822, 36.9099017], [-104.4379801, 36.9099069], [-104.4381819, 36.90996], [-104.4382235, 36.9098588], [-104.437878, 36.909768], [-104.4379519, 36.9095882], [-104.4381003, 36.9096272], [-104.4381535, 36.9094977], [-104.4380052, 36.9094587], [-104.4380757, 36.9092872], [-104.4381926, 36.9093179], [-104.4382332, 36.9092192], [-104.4379266, 36.9091386], [-104.4378095, 36.9094234], [-104.4378218, 36.9094504], [-104.4377777, 36.9095577], [-104.4377466, 36.9095764], [-104.437676, 36.909748], [-104.4375711, 36.9097204]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000170000002f0b372a011c5ac08440d3b771744240cad2985a001c5ac0ed88f9a875744240511d6107041c5ac0f211e79777744240a48ee964041c5ac0d6743dd175744240ba4e7ee6071c5ac09309aea8777442402073afdd071c5ac0cff34cd477744240bf8c182c0b1c5ac08655bc9179744240ad3594da0b1c5ac029fdce4076744240d3687231061c5ac042791f477374424026ee6767071c5ac0ece9d9626d7442408a37d7d5091c5ac0aac601aa6e7442403048fab40a1c5ac0c4a4ae6b6a744240975ef646081c5ac006c8862469744240072ba96e091c5ac0f155e185637442405996f9580b1c5ac06d156987647442405f8143030c1c5ac09972744b617442401a434afd061c5ac0ff4355a75e74424033182312051c5ac0cb9b68fc67744240741eba45051c5ac0c4aae6de68744240c21ac28c041c5ac099a9ff626c744240dabb500a041c5ac0519bddff6c7442409f8f32e2021c5ac0fbcc599f727442402f0b372a011c5ac08440d3b771744240",-104.43792378,36.90961783)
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
    parapet(s,-1.4,16.4,-50.4,20.6,5.7,drop=0.6)  # historic block raised, concrete-capped parapet
    parapet(s,-15.2,-1.4,-19.0,17.0,6.0,drop=0.6)  # gym behind centre
    parapet(s,-33.7,5.2,16.9,34.6,3.6,drop=0.5,cap='roof')  # 1950/1970 additions demoted: lower, plainer, parapeted
    parapet(s,-12.3,-1.4,-50.5,-38.9,3.6,drop=0.5,cap='roof')
    # Openings/features
    E=((16.4,-50.4),(16.4,20.6))
    bank(s,E,(0.10,0.23,0.36,0.64,0.77,0.90),5,1.28,1.1,1.3,4.45)  # six classrooms x groups of five, taller
    s.box(16.25,17.15,-19.6,-10.4,0,5.35,mat='wall')  # recessed stepped entry bay
    s.box(16.25,17.35,-18.4,-11.6,5.35,6.05,mat='trim')
    s.win(((17.15,-19.6),(17.15,-10.4)),0.5,2.4,0.1,3.6,'door')
    for vv in (-23.5,-6.5): s.cyl(16.4,vv,2.3,0,5.05,mat='wall',seg=12)  # curved office walls flanking entry, stepped below main roof
    s.win(E,0.04,1.4,0.1,3.2,'door'); s.win(E,0.97,1.4,0.1,3.2,'door')
    row(s,((-33.7,34.6),(5.2,34.6)),(0.25,0.55,0.85),1.25,1.1,2.95)  # addition windows smaller/fewer
    row(s,((-12.3,-50.5),(16.4,-50.5)),(0.3,0.65),1.2,1.1,2.95)
    row(s,((-15.2,-19.0),(-15.2,17.0)),(0.2,0.5,0.8),1.6,2.2,5.0)
    # Materials/refinement + stage-6 judge fixes
    s.band(-1.4,16.4,-50.4,20.6,5.25,5.7,mat='trim',off=0.09)
    for v in (-43.3,-34.1,-24.9,0.5,9.7,18.9): s.box(16.32,16.62,v-3.4,v+3.4,4.52,5.12,mat='trim')  # yellow-brown panel over each bank of five
    s.box(16.4,18.0,-19.5,-10.5,3.85,4.12,mat='trim')
    s.chimney(-8.0,15.5,6.0,7.9,1.15)
    s.steps(((16.4,-50.4),(16.4,20.6)),0.5,w=3.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0 m/total 6.8 m at gym/chimney from one-story form/photos; Overture height 5.06 m supports eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
