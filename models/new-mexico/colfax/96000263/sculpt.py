#!/usr/bin/env python3
"""Raton Junior--Senior High School (96000263), 500 S. 3rd St., Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (east facade, entry detail, rear manual-arts addition). 1939 PWA two-story Modernistic textured brick school, flat asphalt roof with parapet and concrete coping, stepped symmetrical facade with large recessed entry, modified H-plan, gym/auditorium rear centre, manual arts southwest and pool northwest at rear, large grouped 2/2 aluminium windows with red brick sills, side entries with wide stairs and concrete piers, main entry alcoves with stylized fluted concrete piers and terra-cotta panels, gym large grouped metal windows, 1970 music addition northwest.
MATCH: Score 105, Overture name 'Raton Middle School', 3,658.9 m2 merged H-plan outline including gym/shops/pool/additions. Accepted with merged-outline flag.
Frame: u ESE at -8.9deg, v NNE along east facade; east front at u=27.8, rear gym/additions west to u=-34.7.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="96000263"; NAME="Raton Junior--Senior High School"; GERS="bb01b1b2-46f8-4916-a32c-db827e6cbec5"
ANG=-8.9; EAVE=9.4; TOTAL=11.1
WALL=[0.61, 0.40, 0.29, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.64, 0.34, 0.21, 1]; TRIM=[0.94, 0.88, 0.76, 1]; TEXTURE="brick"  # textured brick, concrete coping/piers, terra-cotta panels
ANCHOR=(-104.44237850,36.89765595)
FOOTPRINTS=[
 {'gersId': 'bb01b1b2-46f8-4916-a32c-db827e6cbec5', 'version': 3, 'outline': [[-104.4425157, 36.8980097], [-104.4426924, 36.8980316], [-104.4427201, 36.8978888], [-104.4427271, 36.8978896], [-104.4427426, 36.8978095], [-104.4426956, 36.8978036], [-104.4427447, 36.8975508], [-104.4427844, 36.8975557], [-104.442798, 36.8974857], [-104.442539, 36.8974535], [-104.4425293, 36.8975035], [-104.4423675, 36.8974834], [-104.4423733, 36.8974536], [-104.4423413, 36.8974496], [-104.4423431, 36.8974399], [-104.4423386, 36.8974393], [-104.4423667, 36.8972949], [-104.4423862, 36.8972973], [-104.4423986, 36.8972337], [-104.4421579, 36.8972038], [-104.4421465, 36.8972624], [-104.4421678, 36.8972651], [-104.4421157, 36.8975338], [-104.4420992, 36.8975318], [-104.4420887, 36.8975421], [-104.4420735, 36.8976551], [-104.442084, 36.8976616], [-104.4420331, 36.8979251], [-104.442011, 36.8979223], [-104.4419982, 36.8979885], [-104.4422508, 36.8980198], [-104.4422646, 36.8979486], [-104.4422413, 36.8979457], [-104.4422804, 36.8977438], [-104.4424655, 36.8977668], [-104.4424499, 36.8978471], [-104.4424604, 36.8978484], [-104.4424421, 36.897943], [-104.4425266, 36.8979535], [-104.4425157, 36.8980097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000028000000dcdd5e2d521c5ac0d27e5afbf1724240040c8112551c5ac0256310b3f27242400ab2af86551c5ac0ebb82b05ee72424063e30ba4551c5ac092b5e10bee724240f2e20ee5551c5ac0e144f46beb7242405105ed1f551c5ac0941d763aeb7242408dbedded551c5ac0d33fd2f1e2724240744b6194561c5ac050ebec1ae3724240fd2e6ccd561c5ac05710b9cfe0724240170d198f521c5ac022179cc1df72424065c16966521c5ac0d4450a65e17242400d54c6bf4f1c5ac0f8d96dbce0724240e9071ad84f1c5ac0b7d672c2df724240e34ae2514f1c5ac076e7e4a0df7242401f076f594f1c5ac01150864fdf7242408a308f464f1c5ac094d27d4adf724240b9556bbc4f1c5ac00d2f2d8fda724240e94c350e501c5ac001254fa3da724240f5b23742501c5ac03e2fcb8dd8724240c10aa6504c1c5ac0686cf992d77242409e62d5204c1c5ac01af78b7ed972424009162c7a4c1c5ac0cc2b3295d97242401523a69f4b1c5ac0fd063763e27242409e65715a4b1c5ac05d0f7052e2724240981b672e4b1c5ac03f24d7a8e2724240693ba6ee4a1c5ac037cbc05ce67242406e85b01a4b1c5ac001704793e6724240f80f33454a1c5ac0f760ad35ef724240395e81e8491c5ac0af6c301eef7242400479d1b2491c5ac090d78349f17242404fa84cd64d1c5ac08a141450f27242406d4b2e104e1c5ac0973ecffaef724240321c74ae4d1c5ac0bb8a7be2ef7242405b6a73524e1c5ac0e897d244e9724240ee06d15a511c5ac0a0b7c205ea72424095a76219511c5ac07ba75da7ec7242409bf16c45511c5ac00a6245b2ec724240e877abf8501c5ac00856d5cbef7242400ba7165b521c5ac014eae923f0724240dcdd5e2d521c5ac0d27e5afbf1724240",-104.44237850,36.89765595)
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
    parapet(s,5.0,27.8,-46.4,41.6,9.4,drop=0.65)  # historic two-story block raised (read low)
    parapet(s,-10.7,10.9,-24.4,30.5,6.8,drop=0.55,cap='roof')  # gym/rear mass demoted
    parapet(s,-34.7,-10.7,-24.4,36.7,6.0,drop=0.55,cap='roof')  # pool/music additions demoted: lower, plainer
    parapet(s,-23.1,5.0,-46.4,-24.4,5.6,drop=0.5,cap='roof')  # manual-arts addition demoted
    s.box(27.55,28.5,-10.5,5.5,0,10.3,mat='wall')  # stepped symmetrical central facade bay
    s.box(27.55,28.7,-7.5,2.5,10.3,11.0,mat='trim')
    # Openings/features
    E=((27.8,-46.4),(27.8,41.6))
    bank(s,E,(0.11,0.24,0.37,0.63,0.76,0.89),3,1.7,1.5,1.2,4.2)  # grouped windows, ground floor
    bank(s,E,(0.11,0.24,0.37,0.63,0.76,0.89),3,1.7,1.5,5.2,8.4)  # grouped windows, second floor
    s.win(((28.5,-10.5),(28.5,5.5)),0.5,3.4,0.05,4.4,'door')  # large recessed entry
    bank(s,((28.5,-10.5),(28.5,5.5)),(0.5,),3,1.7,1.5,5.4,8.6)
    row(s,((-34.7,36.7),(-10.7,36.7)),(0.25,0.55,0.85),1.35,1.2,3.4)  # addition windows smaller
    row(s,((-23.1,-46.4),(5.0,-46.4)),(0.3,0.65),1.35,1.2,3.4)
    row(s,((-34.7,-24.4),(-34.7,36.7)),(0.25,0.55,0.85),1.7,2.0,4.9)
    # Materials/refinement + stage-6 judge fixes
    s.band(5.0,27.8,-46.4,41.6,8.9,9.4,mat='trim',off=0.1)
    for v in (-8.6,-5.9,0.9,3.6):  # fluted concrete piers at entry alcoves
        s.box(28.35,28.85,v-0.5,v+0.5,0,9.7,mat='trim')
        for k in range(3): s.box(28.85,28.95,v-0.36+k*0.36,v-0.18+k*0.36,0.4,9.3,mat='accent')
    for v in (-7.2,2.2): s.box(28.42,28.62,v-0.85,v+0.85,5.0,8.3,mat='accent')  # terra-cotta panels
    s.steps(((27.8,-46.4),(27.8,41.6)),0.5,w=5.0,top=0.65,n=4)
    s.chimney(-20.0,20.0,6.0,7.6,1.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6 m/total 9.4 m at parapet from two-story form/photos; Overture height 6.81 m flagged as low.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
