#!/usr/bin/env python3
"""Hadley--Ludwick House (91000352), 2640 El Paseo, Las Cruces.
Evidence read/viewed: NPS nomination Section 7 read; photo log in Text PDF (west main facade, north/east partial, apartment/garage south/north/west) — Photos PDF not digitized. 1907 2.5-story Colonial Revival yellow brick house, side-gable asphalt roof, finished attic/basement, full-width full-height two-story porch/balcony 1939 covering west main facade on four square pine posts with white railing, symmetrical three-bay facade with centre doors each story and a window each side, three hip-roofed dormers, stone lug sills, flat/segmental brick lintels; rear garage/apartment red brick 1939 with side-gable roof and two-story porch mirroring house. Two contributing buildings.
MATCH: Score 90 point-in-footprint, 467.2 m2, Overture name 'Cutter Gallery' (renamed); outline merges main house west and rear garage/apartment east. Both contributing buildings modelled inside outline.
Frame: u ENE at 16.7deg (west main facade u=-14.3, rear garage east to u=19.3), v NNW; main house u[-14.3,-2.0] v[-11.5,6.9], garage u[2.4,19.3] v[-11.5,0.6].
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import math, sys
from pathlib import Path
REF="91000352"; NAME="Hadley--Ludwick House"; GERS="414e10b1-f44c-486d-9d97-a1484e0008f1"
ANG=16.7; EAVE=7.0; TOTAL=9.2
WALL=[0.8, 0.62, 0.34, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.56, 0.28, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-106.76222980,32.28323285)
FOOTPRINTS=[
 {'gersId': '414e10b1-f44c-486d-9d97-a1484e0008f1', 'version': 2, 'outline': [[-106.7619979, 32.2831831], [-106.7620353, 32.2832878], [-106.7622072, 32.2832439], [-106.7622164, 32.2832698], [-106.7622625, 32.283258], [-106.7622533, 32.2832321], [-106.7622853, 32.283224], [-106.7623048, 32.2832786], [-106.7623961, 32.2832553], [-106.7623392, 32.2830959], [-106.7619979, 32.2831831]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000b907d792c4b05ac0d4a304583f24404071f9b42fc5b05ac08a2d4ec642244040a631b500c8b05ac050a50b5641244040649e4b27c8b05ac0e4784f2f42244040e71da7e8c8b05ac0492a53cc4124404028b110c2c8b05ac0b5560ff3402440402e6e4848c9b05ac09db81caf402440405d65129ac9b05ac00e5421794224404045060319cbb05ac097f5acb5412440405d1d5b2acab05ac0db10887c3c244040b907d792c4b05ac0d4a304583f244040",-106.76222980,32.28323285)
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
    # Massing/roof (stage-5 fix round integrated; see README)
    s.walls(-14.3,-2.0,-11.5,6.9,0,EAVE)
    s.roof_gable(-14.3,-2.0,-11.5,6.9,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(2.4,19.3,-11.5,0.6,0,6.0,mat='accent')  # red-brick garage/apartment vs yellow-brick house
    s.roof_gable(2.4,19.3,-11.5,0.6,6.0,8.0,axis='u',over=0.35)
    # Openings/features
    W=((-14.3,-11.5),(-14.3,6.9))
    row(s,W,(0.2,0.8),1.45,1.1,3.5)  # symmetrical three-bay facade, full-size windows
    row(s,W,(0.2,0.8),1.45,4.35,6.6)
    s.win(W,0.5,1.5,0.15,3.0,'door'); s.win(W,0.5,1.4,4.0,6.4,'door')
    row(s,((-14.3,6.9),(-2.0,6.9)),(0.25,0.55,0.82),1.15,1.2,3.4)
    row(s,((-14.3,6.9),(-2.0,6.9)),(0.25,0.55,0.82),1.15,4.4,6.5)
    row(s,((19.3,-11.5),(2.4,-11.5)),(0.16,0.38,0.62,0.86),1.15,1.15,3.2)
    row(s,((19.3,-11.5),(2.4,-11.5)),(0.16,0.38,0.62,0.86),1.15,3.9,5.7)
    s.win(((19.3,-11.5),(19.3,0.6)),0.5,2.4,0.1,2.9,'door')
    # Materials/refinement + stage-5 judge fixes
    porch(s,-16.3,-14.3,-10.8,6.2,0.4,3.65,'W',n=4)
    s.box(-16.45,-14.15,-11.0,6.4,6.75,7.0,mat='roof')
    for v in (-10.2,-4.8,0.6,5.8): s.column(-16.05,v,3.65,6.75,0.12)
    s.rail(((-16.15,-10.8),(-16.15,6.2)),4.05,4.9,n=13)
    for v in (-7.5,-2.3,2.9): s.dormer(-13.9,v,'W',6.35,1.05,1.45,1.5)
    s.chimney(-8.0,-2.3,8.6,9.9,0.8)
    porch(s,4.0,17.5,-13.1,-11.5,0.35,3.2,'S',n=6)  # garage two-story porch mirroring house
    s.box(3.85,17.65,-13.28,-11.35,6.35,6.6,mat='roof')
    for uu in (4.6,7.8,11.0,14.2,17.0): s.column(uu,-12.95,3.2,6.35,0.12)
    s.rail(((4.1,-13.05),(17.4,-13.05)),3.65,4.5,n=15)
    for tt in (0.16,0.38,0.62,0.86):  # pale windows on red-brick garage
        s.win(((19.3,-11.5),(2.4,-11.5)),tt,1.05,1.2,3.15,'rect',mat='trim')
        s.win(((19.3,-11.5),(2.4,-11.5)),tt,1.05,3.95,5.65,'rect',mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m/total 9.2 m from 2.5-story form; Overture height 6.06 m flagged as low.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
