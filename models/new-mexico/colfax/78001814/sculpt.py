#!/usr/bin/env python3
"""St. John's Methodist Episcopal Church (78001814), 17 mi. (27 km) E of Raton on NM 72, Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (both elevations, window detail). 1897-98 church 24x36 ft, red sandstone broken-coursed walls, white sandstone quoins and arched window/door trim, three arched 4/4 windows each side with green shutters, arched doorway in north facade, plaque centred under apex, grey-green composition shingle pitched roof, dark green eave trim, concrete foundation/apron.
MATCH: Score 90 point-in-footprint, only candidate, 120.4 m2, 12.8x9.1 m outline somewhat larger than nomination 7.3x11.0 m (ML outline). Accepted with size flag.
Frame: u southward at -88.6deg (north entrance facade u=-6.4), v east across 9.1 m.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="78001814"; NAME="St. John's Methodist Episcopal Church"; GERS="dd225ecd-617c-475f-90ca-5430597bc8a1"
ANG=-88.6; EAVE=4.0; TOTAL=5.9
WALL=[0.65, 0.35, 0.25, 1]; ROOF=[0.37, 0.47, 0.41, 1]; ACCENT=[0.12, 0.36, 0.23, 1]; TRIM=[0.96, 0.93, 0.86, 1]; TEXTURE="stone"  # red sandstone, grey-green shingles, dark-green shutters/trim
ANCHOR=(-104.20546518,36.91448350)
FOOTPRINTS=[
 {'gersId': 'dd225ecd-617c-475f-90ca-5430597bc8a1', 'version': 4, 'outline': [[-104.2055144, 36.9144247], [-104.2054126, 36.9144266], [-104.2054159, 36.9145423], [-104.2055178, 36.9145404], [-104.2055144, 36.9144247]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dab6de25270d5ac0ca935ade0b754240edcbe37a250d5ac0d6cb4aee0b7542400525bb88250d5ac081a7dab80f754240bc6f2134270d5ac0756feaa80f754240dab6de25270d5ac0ca935ade0b754240",-104.20546518,36.91448350)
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
    s.box(-6.4,6.4,-4.5,4.5,0,0.28,mat='trim')  # concrete apron filling inflated outline; church itself at nomination 11.0x7.3 m
    s.walls(-5.5,5.5,-3.65,3.65,0.28,EAVE)
    s.roof_gable(-5.5,5.5,-3.65,3.65,EAVE,TOTAL,axis='u',over=0.3)  # lower pitch
    # Openings/features
    row(s,((-5.5,3.65),(5.5,3.65)),(0.2,0.5,0.8),1.0,1.1,3.45,'arch')  # three arched windows each side
    row(s,((5.5,-3.65),(-5.5,-3.65)),(0.2,0.5,0.8),1.0,1.1,3.45,'arch')
    for uu in (-3.3,0.0,3.3):  # green shutters flanking every side window
        for vv in (-3.77,3.77):
            s.box(uu-0.92,uu-0.6,vv-0.09,vv+0.09,1.1,3.3,mat='accent')
            s.box(uu+0.6,uu+0.92,vv-0.09,vv+0.09,1.1,3.3,mat='accent')
    N=((-5.5,-3.65),(-5.5,3.65))
    s.win(N,0.58,1.25,0.28,3.0,'arch')
    s.win(((5.5,3.65),(5.5,-3.65)),0.5,0.9,1.5,3.3,'arch')
    # Materials/refinement + stage-6 judge fixes
    for u,v in ((-5.5,-3.65),(-5.5,3.65),(5.5,-3.65),(5.5,3.65)):  # white sandstone quoins, alternating blocks
        for k in range(6): s.box(u-0.26,u+0.26,v-0.26,v+0.26,k*0.72,k*0.72+0.42,mat='trim')
    s.box(-5.76,-5.46,-0.85,0.85,4.35,5.2,mat='trim')  # plaque centred under apex
    s.win(N,0.58,1.35,3.1,4.15,'arch')
    s.band(-5.5,5.5,-3.65,3.65,3.78,4.0,mat='accent',off=0.07)  # dark-green eave trim
    s.band(-5.5,5.5,-3.65,3.65,0.28,0.62,mat='trim',off=0.06)  # concrete foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2 m/total 6.4 m from 24 ft width, pitched roof and photos; no Overture height. Inference flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
