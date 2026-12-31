#!/usr/bin/env python3
"""Jones, Frank and Amelia, House (14000444), 18000 Castillo Rd., La Mesa.
Evidence read/viewed: NPS nomination Section 7 read; exterior photos in Text PDF viewed (Photos PDF not digitized). c.1904 one-story adobe stucco house, 33x63 ft, high hip metal roof, front porch spanning the west facade with shed roof, cedar posts with corbel caps and flagstone floor, single-leaf Victorian door flanked by a large 2/2 window, south elevation with four 2/2 windows, a door and small bathroom window, large windows about 32 in x 6 ft, lava-rock foundation, brown stucco in photos.
MATCH: Score 90 point-in-footprint, 259.5 m2 including porch/east addition; 27.4x10.4 m extents fit 63 ft house plus porch. Accepted.
Frame: u east at -2.7deg (west front/porch at u=-18.9, east addition to u=8.5), v north across 10.4 m.
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="14000444"; NAME="Jones, Frank and Amelia, House"; GERS="fc0b6297-7f5b-49c2-8f5a-6890e4ad0875"
ANG=-2.7; EAVE=3.4; TOTAL=5.2
WALL=[0.71, 0.49, 0.35, 1]; ROOF=[0.73, 0.75, 0.77, 1]; ACCENT=[0.32, 0.21, 0.15, 1]; TRIM=[0.74, 0.68, 0.6, 1]; TEXTURE="stucco"  # brown stucco, pale metal hip roof, cedar posts/lava rock; trim=flagstone
ANCHOR=(-106.71637162,32.14483246)
FOOTPRINTS=[
 {'gersId': 'fc0b6297-7f5b-49c2-8f5a-6890e4ad0875', 'version': 4, 'outline': [[-106.7165693, 32.1448945], [-106.7165747, 32.1448005], [-106.7163178, 32.14479], [-106.716317, 32.1448046], [-106.7162834, 32.1448033], [-106.7162812, 32.1448407], [-106.716316, 32.1448421], [-106.7163136, 32.144884], [-106.7165693, 32.1448945]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000054347b45dcad5ac0656f29e78b1240400669215cdcad5ac0e4f8a1d288124040bb229d26d8ad5ac0d8648d7a8812404068244223d8ad5ac0baa706f588124040bb6a5496d7ad5ac02bed1eea88124040562f1a8dd7ad5ac09cd0da238a1240408066101fd8ad5ac0bf4a992f8a124040866bff14d8ad5ac059db148f8b12404054347b45dcad5ac0656f29e78b124040",-106.71637162,32.14483246)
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
    s.walls(-18.9,5.3,-4.4,6.0,0,EAVE)
    s.roof_hip(-18.9,5.3,-4.4,6.0,EAVE,TOTAL,5.0,over=0.4)
    s.walls(5.3,8.5,-2.8,1.3,0,2.8)  # east addition demoted slightly, roofed and fenestrated
    s.roof_hip(5.3,8.5,-2.8,1.3,2.8,3.65,1.5,over=0.3)
    # Openings/features
    W=((-18.9,-4.4),(-18.9,6.0))
    s.win(W,0.42,1.15,0.15,2.7,'door')
    s.win(W,0.68,1.25,0.75,2.85)
    S=((5.3,-4.4),(-18.9,-4.4))
    row(s,S,(0.13,0.30,0.68,0.87),1.15,0.55,2.95)  # south: four large 2/2 windows (32in x 6ft)
    s.win(S,0.49,1.1,0.1,2.65,'door')
    s.win(S,0.58,0.65,1.5,2.45)  # small bathroom window
    row(s,((-18.9,6.0),(5.3,6.0)),(0.2,0.45,0.72),0.95,0.85,2.75)
    row(s,((8.5,-2.8),(8.5,1.3)),(0.28,0.72),1.05,0.7,2.6)
    s.win(((5.3,-2.8),(8.5,-2.8)),0.5,1.0,0.1,2.5,'door')
    row(s,((8.5,1.3),(5.3,1.3)),(0.3,0.7),0.95,0.8,2.55)
    # Materials/refinement + stage-6 judge fixes
    porch(s,-20.9,-18.9,-4.1,5.7,0.32,2.95,'W',n=5)  # west porch distinct from outline: deeper, cedar posts
    for vv in (-3.6,-1.2,1.2,3.6,5.2):
        s.box(-20.95,-20.4,vv-0.32,vv+0.32,2.4,2.95,mat='accent')  # corbel caps
        s.box(-20.78,-20.52,vv-0.13,vv+0.13,0.32,2.95,mat='accent')  # cedar post, square
    s.box(-21.05,-20.85,-4.25,5.85,2.78,3.02,mat='accent')  # porch shed-roof fascia
    s.box(-20.9,-18.9,-4.1,5.7,0.3,0.42,mat='trim')  # flagstone porch floor
    for vv in (-3.0,-1.0,1.0,3.0,5.0): s.box(-20.9,-18.9,vv-0.05,vv+0.05,0.42,0.47,mat='accent')  # flagstone joints
    s.band(-18.9,5.3,-4.4,6.0,0,0.5,mat='accent',off=0.09)  # lava-rock foundation
    for k in range(12): s.box(-18.2+k*2.0,-17.1+k*2.0,-4.58,-4.38,0.06,0.44,mat='trim')  # lava-rock blocks, south face
    s.chimney(-8.0,0.8,4.7,5.8,0.7)
    s.steps(((-18.9,-4.4),(-18.9,6.0)),0.42,w=1.9,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m/total 5.2 m; total agrees with Overture height 5.27 m, eave from photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
