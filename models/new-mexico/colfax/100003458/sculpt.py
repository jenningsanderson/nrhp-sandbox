#!/usr/bin/env python3
"""Cimarron Mercantile (100003458), 709 S. Collison St., Cimarron.
Evidence read/viewed: NPS nomination Section 7 read; floor plans and historic photos in Text PDF viewed (Photos endpoint placeholder). c.1895 two adobe buildings joined c.1925, one-story U-plan, adobe/structural tile/concrete, long side-gable corrugated-metal roof with cross-gable/dormer at south end, south temple-front with symmetrical centre door flanked by windows, north storefront, continuous post-and-beam portal with Spanish tile along west front wrapping the north storefront, c.1940 warehouse addition, small adobe apartment east.
MATCH: Top candidate accepted provisionally: score 32.5 (<34), dist 7.5 m, 514.0 m2, Overture name 'Barlow, Sanderson, and Company Stage Office' (nomination other name Wells Fargo & Co. Office); notched outline north of point fits U-plan with east warehouse wing. Schwenk's Hall/Old Jail alternatives rejected by position/form.
Frame: u NNE at 77.1deg along main block (south temple front u=-12.6, north storefront u=13.1), v WNW; main block v[2.6,12.9], east warehouse wing u[3.4,11.4] v[-17.4,2.6], portal on west v=12.9.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="100003458"; NAME="Cimarron Mercantile"; GERS="12c70cfe-60e3-4616-9d75-b75480bfd3d7"
ANG=77.1; EAVE=3.8; TOTAL=5.1
WALL=[0.85, 0.69, 0.51, 1]; ROOF=[0.64, 0.66, 0.64, 1]; ACCENT=[0.62, 0.32, 0.20, 1]; TRIM=[0.94, 0.88, 0.76, 1]; TEXTURE="stucco"  # adobe, pale corrugated-metal roofs (were oversized grey), Spanish tile
ANCHOR=(-104.92076667,36.50414353)
FOOTPRINTS=[
 {'gersId': '12c70cfe-60e3-4616-9d75-b75480bfd3d7', 'version': 2, 'outline': [[-104.9205683, 36.5041393], [-104.9205486, 36.5042092], [-104.9207672, 36.504249], [-104.9207629, 36.5042643], [-104.9208745, 36.5042846], [-104.9209384, 36.5040581], [-104.9208441, 36.5040409], [-104.9208443, 36.5040405], [-104.9207437, 36.5040221], [-104.9207189, 36.50411], [-104.9208022, 36.5041252], [-104.9207869, 36.5041792], [-104.9205683, 36.5041393]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000ff8e4d97ea3a5ac06d10f7a2874042403bd8ac44ea3a5ac0d12b54ed89404240b0ce8cd9ed3a5ac03605323b8b404240b0b783c7ed3a5ac02a858abb8b4042401a4e999bef3a5ac02f70d4658c4042405b689da7f03a5ac05764cff984404240bb8d171cef3a5ac057ac866984404240504dee1cef3a5ac004ae2b6684404240e0dffb76ed3a5ac00afbd1cb83404240c813f70eed3a5ac014cb2dad864042406ec5596cee3a5ac0738baf2c8740424074852d2cee3a5ac067a9abf188404240ff8e4d97ea3a5ac06d10f7a287404240",-104.92076667,36.50414353)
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
    s.walls(-12.6,-2.0,2.6,12.9,0,EAVE)  # south residence block of the U-plan
    s.roof_gable(-12.6,-2.0,2.6,12.9,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(3.0,13.1,2.6,12.9,0,EAVE)  # north store/warehouse block
    s.roof_gable(3.0,13.1,2.6,12.9,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-2.0,3.0,2.6,8.2,0,3.3)  # c.1925 infill connector; open notch west of it reads as the U
    s.roof_shed_v(-2.0,3.0,2.6,8.2,3.9,3.35,over=0.2)
    parapet(s,3.4,11.4,-17.4,2.6,2.55,drop=0.45,cap='roof')  # c.1940 east warehouse demoted: lower, plainer, parapeted
    # Openings/features
    W=((-12.6,12.9),(13.1,12.9))
    row(s,W,(0.14,0.32,0.62,0.8),1.15,1.1,3.0)
    s.win(W,0.47,1.5,0.1,2.8,'door'); s.win(W,0.92,1.3,0.1,2.8,'door')
    S=((-12.6,2.6),(-12.6,12.9))
    row(s,S,(0.22,0.78),1.15,1.1,3.0)
    s.win(S,0.5,1.45,0.1,2.85,'door')
    N=((13.1,2.6),(13.1,12.9))
    row(s,N,(0.22,0.78),2.7,0.45,3.05)  # north plate-glass storefront
    s.win(N,0.5,1.5,0.1,2.85,'door')
    row(s,((11.4,-17.4),(3.4,-17.4)),(0.25,0.6,0.88),0.85,1.1,2.25)
    s.win(((11.4,-17.4),(11.4,2.6)),0.5,1.9,0.1,2.3,'door')
    row(s,((11.4,-17.4),(11.4,2.6)),(0.2,0.8),0.85,1.1,2.25)
    # Materials/refinement + stage-6 judge fixes
    porch(s,-12.4,13.0,12.9,14.7,0.25,3.05,'N',n=11)  # continuous portal, west front
    s.box(-12.6,13.2,12.75,14.9,3.21,3.38,mat='accent')  # Spanish-tile portal roof
    s.B.g.triangle('trim',P(s.T(-12.8,3.1),3.85),P(s.T(-12.8,12.2),3.85),P(s.T(-12.8,7.65),5.35))  # south temple-front pediment, enlarged so historic front reads first
    s.box(-13.05,-12.7,3.3,12.0,3.55,3.9,mat='trim')  # temple-front entablature
    for vv in (3.9,11.4): s.column(-13.05,vv,0.25,3.9,0.14)
    s.box(12.95,13.2,3.2,12.3,3.35,3.85,mat='accent')  # north storefront sign band
    s.dormer(-9.5,7.75,'W',4.25,1.05,1.3,1.5)  # cross-gable dormer on lowered roof
    s.chimney(6.0,7.75,4.6,5.6,0.7)
    s.chimney(-4.0,7.75,4.6,5.6,0.7)
    s.steps(((-12.6,2.6),(-12.6,12.9)),0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8 m/total 5.6 m from one-story form, plans and historic photos; Overture height 2.60 m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
