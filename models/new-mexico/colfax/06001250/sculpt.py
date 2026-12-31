#!/usr/bin/env python3
"""El Raton Theater (06001250), 115 N. Second St., Raton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (facade and entry detail). 1930 two-story brick Late Gothic Revival 'Medieval Spanish castle' theatre, symmetrical facade with crenellated parapet flanked by small towers, blind arcades, brackets, oriels, polychromatic tan/brown/blonde brick with white concrete trim, paired casements above, marquee and vertical El Raton neon sign, recessed entry with ticket booth, two commercial spaces flanking, flat roof at front/rear and gambrel roof over auditorium, red brick side walls.
MATCH: REASSIGNED: nearest/top candidate 9c194697 'R&D Honda' (score 31.9, 8.1 m, 246.5 m2) rejected as the wrong building; chosen candidate is Overture-named 'El Raton Theatre' (name-sim 0.94, 527.4 m2, 40.5x13.1 m theatre plan) 157.1 m from the NRHP point, which is offset north along Second St.
Frame: u along auditorium axis at -8.7deg (west facade at u=-18.5, auditorium east to u=21.3), v across 13.1 m facade width.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="06001250"; NAME="El Raton Theater"; GERS="eda1bba6-9679-42b3-857a-4b5bd10132ca"
ANG=-8.7; EAVE=9.0; TOTAL=11.8
WALL=[0.86, 0.69, 0.48, 1]; ROOF=[0.36, 0.30, 0.26, 1]; ACCENT=[0.56, 0.27, 0.18, 1]; TRIM=[0.96, 0.94, 0.88, 1]; TEXTURE="brick"  # tan/blonde facade brick, red-brick sides
ANCHOR=(-104.43906440,36.90264337)
FOOTPRINTS=[
 {'gersId': 'eda1bba6-9679-42b3-857a-4b5bd10132ca', 'version': 1, 'outline': [[-104.4389486, 36.90269], [-104.439267, 36.902725], [-104.439272, 36.9026121], [-104.4392398, 36.9026064], [-104.4388418, 36.9025573], [-104.4388172, 36.9026694], [-104.4389486, 36.90269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000000068debb171c5ac08f368e588b73424092cd55f31c1c5ac00b24287e8c7342401b834e081d1c5ac0a83c15cb88734240800640811c1c5ac08594449b887342408ac7eafb151c5ac00e2263ff8673424007bbbc94151c5ac0cb0cc0ab8a7342400068debb171c5ac08f368e588b734240",-104.43906440,36.90264337)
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
    parapet(s,-18.5,-11.5,-6.4,6.7,10.0)  # flat front roof behind crenellated parapet
    s.walls(-11.5,21.3,-6.4,6.7,0,8.6,mat='accent')  # red-brick auditorium sides
    gambrel_u(s,-11.5,21.3,-6.4,6.7,8.6,11.0)  # gambrel auditorium roof, not gable/hip
    s.box(-19.0,-17.5,-6.7,-5.1,0,11.0,mat='wall')
    s.box(-19.0,-17.5,5.1,6.7,0,11.0,mat='wall')
    for vv in (-5.9,5.9):  # twin facade towers: crenellated caps, blind arcade slits
        for k in range(4): s.box(-19.0+k*0.42,-18.68+k*0.42,vv-0.8,vv+0.8,11.0,11.55,mat='trim')
        s.win(((-19.0,vv-0.8),(-19.0,vv+0.8)),0.5,0.55,6.2,9.6,'gothic')
        s.box(-19.25,-18.9,vv-0.68,vv+0.68,4.45,6.05,mat='trim')  # oriel, enlarged to read at scale
    # Openings/features
    F=((-18.5,-6.4),(-18.5,6.7))
    bank(s,F,(0.26,0.74),2,1.5,1.25,5.7,9.1,'gothic')  # paired casements, larger, no overlapping second row (was muddled)
    for vv in (-4.9,-1.55,1.85,5.2): s.box(-18.72,-18.42,vv-0.28,vv+0.28,5.2,9.6,mat='trim')  # white-concrete blind-arcade piers framing the pairs
    row(s,F,(0.18,0.82),3.5,0.3,3.15)  # flanking commercial storefronts, enlarged
    for vv in (-4.2,4.35): s.box(-18.7,-18.38,vv-1.85,vv+1.85,3.15,3.5,mat='trim')  # storefront transom bands
    s.win(F,0.5,2.0,0.1,3.4,'door')
    for seg in (((-11.5,6.7),(21.3,6.7)),((21.3,-6.4),(-11.5,-6.4))):
        for tt in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(seg,tt,1.2,4.8,7.8,'arch',mat='trim')  # pale Gothic side windows on red brick
    # Materials/refinement + stage-6 judge fixes
    for i in range(7): s.box(-18.75,-18.25,-5.4+i*1.8,-4.6+i*1.8,10.0,10.55,mat='trim')
    s.band(-18.5,-11.5,-6.4,6.7,9.35,9.75,mat='trim',off=0.09)
    s.box(-20.6,-18.4,-2.9,2.9,3.55,4.15,mat='accent')  # marquee, proper projection
    s.box(-20.6,-20.35,-2.9,2.9,3.15,3.55,mat='trim')
    s.box(-19.85,-19.35,-0.5,0.5,4.15,11.4,mat='accent')  # vertical El Raton sign blade
    for k in range(7): s.box(-19.92,-19.86,-0.3,0.3,4.85+k*0.92,5.2+k*0.92,mat='trim')  # letter plates on sign face only, not wrapping stripes
    s.box(-18.45,-17.85,-0.65,0.65,0,2.45,mat='trim')  # ticket booth recessed behind facade plane
    s.box(-18.62,-18.4,-1.35,1.35,3.35,3.62,mat='trim')  # recessed-entry lintel under marquee
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0 m/total 11.0 m at facade towers/sign from two-story form and photo proportion; no Overture height. Inference flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
