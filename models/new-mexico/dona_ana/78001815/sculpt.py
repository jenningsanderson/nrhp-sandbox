#!/usr/bin/env python3
"""Barela-Reynolds House (78001815), Off NM 292, Mesilla.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (storefronts looking northwest/southwest, interior). c.1850/1903 rambling one-story adobe compound on west side of Mesilla Plaza, two shops separated by a zaguan: north shop adobe plaster with triangular parapet and brick coping, pedimented lintels, two doors and two oversize windows; south Las Viejas cast-iron front with metal bracketed cornice, pitched corrugated-iron roof, flagpole centred over cornice, high plate-glass windows, recessed double-door entry; rear residential quarters and patios.
MATCH: Score 90 point-in-footprint, 448.0 m2 compound outline; alternative candidates overlap parts of same compound. Accepted.
Frame: u SE at -52.1deg along plaza frontage, v NE to plaza facade at v=18.1; rear residence southwest to v=-19.3.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="78001815"; NAME="Barela-Reynolds House"; GERS="0ba430e4-feed-485e-9785-4c3ac43ecc62"
ANG=-52.1; EAVE=5.2; TOTAL=6.9
WALL=[0.91, 0.81, 0.65, 1]; ROOF=[0.59, 0.55, 0.51, 1]; ACCENT=[0.16, 0.27, 0.25, 1]; TRIM=[0.93, 0.89, 0.81, 1]; TEXTURE="stucco"  # adobe plaster, corrugated iron, cast-iron front
ANCHOR=(-106.79587329,32.27421264)
FOOTPRINTS=[
 {'gersId': '0ba430e4-feed-485e-9785-4c3ac43ecc62', 'version': 1, 'outline': [[-106.7956471, 32.2741993], [-106.7957257, 32.2742942], [-106.795781, 32.2743777], [-106.7959485, 32.2742668], [-106.7959805, 32.2742443], [-106.7961025, 32.2741854], [-106.7960663, 32.2741389], [-106.7959764, 32.2741854], [-106.7959671, 32.274174], [-106.7959228, 32.2741944], [-106.7958477, 32.2742409], [-106.7957846, 32.2741494], [-106.7957431, 32.2741705], [-106.7957327, 32.2741558], [-106.7956471, 32.2741993]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000106ad0e1ebb25ac0050b71f6182340408d857c2bedb25ac0c23d85121c234040ce716e13eeb25ac03820f8ce1e2340403733fad1f0b25ac07530ac2c1b2340403df03158f1b25ac0a5ceed6f1a234040e370e657f3b25ac03505d78118234040a8fc10c0f2b25ac0dc07c5fb16234040d298ff46f1b25ac03505d7811823404049ccfd1ff1b25ac0eeb435221823404002092f66f0b25ac0885f56cd182340403206312befb25ac0e15c68531a23404045ea8722eeb25ac0e89bd9531723404021a17774edb25ac09483d90418234040e6b6d848edb25ac01e81898917234040106ad0e1ebb25ac0050b71f618234040",-106.79587329,32.27421264)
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
    parapet(s,-9.1,2.0,3.8,18.1,5.2,drop=0.55,cap='trim')  # north shop, flat behind parapet
    s.walls(2.0,14.2,9.0,18.1,0,6.0)  # south Las Viejas shop
    parapet(s,-10.9,-2.0,-19.3,3.8,3.6,drop=0.5,cap='roof')  # rear residence demoted, split around patio court (was blank merged mass)
    parapet(s,2.0,10.6,-19.3,3.8,3.6,drop=0.5,cap='roof')
    s.box(-2.0,2.0,-19.3,-15.5,0,3.3,mat='wall')  # rear court link wall, lower
    s.roof_gable(2.0,14.2,9.0,18.1,6.0,6.9,axis='u',over=0.2)
    # Openings/features
    F=((-9.1,18.1),(14.2,18.1))
    row(s,F,(0.10,0.30),1.7,0.7,3.9)
    s.win(F,0.20,1.35,0.1,3.2,'door'); s.win(F,0.42,1.5,0.1,3.3,'door')
    row(s,F,(0.60,0.90),3.1,0.35,4.35)  # Las Viejas plate-glass windows
    s.win(F,0.75,2.0,0.05,3.7,'door')  # recessed double-door entry
    for uu in (2.6,5.2,10.6,13.6): s.column(uu,18.32,0,5.55,0.11,mat='accent')  # cast-iron front columns
    s.box(1.8,14.4,18.05,18.55,5.55,6.05,mat='trim')  # bracketed metal cornice
    for k in range(12): s.box(2.3+k*1.05,2.62+k*1.05,18.1,18.5,5.18,5.55,mat='accent')  # brackets
    s.box(0.9,2.1,17.9,18.35,0.05,3.6,mat='accent')  # zaguan passage between the two shops
    row(s,((-10.9,-19.3),(10.6,-19.3)),(0.12,0.3,0.5,0.7,0.88),1.15,1.0,2.8)  # rear residence windows
    row(s,((-10.9,3.8),(-10.9,-19.3)),(0.25,0.55,0.85),1.1,1.0,2.8)
    row(s,((10.6,-19.3),(10.6,3.8)),(0.25,0.55,0.85),1.1,1.0,2.8)
    row(s,((14.2,3.8),(14.2,18.1)),(0.3,0.7),1.1,1.2,3.4)
    # Materials/refinement + stage-6 judge fixes
    s.B.g.triangle('wall',P(s.T(-8.6,18.25),5.2),P(s.T(-0.4,18.25),5.2),P(s.T(-4.5,18.25),6.9))  # triangular parapet, north shop
    s.box(-8.7,-0.3,18.12,18.38,5.12,5.34,mat='accent')  # brick coping
    s.band(2.0,14.2,9.0,18.1,5.55,6.0,mat='trim',off=0.1)
    s.column(8.1,18.35,6.0,9.4,0.055,mat='accent')
    s.band(-9.1,2.0,3.8,18.1,4.85,5.2,mat='trim',off=0.07)
    porch(s,-2.0,2.0,-14.0,-4.0,0.15,2.85,'E',n=4)  # patio portal between rear wings
    s.chimney(-7.0,-10.0,3.6,4.8,0.75); s.chimney(7.0,-10.0,3.6,4.8,0.75)  # rear residence chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2 m/total 6.4 m at south shop parapet/cornice from photos; no Overture height. Inference flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
