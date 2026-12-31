#!/usr/bin/env python3
"""Dorsey Mansion (70000399), About 12 mi. NE of Abbott off U.S. 56., Abbott.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF viewed (tower/veranda, log wing roofs, interior). Two connected two-story elements over stone basements: L-shaped squared/chinked log portion with wood-shingle roof and tapering fieldstone fireplace chimney on west wall; hewn sandstone portion with composition roof, octagonal tower with sculptured portraits, eagle and two gargoyles above, veranda around tower at first-story level; 36 rooms, seven fireplaces.
MATCH: PROVISIONAL REASSIGNMENT: all matches candidates scored 0; chosen 577.3 m2 residential/house footprint about 185 m west of NRHP point, outline of two connected bars with notch matching log+stone elements. Rejected 3,433.9 m2 ML blob east and small sheds. No Overture name; identity by size, residential class, isolation and two-bar shape only.
Frame: u east at -4deg, v north; log wing west/north, stone wing east u[1.6,14.9] v[-13.9,11.3], octagonal tower near (10,8).
No procedural generator; explicit dimensions from evidence above. Anchor =
primary footprint ring vertex-mean, never the NRHP point."""
import json, math, sys
from pathlib import Path
REF="70000399"; NAME="Dorsey Mansion"; GERS="ccafb18b-ebc1-40bb-a3c8-13dac0d7d9a0"
ANG=-4.0; EAVE=6.5; TOTAL=13.6
WALL=[0.83, 0.69, 0.51, 1]; ROOF=[0.50, 0.42, 0.34, 1]; ACCENT=[0.50, 0.36, 0.24, 1]; TRIM=[0.93, 0.87, 0.73, 1]; TEXTURE="stone"  # hewn sandstone / wood shingle / squared log, all lightened (read very dark); identity still unverified
ANCHOR=(-104.19369203,36.48678421)
FOOTPRINTS=[
 {'gersId': 'ccafb18b-ebc1-40bb-a3c8-13dac0d7d9a0', 'version': 2, 'outline': [[-104.1938917, 36.4867606], [-104.1938996, 36.4866695], [-104.1935371, 36.4866491], [-104.1935174, 36.4868765], [-104.1936035, 36.4868813], [-104.1936175, 36.4867195], [-104.1936792, 36.4867229], [-104.1936636, 36.4869023], [-104.1937487, 36.4869071], [-104.193762, 36.4867533], [-104.1938917, 36.4867606]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000d09dbbb8680c5ac09cfddc2b4e3e4240472dded9680c5ac0f73aa92f4b3e424003c46ee9620c5ac05d9088844a3e42403f0dce96620c5ac071581af8513e42400839efff630c5ac059445e20523e4240bb9ba73a640c5ac0a96917d34c3e4240977a713d650c5ac06ddb9cef4c3e42403d1b03fc640c5ac0706c87d0523e42401f89f260660c5ac05958cbf8523e4240494dbb98660c5ac02b5ca0ee4d3e4240d09dbbb8680c5ac09cfddc2b4e3e4240",-104.19369203,36.48678421)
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
    s.walls(-17.7,-6.0,-13.9,-3.8,0,6.2,mat='accent')  # squared-log wing: dark log walls, distinct from sandstone
    s.roof_gable(-17.7,-6.0,-13.9,-3.8,6.2,9.0,axis='u',over=0.35)  # steep wood-shingle roof
    s.walls(-6.0,1.6,-6.7,13.2,0,6.2,mat='accent')
    s.roof_gable(-6.0,1.6,-6.7,13.2,6.2,9.0,axis='v',over=0.35)
    for hh in (1.1,2.2,3.3,4.4,5.5):  # pale chinking courses between log rows
        s.band(-17.7,-6.0,-13.9,-3.8,hh,hh+0.13,mat='trim',off=0.05)
        s.band(-6.0,1.6,-6.7,13.2,hh,hh+0.13,mat='trim',off=0.05)
    s.walls(1.6,14.9,-13.9,11.3,0,EAVE)
    s.roof_hip(1.6,14.9,-13.9,11.3,EAVE,9.4,3.2,over=0.35)  # composition roof, hewn-sandstone wing
    s.cyl(10.0,8.0,3.1,0,11.0,mat='wall',seg=8)
    s.cone(10.0,8.0,3.55,11.0,13.0,mat='roof',seg=8)
    # Openings/features
    for S in (((14.9,-13.9),(1.6,-13.9)),((-6.0,-13.9),(-17.7,-13.9))):  # south windows only where walls exist (not across the notch)
        row(s,S,(0.22,0.5,0.78),1.05,1.2,3.1)
        row(s,S,(0.22,0.5,0.78),1.05,4.1,5.9)
    s.win(((14.9,-13.9),(1.6,-13.9)),0.5,1.5,0.15,2.9,'door')
    N=((-6.0,13.2),(14.9,13.2))
    row(s,N,(0.15,0.38,0.62,0.85),1.05,1.2,3.1)
    row(s,N,(0.15,0.38,0.62,0.85),1.05,4.1,5.9)
    row(s,((14.9,-13.9),(14.9,11.3)),(0.2,0.45,0.7),1.05,1.2,3.1)
    row(s,((14.9,-13.9),(14.9,11.3)),(0.2,0.45,0.7),1.05,4.1,5.9)
    row(s,((-17.7,-3.8),(-17.7,-13.9)),(0.3,0.7),1.0,1.3,3.0)
    # Materials/refinement + stage-6 judge fixes
    mansard(s,-18.9,-17.3,-10.4,-7.4,0,8.6,0.55,mat='accent')  # tapering fieldstone fireplace chimney, west log wall
    s.box(5.8,14.4,3.8,12.6,3.35,3.62,mat='trim')  # veranda roof around tower
    s.rail(((5.9,12.5),(14.3,12.5)),3.62,4.35,n=13)  # veranda rail
    s.rail(((14.3,12.5),(14.3,3.9)),3.62,4.35,n=13)
    for u,v in ((6.1,4.1),(6.1,12.3),(14.1,4.1),(14.1,12.3),(10.1,12.3),(14.1,8.2)):
        s.column(u,v,0,3.35,0.13)
    for u,v in ((-12,-8.8),(-2,3.0),(6,-6.0)):
        s.chimney(u,v,8.2,9.7,0.85)
    for vv in (10.95,): s.box(8.9,11.1,vv,vv+0.45,9.0,10.8,mat='trim')  # sculptured-portrait panel, enlarged
    s.box(13.0,13.45,7.1,8.9,9.0,10.8,mat='trim')  # portrait panel, east tower face
    s.box(6.55,7.0,7.1,8.9,9.0,10.8,mat='trim')  # portrait panel, west tower face
    for uu,vv in ((7.4,10.4),(12.6,10.4)): s.box(uu-0.45,uu+0.45,vv-0.45,vv+0.45,10.8,11.9,mat='trim')  # gargoyles flanking tower cap, enlarged
    s.box(9.45,10.55,7.45,8.55,12.9,13.6,mat='trim')  # eagle finial block
    s.box(8.3,11.7,7.8,8.2,13.15,13.45,mat='trim')  # eagle wing bar
    for seg in (((-6.0,-13.9),(-17.7,-13.9)),((-17.7,-3.8),(-17.7,-13.9))):  # pale windows on dark log walls
        for tt in (0.25,0.55,0.85): s.win(seg,tt,1.0,1.25,3.05,'rect',mat='trim')
        for tt in (0.25,0.55,0.85): s.win(seg,tt,1.0,4.15,5.85,'rect',mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5 m (two stories over basement), total 13.0 m at tower cap, from photos/form; Overture height 4.09 m rejected as ML underestimate. Inference flagged.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5)
    _p=HERE/"candidate.gltf"; _d=json.loads(_p.read_text())
    for _m in _d["materials"]:  # every material explicit baseColorFactor in evidence colour
        _m["pbrMetallicRoughness"]["baseColorFactor"]={"wall":WALL,"roof":ROOF,"trim":TRIM,"accent":ACCENT}[_m["name"]]
    _p.write_text(json.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
