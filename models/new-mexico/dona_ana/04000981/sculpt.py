#!/usr/bin/env python3
"""Branigan, Thomas, Memorial Library (04000981), 106 W. Hadley St., Las Cruces.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed. 1935 one-story Spanish-Pueblo Revival library, white stucco over hollow tile, flat roofs and parapets, cubic volumes around a courtyard, central stack-room volume and ornamental bell tower tallest, west lecture wing, east children's/office wing, south facade to Hadley St., courtyard portal with latillas/vigas on six pine columns, deeply recessed metal casements with wood lintels and wrought-iron grates.
MATCH: Primary top candidate score 37.1, dist 2.9 m, 516.6 m2 accepted; west wing is the separate 256.9 m2 footprint west across the courtyard, modelled as a second FOOTPRINT. Rejected Overture-named 'Thomas Branigan Memorial Library' 208.5 m northeast (2,490.8 m2): that is the modern library, not the historic Branigan building.
Frame: u NNE at 75.9deg (south facade at u=-14.6), v WNW; primary masses u[-14.6,10.6] v[-9.3,13.1], west wing centred near v=34 across courtyard.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="04000981"; NAME="Branigan, Thomas, Memorial Library"; GERS="6e943b7c-ed2d-4387-bbd2-2cf70ae0672d"
ANG=75.9; EAVE=4.2; TOTAL=13.2
WALL=[1.0, 0.99, 0.96, 1]; ROOF=[0.90, 0.86, 0.78, 1]; ACCENT=[0.33, 0.23, 0.16, 1]; TRIM=[0.94, 0.9, 0.82, 1]; TEXTURE="stucco"  # white stucco lightened, pale flat roofs, pine vigas/columns
ANCHOR=(-106.78030122,32.31455905)
FOOTPRINTS=[
 {'gersId': '6e943b7c-ed2d-4387-bbd2-2cf70ae0672d', 'version': 2, 'outline': [[-106.7804739, 32.3144599], [-106.780243, 32.314411], [-106.7801948, 32.3145736], [-106.7802521, 32.3145858], [-106.7802349, 32.3146436], [-106.7804086, 32.3146804], [-106.7804739, 32.3144599]]},
 {'gersId': '89eec4fc-57c5-4cef-8381-03ff5c6afd3d', 'version': 3, 'outline': [[-106.7807351, 32.3145962], [-106.7806015, 32.3145727], [-106.7805571, 32.3147531], [-106.7806908, 32.3147766], [-106.7807351, 32.3145962]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006cf8cc48f3b15ac0a433d53840284040b5fb5580efb15ac05740a19e3e28404098a02bb6eeb15ac0ae179ef243284040a90881a6efb15ac09c64f55844284040a9ac5c5eefb15ac0a6f2d13d4628404019a1e936f2b15ac09a588572472840406cf8cc48f3b15ac0a433d53840284040",-106.78030122,32.31455905)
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
    parapet(s,-14.6,-5.5,-9.3,13.1,4.2,drop=0.65)  # white stucco cubic volumes, flat roofs behind parapets
    parapet(s,-5.5,4.0,-9.3,13.1,5.0,drop=0.65)
    parapet(s,-6.0,3.0,-4.5,8.0,6.5,drop=0.65)  # central stack-room volume
    parapet(s,4.0,10.6,-3.8,13.1,4.2,drop=0.65)
    parapet(s,-5.0,14.0,27.8,40.4,4.2,drop=0.65)  # west lecture wing across courtyard
    s.walls(2.4,4.4,10.35,12.55,0,10.4)  # ornamental bell tower narrowed/raised to photo scale, tallest element
    s.band(2.4,4.4,10.35,12.55,9.9,10.4,mat='trim',off=0.08)
    s.pyramid(3.4,11.45,1.3,1.4,10.4,12.45)  # steep tower cap
    s.column(3.4,11.45,12.45,13.2,0.05,mat='accent')
    # Openings/features
    S=((-14.6,-9.3),(-14.6,13.1))
    bank(s,S,(0.25,0.75),3,1.45,1.1,1.1,3.2)  # grouped recessed casements, south facade
    s.win(S,0.5,1.6,0.1,2.9,'door')
    row(s,((-14.6,-9.3),(10.6,-9.3)),(0.15,0.35,0.55,0.8),1.1,1.15,3.15)
    row(s,((10.6,13.1),(-14.6,13.1)),(0.2,0.45,0.7),1.1,1.15,3.15)
    bank(s,((-5.0,27.8),(14.0,27.8)),(0.2,0.5,0.8),3,1.4,1.1,1.05,3.25)  # west lecture wing grouped casements (was blank slab)
    bank(s,((14.0,40.4),(-5.0,40.4)),(0.25,0.55,0.82),3,1.4,1.1,1.05,3.25)
    row(s,((-5.0,40.4),(-5.0,27.8)),(0.3,0.7),1.1,1.05,3.25)
    row(s,((14.0,27.8),(14.0,40.4)),(0.3,0.7),1.1,1.05,3.25)
    s.win(((-5.0,27.8),(14.0,27.8)),0.5,1.5,0.1,2.95,'door')
    for seg in (((2.4,10.35),(4.4,10.35)),((4.4,12.55),(2.4,12.55)),((2.4,12.55),(2.4,10.35)),((4.4,10.35),(4.4,12.55))):
        s.win(seg,0.5,0.95,7.9,9.7,'arch')  # four arched belfry openings
        s.win(seg,0.5,0.8,3.4,5.2,'arch')
    # Materials/refinement + stage-6 judge fixes
    s.box(-4.5,3.5,13.1,16.2,3.05,3.3,mat='accent')  # courtyard portal: latillas/vigas on six pine columns
    for i in range(6): s.column(-3.8+i*1.45,15.7,0,3.05,0.15,mat='accent')
    vigas(s,((-14.6,13.1),(10.6,13.1)),14,3.85)
    vigas(s,((-5.0,27.8),(14.0,27.8)),14,3.85)
    vigas(s,((14.0,40.4),(-5.0,40.4)),14,3.85)
    s.band(-14.6,4.0,-9.3,13.1,3.85,4.2,mat='trim',off=0.06)
    s.band(-5.0,14.0,27.8,40.4,3.85,4.2,mat='trim',off=0.06)
    s.steps(((-14.6,-9.3),(-14.6,13.1)),0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2 m (Overture primary height 4.92 m for taller stack volume, modelled 6.5 m), total 9.0 m at bell tower from photo proportion; tower height is inference.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
