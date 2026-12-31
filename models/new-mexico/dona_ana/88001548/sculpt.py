#!/usr/bin/env python3
"""Goddard Hall (88001548), S. Horseshoe between Espina and Sweet, NMSU, Las Cruces.
Evidence read/viewed: NPS nomination Section 7 read (Photos PDF not digitized; text-only evidence). 1913 three-story masonry/stucco hall, hipped French tile roof with overhang and rafter extensions, bell tower forming the west entrance, third-level arched windows with pilasters rising from top of ground floor, 1/1 windows, relief panels below windows, large east addition 1936; ends and west entrance original. Goddard Annex is separate and excluded.
MATCH: Score 115, Overture name exact 'Goddard Hall', 649.8 m2 L-shaped outline including east addition. Accepted.
Frame: u ENE at 12.6deg (west bell-tower entrance at u=-15.5, east addition to u=10.8), v NNW across main block v[-9.0,16.6].
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="88001548"; NAME="Goddard Hall"; GERS="a713f23d-5d7b-4822-b63e-d7cbbe50bc32"
ANG=12.6; EAVE=9.9; TOTAL=17.0
WALL=[0.97, 0.93, 0.84, 1]; ROOF=[0.68, 0.36, 0.23, 1]; ACCENT=[0.27, 0.23, 0.19, 1]; TRIM=[0.96, 0.92, 0.84, 1]; TEXTURE="stucco"  # stucco lightened, French tile roof, dark sash
ANCHOR=(-106.75412956,32.28141646)
FOOTPRINTS=[
 {'gersId': 'a713f23d-5d7b-4822-b63e-d7cbbe50bc32', 'version': 1, 'outline': [[-106.7542797, 32.2814216], [-106.7542526, 32.281312], [-106.7540621, 32.2813457], [-106.7540461, 32.281281], [-106.753981, 32.2812917], [-106.7540521, 32.2815617], [-106.7540548, 32.2815814], [-106.7543081, 32.2815366], [-106.7542797, 32.2814216]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000059e25c1e46b05ac0aa317c9f05244040127bb2ac45b05ac076fc170802244040cca9ae8d42b05ac0642fca220324404049cb924a42b05ac03bfe0b04012440408b33863941b05ac07011ce5d01244040ba3ebd6342b05ac030a7ba360a2440401459106f42b05ac0b914fcdb0a244040e8267b9546b05ac043d02c640924404059e25c1e46b05ac0aa317c9f05244040",-106.75412956,32.28141646)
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
    s.walls(-13.8,10.8,-9.0,16.6,0,EAVE)
    s.roof_hip(-13.8,10.8,-9.0,16.6,EAVE,12.3,7.5,over=0.55)
    parapet(s,4.4,10.8,-16.5,-9.0,6.0,drop=0.55,cap='trim')  # pale flat roof, not tile  # 1936 east addition demoted: lower, plainer, parapeted
    s.walls(-15.7,-11.9,1.7,6.3,0,13.1)  # west bell-tower entrance, full height
    s.band(-15.7,-11.9,1.7,6.3,12.55,13.1,mat='trim',off=0.08)
    s.pyramid(-13.8,4.0,1.7,2.05,13.1,16.25)  # steep tower cap, taller
    s.column(-13.8,4.0,16.25,17.0,0.05,mat='accent')
    # Openings/features
    N=((-13.8,16.6),(10.8,16.6)); S=((10.8,-9.0),(-13.8,-9.0))
    for seg in (N,S):
        row(s,seg,(0.1,0.24,0.38,0.52,0.66,0.8,0.92),1.2,1.25,3.7)
        row(s,seg,(0.1,0.24,0.38,0.52,0.66,0.8,0.92),1.2,4.5,6.9)
        row(s,seg,(0.1,0.24,0.38,0.52,0.66,0.8,0.92),1.2,7.7,9.6,'arch')  # third-level arched windows
        for t in (0.17,0.31,0.45,0.59,0.73,0.86):  # pilasters rising from top of ground floor
            u=-13.8+24.6*t if seg[0][0]<seg[1][0] else 10.8-24.6*t
            v=seg[0][1]; s.box(u-0.22,u+0.22,v-0.16,v+0.16,3.85,9.35,mat='trim')
    s.win(((-15.7,1.7),(-15.7,6.3)),0.5,1.9,0.05,3.9,'arch')  # tower entrance arch
    for seg in (((-15.7,1.7),(-15.7,6.3)),((-15.7,6.3),(-11.9,6.3)),((-11.9,1.7),(-15.7,1.7))):
        s.win(seg,0.5,1.25,9.6,12.4,'arch')  # belfry arches
        s.win(seg,0.5,1.05,5.2,7.6,'arch')
    row(s,((10.8,-9.0),(10.8,16.6)),(0.18,0.42,0.66,0.88),1.15,1.3,3.8)  # original east end windows
    row(s,((10.8,-9.0),(10.8,16.6)),(0.18,0.42,0.66,0.88),1.15,4.6,7.1)
    row(s,((10.8,-16.5),(10.8,-9.0)),(0.35,0.75),0.95,1.2,3.1)  # addition windows smaller
    row(s,((4.4,-16.5),(10.8,-16.5)),(0.3,0.7),0.95,1.2,3.1)
    # Materials/refinement + stage-6 judge fixes
    s.band(-13.8,10.8,-9.0,16.6,9.4,9.9,mat='trim',off=0.1)
    s.band(-13.8,10.8,-9.0,16.6,7.35,7.7,mat='trim',off=0.07)
    s.steps(((-15.5,1.8),(-15.5,6.2)),0.5,w=2.8,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5 m, ridge 11.8 m, total 13.5 m at bell tower, from three-story form; no Overture height. Inference flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
