#!/usr/bin/env python3
"""Casper Fire Department Station No. 1, 302 S. David St., Casper (93001187).
1921 Late Gothic Revival, Garbutt/Weidner/Sweeney. Evidence: NPS nomination
Section 7 + Photos (shared Wyoming NPS cache, photos 1/3 viewed: east front,
SE view). Documented 42x80 ft two-story rectangle, sloped flat tar/gravel
roof, red/dark face brick facade, lighter common brick sides, buff terra
cotta ornamenting three segmental-arch garage doors, triple upper windows,
frieze lettered 'Casper Fire Department Station 1', crenelated parapet with
1921 shield, stepped south parapet, modern roof siren. Original one-story
municipal garage to the north is no longer extant (furniture store there).
Match: Overture named footprint d52c8e8e (v1, 'Casper Fire Department
Station Number 1'); main strip 25.8x12.3 m ~= documented 80x42 ft, plus a
north tab (annex, height undocumented, modelled low). The point-in
candidate 891ef7ab (1580 m2) is the large modern block south/west, rejected.
footprintProblem (single, for index): too-big. Anchor = footprint ring
vertex-mean, never NRHP point. No arguments; writes candidate.gltf ==
rounds/stage-5.gltf. Manual, no generator, no Overpass, no photo textures.
Stage 5 (judge fix, 3.20 HELD): north annex tab REMOVED (undocumented;
Section 7 original north municipal garage non-extant -- documented
42x80 ft rectangle only, source outline still too-big); garage doors
rebuilt layered (buff arch surround/pilasters, white leaf, 6x2 dark
glazing, panel grooves, grey granite bases; same at rear); wall split
red face brick east / lighter common brick sides+rear; buff surrounds
on triple windows; denser crenellations; incised frieze/shield ticks
(still unlettered); siren rebuilt as lattice mast with twin horn
frustums. Extra materials (common-brick, door-white, granite) are
split from wall/trim/roof primitives by position in _finish() below,
deterministically, after write_model."""
FOOTPRINTS=[
 {'gersId': 'd52c8e8e-cba4-44bd-b363-218e2338b24a', 'version': 1, 'outline': [[-106.3268487, 42.8477977], [-106.3268485, 42.8478453], [-106.3269505, 42.8478456], [-106.3269508, 42.8478056], [-106.3271017, 42.847806], [-106.3271024, 42.8476867], [-106.3267864, 42.8476857], [-106.3267857, 42.8477975], [-106.3268487, 42.8477977]]},
]
import base64, json, math, struct, sys, shutil
from pathlib import Path
REF="93001187"; NAME="Casper Fire Department Station No. 1"
GERS="d52c8e8e-cba4-44bd-b363-218e2338b24a"
ANG=0; EAVE=8.3; TOTAL=9.3
WALL=[0.48,0.22,0.16,1]; ROOF=[0.25,0.23,0.21,1]; ACCENT=[0.16,0.18,0.20,1]; TEXTURE="brick"
ANCHOR=(-106.3269218,42.8477838)
WKB="010300000001000000090000005e4fcf16eb945ac0e08f91a2846c4540c98ff815eb945ac09ec8dd31866c45404b3acac1ec945ac05c076234866c4540ab590cc3ec945ac0ceaed6e4846c4540d3fdf73bef945ac021ad31e8846c45405c9ce73eef945ac088e06eff806c4540c4318111ea945ac0b8640bf7806c45403b93910eea945ac0b610e4a0846c45405e4fcf16eb945ac0e08f91a2846c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local frame u east / v north about anchor. Main block from outline strip:
# facade east x=11.1, rear west x=-14.7, south y=-10.8, north y=1.5.
X0,X1,Y0,Y1=-14.7,11.1,-10.8,1.5
assert abs((Y1-Y0)-12.3)<0.2 and abs((X1-X0)-25.8)<0.2  # ~42x80 ft documented

