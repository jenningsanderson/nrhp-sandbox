#!/usr/bin/env python3
"""Mesilla Park Elementary School (15000039), 304 Bell Ave., Las Cruces.
Evidence read/viewed: NPS nomination Section 7 read; site/floor plans and main-facade photos in Text PDF viewed (Photos PDF not digitized). 1907 Henry Trost one-story Spanish Mission Revival school, yellow/red brick, hip roof, decorative pediment over main (west) entrance, centre entrance flanked by banks of sash windows, 1916 hip-roofed north/south classroom additions with banks of five sash, 1934 end additions, auditorium additions east, 1963 cafeteria, T-plan with long axis along Linden St., exposed rafter ends.
MATCH: REASSIGNED from same-release Overture dump: matches candidates were all distant houses; chosen 2,219.8 m2 footprint centred about 86 m ENE of NRHP point is the sprawling one-story school complex (height 5.53 m) whose outline/plan agreement with the nomination site plan is decisive. Coordinator: matches file missed this footprint.
Frame: u NE at 28deg (west main facade on stepped u[-26.2,-17.3] side), v NW along long school axis; masses inside u[-26.2,27.1] v[-30.4,37.7].
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="15000039"; NAME="Mesilla Park Elementary School"; GERS="1d78aaf9-420b-4ea2-a557-0ce956e5d3a5"
ANG=28.0; EAVE=4.9; TOTAL=7.1
WALL=[0.85, 0.61, 0.35, 1]; ROOF=[0.54, 0.35, 0.25, 1]; ACCENT=[0.63, 0.29, 0.21, 1]; TRIM=[0.95, 0.89, 0.77, 1]; TEXTURE="brick"  # yellow brick, tile/hip roof, red-brick accent
ANCHOR=(-106.76958839,32.27500794)
FOOTPRINTS=[
 {'gersId': '1d78aaf9-420b-4ea2-a557-0ce956e5d3a5', 'version': 2, 'outline': [[-106.7694788, 32.2748057], [-106.7692111, 32.2749251], [-106.7695215, 32.2754227], [-106.7697524, 32.2753197], [-106.7696949, 32.2752275], [-106.7696407, 32.2752517], [-106.7695779, 32.275151], [-106.7699028, 32.2750061], [-106.7698268, 32.2748843], [-106.7694907, 32.2750342], [-106.7694316, 32.2749394], [-106.7695438, 32.2748893], [-106.769576, 32.2749409], [-106.769716, 32.2748785], [-106.7695996, 32.274692], [-106.7694496, 32.2747589], [-106.7694788, 32.2748057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000c83d02243fb15ac090204bd52c234040188e31c13ab15ac0bdace4be3023404068041bd73fb15ac0bb89100d412340401f01929f43b15ac0e6b809ad3d23404079d965ae42b15ac0dcba9ba73a234040ea0a11cb41b15ac08ed59c723b2340405c0eaac340b15ac0193be1253823404053c6641646b15ac0aad95e66332340406665a0d744b15ac08857a3682f234040e0c4eb553fb15ac0092417523423404093a0095e3eb15ac0e1b0d93631234040bb75a33440b15ac09ac294922f23404056f2b1bb40b15ac099ea6e43312340404fcde50643b15ac0d0effb372f234040f140ae1e41b15ac0863c821b29234040e6fa88a93eb15ac079e4b44c2b234040c83d02243fb15ac090204bd52c234040",-106.76958839,32.27500794)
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
    s.walls(-26.2,9.5,-13.6,13.7,0,EAVE)  # 1907 historic block raised so it reads first
    s.roof_hip(-26.2,9.5,-13.6,13.7,EAVE,6.4,11.5,over=0.55)  # hip roof, wide overhang
    parapet(s,2.5,27.1,13.5,37.7,3.7,drop=0.5,cap='trim')  # pale flat roofs demote additions  # additions demoted: lower, plainer, parapeted (were flat slabs)
    parapet(s,-17.3,9.5,-30.4,-7.0,3.5,drop=0.5,cap='trim')
    parapet(s,9.5,27.1,-24.8,13.5,3.5,drop=0.5,cap='trim')
    vigas(s,((-26.2,13.7),(9.5,13.7)),18,4.65,mat='accent')  # exposed rafter ends
    # Openings/features
    W=((-26.2,-1.5),(-26.2,13.7))
    bank(s,W,(0.22,0.78),3,1.5,1.3,1.1,3.85)  # banks of sash flanking west entrance
    s.win(W,0.5,2.1,0.05,3.5,'door')
    bank(s,((-17.3,-30.4),(-17.3,-7.0)),(0.28,0.72),5,1.45,1.05,1.05,2.95)  # addition banks of five, smaller
    bank(s,((-26.2,13.7),(9.5,13.7)),(0.24,0.52,0.8),5,1.45,1.25,1.1,3.85)
    bank(s,((9.5,-13.6),(-26.2,-13.6)),(0.28,0.72),5,1.45,1.25,1.1,3.85)
    row(s,((27.1,-24.8),(27.1,37.7)),(0.2,0.5,0.8),1.2,1.1,2.95)
    row(s,((2.5,37.7),(27.1,37.7)),(0.3,0.7),1.2,1.1,2.95)
    # Materials/refinement + stage-6 judge fixes
    s.box(-27.45,-26.05,2.2,10.0,0,4.9,mat='wall')  # Spanish Mission Revival entrance bay, enlarged (was tiny)
    s.B.g.triangle('accent',P(s.T(-27.55,1.8),4.9),P(s.T(-27.55,10.4),4.9),P(s.T(-27.55,6.1),7.05))  # pedimented west entrance
    s.win(((-27.45,2.2),(-27.45,10.0)),0.5,1.35,5.15,6.35,'arch')
    for vv in (3.1,9.1): s.column(-27.75,vv,0,4.9,0.19)
    s.band(-26.2,9.5,-13.6,13.7,4.5,4.9,mat='trim',off=0.07)
    s.steps(((-26.2,-1.5),(-26.2,13.7)),0.5,w=3.2,top=0.4,n=3)
    s.chimney(18.0,25.0,3.7,4.9,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4 m/total 6.2 m at hip ridge; Overture height 5.53 m between eave and ridge, split from form/photos.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
