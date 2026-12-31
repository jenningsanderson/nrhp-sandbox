#!/usr/bin/env python3
"""Rio Grande Theatre (03001352), 211 N. Downtown Mall, Las Cruces.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (front facade, arcade detail, rear). 1926 two-story adobe Italian Renaissance Revival theatre, east front in red brick with horizontal cornice, ribbon of arches and dentils at roofline, round-arched 6/6 upper windows with white stucco between arches, central arched entry vestibule, flanking retail shops with prism-glass transoms and display windows, flat built-up roof, tall parapets, higher auditorium roof with stepped parapet, stucco rear.
MATCH: Top candidate accepted provisionally: score 26.8 (<34) but nearest at 13.2 m with theatre-scale mass (1,384.7 m2, Overture height 11.29 m) on the Downtown Mall frontage; no named alternative. Outline L-shape includes the wider north front section from the 1933 rebuild/addition.
Frame: u along east front facade at -78.1deg (u+ southward), v eastward to front parapets at v=18.6 (north) and v=10.8 (centre); auditorium rear at v=-16.8.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="03001352"; NAME="Rio Grande Theatre"; GERS="9548f8ed-944b-4bed-88fa-a8e9e1b2b2cd"
ANG=-78.1; EAVE=9.5; TOTAL=11.3
WALL=[0.67, 0.33, 0.25, 1]; ROOF=[0.44, 0.42, 0.40, 1]; ACCENT=[0.15, 0.20, 0.29, 1]; TRIM=[0.97, 0.94, 0.87, 1]; TEXTURE="brick"  # red-brick front, white stucco trim between arches, dark sign/glazing; identity provisional
ANCHOR=(-106.77859815,32.31095488)
FOOTPRINTS=[
 {'gersId': '9548f8ed-944b-4bed-88fa-a8e9e1b2b2cd', 'version': 2, 'outline': [[-106.7784562, 32.3111901], [-106.7784636, 32.3112252], [-106.7787509, 32.3111741], [-106.7787287, 32.3110852], [-106.7788096, 32.3110708], [-106.778746, 32.310815], [-106.7787021, 32.3108228], [-106.7786742, 32.3107111], [-106.7785451, 32.310734], [-106.7785656, 32.3108167], [-106.7784515, 32.310837], [-106.7784817, 32.3109585], [-106.7784007, 32.3109729], [-106.7784562, 32.3111901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000e0000009417f439d2b15ac0632bc313d527404017c8fd58d2b15ac075d8333ad6274040c2ce030ed7b15ac05e6e8b8dd427404039bde6b0d6b15ac08322cca3d1274040e5733804d8b15ac0cb5e002bd1274040037976f9d6b15ac0990d32c9c8274040e6345541d6b15ac0f26ca00ac92740404bcf4fccd5b15ac089809e61c527404082bdd3aed3b15ac0ace0b721c62740409972cf04d4b15ac07bc674d7c82740406b813d26d2b15ac081b1be81c92740403582e8a4d2b15ac0e4f4f57ccd274040bf6b2b51d1b15ac09db8c1f5cd2740409417f439d2b15ac0632bc313d5274040",-106.77859815,32.31095488)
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
    parapet(s,-21.0,-4.0,-9.0,18.6,10.0,drop=0.65)  # historic theatre front raised (tract ~1.8x footprint: flanks demoted below)
    parapet(s,-26.7,-21.0,-9.0,18.6,6.4,drop=0.5,cap='roof')  # neighbouring frontage demoted: lower, plainer, parapeted
    parapet(s,-4.0,1.9,-9.0,18.6,6.4,drop=0.5,cap='roof')
    parapet(s,-16.7,15.6,-16.8,10.8,10.4,drop=0.65)  # higher auditorium, stepped parapet
    parapet(s,12.3,24.9,-12.6,-0.2,6.2,drop=0.5,cap='roof')  # east merged mass demoted
    # Openings/features
    F=((-26.7,18.6),(1.9,18.6))
    row(s,F,(0.28,0.40,0.52,0.64,0.76),1.8,5.2,8.8,'arch')  # round-arched upper windows on historic bay only, white stucco between
    row(s,F,(0.10,0.90),1.1,3.9,5.6)  # plain flank windows, demoted frontage
    for k in range(7): s.win(F,0.24+k*0.09,1.2,8.95,9.75,'arch')  # arch ribbon at roofline, historic bay
    for k in range(11): s.box(-20.6+k*1.55,-20.05+k*1.55,18.52,18.78,8.55,8.88,mat='trim')  # dentils
    for uu in (-21.0,-4.0): s.box(uu-0.35,uu+0.35,18.45,18.85,0,10.0,mat='trim')  # piers delimiting historic bay
    s.box(-14.6,-10.2,18.6,19.7,0,4.6,mat='wall')  # central arched entry vestibule, projecting
    s.win(((-14.6,19.7),(-10.2,19.7)),0.5,2.5,0.05,4.15,'arch')
    row(s,F,(0.17,0.83),4.6,0.35,3.15)  # retail display windows
    s.box(-26.4,-17.2,18.55,18.85,3.2,3.85,mat='trim')  # prism-glass transoms
    s.box(-7.6,1.6,18.55,18.85,3.2,3.85,mat='trim')
    F2=((1.9,10.8),(15.6,10.8))
    row(s,F2,(0.2,0.5,0.8),1.6,5.2,8.4,'arch')
    row(s,F2,(0.25,0.75),3.0,0.4,3.3)
    row(s,((24.9,-0.2),(24.9,-12.6)),(0.3,0.7),1.05,1.6,3.9)  # demoted east mass windows
    row(s,((-16.7,-16.8),(15.6,-16.8)),(0.2,0.5,0.8),1.1,4.0,7.0)
    s.win(((-16.7,-16.8),(15.6,-16.8)),0.5,1.4,0.1,2.8,'door')
    # Materials/refinement + stage-6 judge fixes
    s.band(-21.0,-4.0,-9.0,18.6,9.35,10.0,mat='trim',off=0.09)  # cornice on historic bay only (no band across demoted flanks)
    s.band(-21.0,-4.0,-9.0,18.6,8.85,9.15,mat='trim',off=0.07)
    s.band(-16.7,15.6,-16.8,10.8,9.9,10.4,mat='trim',off=0.08)
    row(s,((-16.7,-16.8),(-16.7,10.8)),(0.25,0.55,0.85),1.15,2.2,5.2)  # stucco rear/side fenestration (was blank)
    row(s,((15.6,10.8),(15.6,-16.8)),(0.3,0.65),1.15,2.2,5.2)
    s.box(-15.8,-9.0,19.7,21.2,3.7,4.35,mat='accent')  # marquee over vestibule
    s.box(-12.9,-11.9,19.85,20.45,4.35,9.6,mat='accent')  # vertical sign blade, proper scale
    for k in range(6): s.box(-12.95,-11.85,20.42,20.52,4.9+k*0.78,5.3+k*0.78,mat='trim')
    s.steps(((-26.7,18.6),(1.9,18.6)),0.5,w=3.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5 m/total 11.3 m; total anchored to Overture height 11.29 m, parapet/auditorium split from nomination form and photos.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
