#!/usr/bin/env python3
"""Colfax County Courthouse in Springer (87000883), 614 Maxwell Ave., Springer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (northwest corner view showing east tower front and long north side). 1882 Second Empire two-story linear church-form courthouse, three-story central tower/pavilion on symmetrical east front, mansard and hipped shingled roofs, bracketed cornice, painted brick, square central pavilion windows on three sides, paired 2/2 sash with six-light transoms and segmental/soldier arches, pitched roof behind, several chimneys, front gabled to meet tower, rear hipped with small gablet, stone foundation, small rear brick jail extension with hipped roof; now museum/interpretive centre.
MATCH: Matches file had ZERO candidates; NRHP point (-104.59127,36.49815) is far north of Springer and wrong. Reassigned from same-release Overture dump: 'Santa Fe Trail Interpretive Center' 443.2 m2 in Springer, outline main rectangle plus east central-pavilion protrusion about 9 m wide centred on east facade, matching nomination plan and museum use. 'Historic Colfax County Courthouse' in Cimarron is a different building and was not used.
Frame: u east at 0.1deg (main block u[-12.8,11.0], east pavilion to u=20.3, rear jail west to u=-16.3), v north across 14.3 m.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="87000883"; NAME="Colfax County Courthouse in Springer"; GERS="8b7de2b6-07e3-4dd9-9047-f2c2d50546db"
ANG=0.1; EAVE=7.0; TOTAL=18.4
WALL=[0.97, 0.93, 0.85, 1]; ROOF=[0.37, 0.35, 0.33, 1]; ACCENT=[0.50, 0.37, 0.27, 1]; TRIM=[0.98, 0.96, 0.92, 1]; TEXTURE="brick"  # painted brick lightened (read beige), shingled mansard, stone foundation
ANCHOR=(-104.59524117,36.36392845)
FOOTPRINTS=[
 {'gersId': '8b7de2b6-07e3-4dd9-9047-f2c2d50546db', 'version': 3, 'outline': [[-104.5950149, 36.3638836], [-104.5950152, 36.3639667], [-104.5951237, 36.3639665], [-104.5951238, 36.3639945], [-104.595384, 36.3639941], [-104.5953839, 36.3639554], [-104.5954228, 36.3639553], [-104.5954227, 36.3639061], [-104.5953835, 36.3639062], [-104.5953834, 36.3638646], [-104.595118, 36.363865], [-104.5951181, 36.3638834], [-104.5950149, 36.3638836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000007e0860b914265ac07fc6e0bc932e4240de27a2ba14265ac0a1aaf875962e4240c524b78116265ac0772b4b74962e42408f84228216265ac041b62c5f972e4240f2237ec51a265ac0eeb7d15b972e424028c412c51a265ac0ef192e17962e4240bc523b681b265ac05a5a5716962e4240f2f2cf671b265ac04f289f79942e4240fe4465c31a265ac0e4e7757a942e424034e5f9c21a265ac008967e1d932e4240b3d0ce6916265ac05b94d920932e42407d303a6a16265ac0554733bb932e42407e0860b914265ac07fc6e0bc932e4240",-104.59524117,36.36392845)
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
    s.walls(-12.8,11.0,-7.0,7.3,0,EAVE)
    mansard(s,-13.0,11.2,-7.2,7.5,EAVE,9.2,2.4)  # Second Empire mansard, steep slope + flat top
    s.roof_hip(-10.4,8.6,-4.6,4.9,9.2,10.1,3.6,over=0.1)  # hipped roof behind mansard
    parapet(s,11.0,16.0,-5.0,4.2,7.0,drop=0.5)
    s.walls(15.0,20.3,-2.35,2.35,0,12.2)  # tower narrowed and raised (was squat, merged with pavilion)
    mansard(s,15.3,20.0,-2.05,2.05,12.2,13.9,1.25)  # tower mansard cap
    s.pyramid(17.65,0.0,1.35,1.05,13.9,17.7)  # tall narrow spire, photo scale
    s.column(17.65,0.0,17.7,18.4,0.06,mat='accent')
    s.walls(-16.3,-12.8,-2.4,3.0,0,3.6,mat='trim')  # rear jail demoted: lower, plainer painted brick
    s.roof_hip(-16.3,-12.8,-2.4,3.0,3.6,4.7,1.6,over=0.25)
    # Openings/features
    N=((-12.8,7.3),(11.0,7.3)); S=((11.0,-7.0),(-12.8,-7.0))
    for seg in (N,S):
        bank(s,seg,(0.16,0.38,0.62,0.85),2,1.25,1.0,1.25,3.35)  # paired 2/2 sash
        bank(s,seg,(0.16,0.38,0.62,0.85),2,1.25,1.0,4.35,6.45)
    E=((20.3,-2.35),(20.3,2.35))
    s.win(E,0.5,1.55,0.1,3.0,'door')
    row(s,E,(0.5,),1.15,4.4,6.6)
    row(s,E,(0.5,),1.2,7.9,10.6,'arch')  # square pavilion/tower window, taller tower
    row(s,((15.0,2.35),(20.3,2.35)),(0.5,),1.05,4.4,6.6)
    row(s,((20.3,-2.35),(15.0,-2.35)),(0.5,),1.05,4.4,6.6)
    row(s,((15.0,2.35),(20.3,2.35)),(0.5,),1.05,7.9,10.4,'arch')
    row(s,((16.0,4.2),(16.0,-5.0)),(0.16,0.84),1.05,1.3,3.4)
    # Materials/refinement + stage-6 judge fixes
    s.band(-12.8,11.0,-7.0,7.3,6.5,7.0,mat='trim',off=0.12)  # bracketed cornice
    for k in range(16): s.box(-12.2+k*1.5,-11.85+k*1.5,7.22,7.52,6.05,6.5,mat='trim')
    for k in range(16): s.box(-12.2+k*1.5,-11.85+k*1.5,-7.52,-7.22,6.05,6.5,mat='trim')
    for u in (-9.0,-4.5,0.0,4.5,8.5): s.dormer(u,6.4,'N',7.35,1.0,1.4,1.4)  # mansard dormers
    s.band(15.0,20.3,-2.35,2.35,11.7,12.2,mat='trim',off=0.09)  # tower cornice
    s.band(15.0,20.3,-2.35,2.35,7.15,7.5,mat='trim',off=0.07)
    s.band(-12.8,11.0,-7.0,7.3,0,0.55,mat='accent',off=0.07)
    for u in (-8.0,0.0,7.0): s.chimney(u,0.15,9.1,10.5,0.8)
    s.steps(((20.3,-2.35),(20.3,2.35)),0.5,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m, main ridge 9.5 m, total 14.5 m at tower spire from two/three-story form and photo; Overture height 5.25 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