def build(stage=5):
    fix=stage>=5
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: two-story main block, sloped flat roof, parapets,
    # low north annex tab from outline (undocumented height).
    s.walls(X0,X1,Y0,Y1,0,EAVE,mat="wall")
    s.roof_shed_u(X0,X1,Y0,Y1,7.9,8.35,over=0.05)          # sloped flat roof
    s.seg((X1,Y0),(X1,Y1),EAVE,TOTAL,"wall")               # east parapet
    s.seg((X1,Y0),(X0,Y0),EAVE,8.9,"wall")                 # stepped south parapet (low run)
    s.seg((X1-6,Y0),(X1,Y0),8.9,TOTAL,"wall")
    if not fix:  # stage<=3 only: north annex tab (removed stage 5, undocumented)
        s.walls(-2.4,6.0,Y1,6.8,0,3.6,mat="wall",sides="NEW")
        s.box(-2.5,6.1,Y1,6.9,3.6,3.8,"roof")
    if stage<2: return s
    # Stage 2 openings/features. East facade (photo 1): three segmental-arch
    # garage doors (white, glazed band), three triple upper windows.
    east=((X1,Y0),(X1,Y1))
    for t in (0.19,0.5,0.81):
        s.win(east,t,3.1,0.12,3.95,"arch",mat="trim")      # buff arch surround/tympanum
        if fix:
            cy=Y0+t*(Y1-Y0)
            for dy in (-1.72,1.72):  # buff pilasters, proud of leaf
                s.box(X1+0.05,X1+0.38,cy+dy-0.24,cy+dy+0.24,0.12,4.05,"trim")
            s.box(X1+0.21,X1+0.27,cy-1.42,cy+1.42,0.12,3.30,"trim")  # white leaf (_finish)
            for r,(h0,h1) in enumerate(((1.55,2.02),(2.14,2.61))):  # 6x2 glazing (photo 1)
                for i in range(6):
                    gy=cy-1.25+i*0.5
                    s.box(X1+0.27,X1+0.32,gy-0.19,gy+0.19,h0,h1,"accent")
            for h in (0.85,1.42,2.78):  # panel grooves
                s.box(X1+0.27,X1+0.30,cy-1.42,cy+1.42,h,h+0.05,"accent")
            s.box(X1+0.27,X1+0.30,cy-0.03,cy+0.03,0.12,3.30,"accent")  # centre seam
            # buff surround + sill behind triple window group
            s.box(X1+0.02,X1+0.14,cy-1.62,cy+1.62,5.02,7.48,"trim")
            s.box(X1+0.02,X1+0.30,cy-1.70,cy+1.70,4.92,5.08,"trim")
        for dt in (-0.062,0,0.062):
            s.win(east,t+dt,0.72,5.15,7.35,"rect")         # triple unit, 6/6
    # South side (Section 7 + photo 3): door, three paired upper windows,
    # one smaller upper window toward rear.
    south=((X1,Y0),(X0,Y0))
    s.win(south,0.10,1.0,0.12,2.5,"door")
    for t in (0.28,0.52,0.74):
        for dt in (-0.028,0.028): s.win(south,t+dt,0.78,5.3,7.3,"rect")
    s.win(south,0.92,0.7,5.6,7.1,"rect")
    # Rear west (Section 7): added garage door, three 9/9 windows beside it,
    # large industrial upper window + two double-hung.
    west=((X0,Y1),(X0,Y0))
    s.win(west,0.24,3.0,0.12,3.6,"arch",mat="trim")
    if fix:
        cy=Y1-0.24*(Y1-Y0)
        for dy in (-1.65,1.65):
            s.box(X0-0.38,X0-0.05,cy+dy-0.24,cy+dy+0.24,0.12,3.7,"trim")
        s.box(X0-0.27,X0-0.21,cy-1.35,cy+1.35,0.12,3.05,"trim")  # white leaf (_finish)
        for h0,h1 in ((1.45,1.9),(2.02,2.47)):
            for i in range(6):
                gy=cy-1.18+i*0.47
                s.box(X0-0.32,X0-0.27,gy-0.17,gy+0.17,h0,h1,"accent")
        for h in (0.8,1.32,2.62):
            s.box(X0-0.30,X0-0.27,cy-1.35,cy+1.35,h,h+0.05,"accent")
    for t in (0.52,0.68,0.84): s.win(west,t,0.95,1.2,3.4,"rect")
    s.win(west,0.42,3.4,5.0,7.6,"rect")
    for t in (0.72,0.88): s.win(west,t,0.9,5.2,7.4,"rect")
    # North side of main block west of annex: plain common brick, two windows.
    north=((X0,Y1),(-2.4,Y1))
    for t in (0.3,0.65): s.win(north,t,0.9,5.2,7.3,"rect")
    # Modern roof siren (photo 1/3, text): lattice mast + twin horns.
    if not fix:
        for dx,dy in ((-0.5,-0.5),(0.5,-0.5),(-0.5,0.5),(0.5,0.5)):
            s.column(2.0+dx*0.6,-4.6+dy*0.6,8.2,10.6,r=0.05,mat="accent")
        s.box(1.55,2.45,-5.05,-4.15,10.55,10.75,"accent")
        s.box(0.95,1.75,-5.0,-4.2,10.75,11.45,"accent")
        s.box(2.25,3.05,-5.0,-4.2,10.75,11.45,"accent")
        s.cyl(2.0,-4.6,0.05,10.7,12.3,mat="accent",seg=6)
    else:
        # Converging lattice legs (thin quads) + cross braces, photo 1 scale.
        def leg(x0,y0,x1,y1,h0=8.2,h1=10.55,w=0.045):
            s.B.g.quad("accent",[x0-w,h0,-y0],[x0+w,h0,-y0],[x1+w,h1,-y1],[x1-w,h1,-y1])
            s.B.g.quad("accent",[x0,h0,-(y0-w)],[x0,h0,-(y0+w)],[x1,h1,-(y1+w)],[x1,h1,-(y1-w)])
        for dx,dy in ((-0.85,-0.85),(0.85,-0.85),(-0.85,0.85),(0.85,0.85)):
            leg(2.0+dx,-4.6+dy,2.0+dx*0.35,-4.6+dy*0.35)
        for h in (8.9,9.6,10.25):  # brace rings, shrinking with taper
            r=0.85-(h-8.2)*(0.55/2.35)
            s.box(2.0-r,2.0+r,-4.6-r-0.03,-4.6-r+0.03,h,h+0.06,"accent")
            s.box(2.0-r,2.0+r,-4.6+r-0.03,-4.6+r+0.03,h,h+0.06,"accent")
            s.box(2.0-r-0.03,2.0-r+0.03,-4.6-r,-4.6+r,h,h+0.06,"accent")
            s.box(2.0+r-0.03,2.0+r+0.03,-4.6-r,-4.6+r,h,h+0.06,"accent")
        s.box(1.62,2.38,-4.98,-4.22,10.55,10.72,"accent")  # platform
        for sgn in (-1,1):  # twin horn frustums flaring east/west (photo 1)
            xa,xb=2.0+sgn*0.18,2.0+sgn*1.05
            ca=[(xa,10.85,4.78),(xa,10.85,4.42),(xa,11.25,4.42),(xa,11.25,4.78)]  # z=-north
            cb=[(xb,10.68,5.08),(xb,10.68,4.12),(xb,11.48,4.12),(xb,11.48,5.08)]
            for i in range(4):
                s.B.g.quad("accent",list(ca[i]),list(ca[(i+1)%4]),list(cb[(i+1)%4]),list(cb[i]))
        s.cyl(2.0,-4.6,0.04,10.7,12.4,mat="accent",seg=6)  # antenna mast
    if stage<3: return s
    # Stage 3 materials/refinement: buff terra-cotta (trim) frieze + cornices,
    # crenellations, 1921 shield, granite door bases, foundation band.
    s.seg((X1+0.04,Y0),(X1+0.04,Y1),4.15,4.75,"trim",off=0.05)   # lettered frieze band (unlettered)
    s.seg((X1+0.04,Y0),(X1+0.04,Y1),4.75,4.95,"trim",off=0.09)   # secondary cornice
    s.seg((X1+0.04,Y0),(X1+0.04,Y1),7.85,8.08,"trim",off=0.09)   # cornice below parapet
    s.seg((X1+0.04,Y0),(X1+0.04,Y1),TOTAL-0.16,TOTAL,"trim",off=0.07)  # terra-cotta coping
    nmer=11 if fix else 7
    for i in range(nmer):                                         # crenellations
        y=Y0+0.62+i*(Y1-Y0-1.24)/(nmer-1)
        if abs(y-(Y0+Y1)/2)<1.05: continue                        # shield bay
        hw=0.31 if fix else 0.42
        s.box(X1-0.05,X1+0.22,y-hw,y+hw,TOTAL,TOTAL+0.42,"wall")
        s.box(X1-0.08,X1+0.25,y-hw-0.03,y+hw+0.03,TOTAL+0.42,TOTAL+0.54,"trim")
    s.box(X1-0.02,X1+0.26,(Y0+Y1)/2-0.62,(Y0+Y1)/2+0.62,TOTAL-0.55,TOTAL+0.62,"trim")  # 1921 shield panel
    for t in (0.19,0.5,0.81):                                     # granite bases at door piers
        y=Y0+t*(Y1-Y0)
        for dy in (-1.85,1.85):
            s.box(X1-0.02,X1+0.42,y+dy-0.34,y+dy+0.34,0,0.78,"roof" if fix else "accent")
    s.band(X0,X1,Y0,Y1,0,0.4,mat="roof" if fix else "accent",off=0.05)  # foundation (granite split)
    if stage<5: return s
    # Stage 5 incised (unlettered) frieze/shield tick rhythm.
    y=Y0+0.55
    while y<Y1-0.4:
        if abs(y-(Y0+Y1)/2)>0.25:
            s.box(X1+0.10,X1+0.16,y,y+0.13,4.30,4.60,"accent")
        y+=0.42
    for i in range(4):  # '1921' shield ticks
        yy=(Y0+Y1)/2-0.42+i*0.28
        s.box(X1+0.26,X1+0.32,yy,yy+0.15,TOTAL-0.28,TOTAL+0.28,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from photo proportions (42 ft facade); documented plan 42x80 ft (Section 7).")

def _finish(path):
    """Stage-5 material splits by triangle centroid (glTF x=east,y=h,z=-north):
    wall off the east facade -> lighter common brick; trim door-leaf/arch-panel
    planes -> white; low roof-material -> grey granite; trim -> buff terra cotta."""
    d=json.loads(Path(path).read_text())
    buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
    def acc_data(ai):
        a=d["accessors"][ai]; v=d["bufferViews"][a["bufferView"]]
        fmt={5126:"f",5123:"H",5125:"I"}[a["componentType"]]
        n=a["count"]*{"SCALAR":1,"VEC2":2,"VEC3":3}[a["type"]]
        return list(struct.unpack_from(f"<{n}{fmt}",buf,v.get("byteOffset",0)))
    def add_indices(idxs):
        while len(buf)%4: buf.append(0)
        off=len(buf); buf.extend(struct.pack(f"<{len(idxs)}I",*idxs))
        d["bufferViews"].append({"buffer":0,"byteOffset":off,"byteLength":len(idxs)*4,"target":34963})
        d["accessors"].append({"bufferView":len(d["bufferViews"])-1,"componentType":5125,
                               "count":len(idxs),"type":"SCALAR"})
        return len(d["accessors"])-1
    splits=[("wall","common-brick",[0.62,0.38,0.28,1],lambda x,y,z: x<X1-0.15),
            ("wall","face-brick",[0.48,0.22,0.16,1],lambda x,y,z: x>=X1-0.15),
            ("trim","door-white",[0.94,0.93,0.90,1],
             lambda x,y,z: y<3.4 and (X1+0.20<x<X1+0.28 or X0-0.28<x<X0-0.20)),
            ("roof","granite",[0.45,0.46,0.48,1],lambda x,y,z: y<0.85)]
    names={m["name"]:i for i,m in enumerate(d["materials"])}
    for src,new,color,pred in splits:
        d["materials"].append({"name":new,"doubleSided":True,"pbrMetallicRoughness":
            {"baseColorFactor":color,"roughnessFactor":0.9,"metallicFactor":0}})
        new_i=len(d["materials"])-1
        for prim in list(d["meshes"][0]["primitives"]):
            if prim["material"]!=names[src]: continue
            pos=acc_data(prim["attributes"]["POSITION"]); idx=acc_data(prim["indices"])
            keep=[]; move=[]
            for i in range(0,len(idx),3):
                tri=idx[i:i+3]
                cx=sum(pos[t*3] for t in tri)/3; cy=sum(pos[t*3+1] for t in tri)/3
                cz=sum(pos[t*3+2] for t in tri)/3
                (move if pred(cx,cy,cz) else keep).extend(tri)
            if not move: continue
            if not keep:
                prim["material"]=new_i; continue
            prim["indices"]=add_indices(keep)
            np=dict(prim); np["indices"]=add_indices(move); np["material"]=new_i
            d["meshes"][0]["primitives"].append(np)
    for m in d["materials"]:
        if m["name"]=="trim":
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.82,0.70,0.50,1]
    d["buffers"][0]["byteLength"]=len(buf)
    d["buffers"][0]["uri"]="data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()
    Path(path).write_text(json.dumps(d,separators=(",",":")))

if __name__=="__main__":
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"stage":5,"status":"held-stage5-fix","footprintProblem":"too-big",
                "heldReason":"source outline too-big (north tab) but annex mass removed stage 5; documented 42x80 ft block only; anchor ring vertex-mean unverified"}))
    _finish(HERE/"candidate.gltf")
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
