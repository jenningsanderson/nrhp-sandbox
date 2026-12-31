#!/usr/bin/env python3
"""Joseph Jeffrey House (78000017), Charlestown, Washington County, RI.
Evidence: Early-18th-c. one-and-a-half-storey gambrel-roof centre-chimney frame house 28x40 ft, joined at northeast to smaller one-storey gable-roof ell; fieldstone foundation east, granite sills west (photo 1 from southeast).
Evidence: Weathered natural wood shingle walls/roof except clapboarded west wall; five-bay facade, central entrance with small transom, 6/9 sash; west wall 6/6 under splayed lintels.
Evidence: Shed dormers with casements added this century: three on facade, one north. Modern triple window in east attic, quadruple (one blind) centred north; ell irregular fenestration.
Match: Chosen candidate 0 (dc5d39b4) score 39.4 dist 0.6m area 132.5m2: L-plan south main block 12.2x8.3m (=40x28ft documented) + northeast ell, exact convergence. Rejected 18.6/80.6m2 neighbours 32-33m east (carriage house/outbuilding scale).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="78000017"; NAME="Joseph Jeffrey House"; GERS="dc5d39b4-c0bc-41b5-8396-0cb28eb4199b"
ANG=0; EAVE=2.9; TOTAL=7.3
WALL=[0.42, 0.36, 0.29]; ROOF=[0.34, 0.29, 0.24]; ACCENT=[0.15, 0.13, 0.11]; TEXTURE="shingle"
TRIM=[0.80, 0.74, 0.64, 1]
ANCHOR=(-71.6645305, 41.42994491666667)
FOOTPRINTS=[
 {'gersId': 'dc5d39b4-c0bc-41b5-8396-0cb28eb4199b', 'version': 2, 'outline': [[-71.6646089, 41.4299474], [-71.6646079, 41.4298726], [-71.6644624, 41.4298737], [-71.6644642, 41.4300141], [-71.6645202, 41.4300137], [-71.6645194, 41.429948], [-71.6646089, 41.4299474]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000005b88c4f388ea51c00800338408b7444072ca92ef88ea51c02739bb1006b74440fd5a4d8d86ea51c08c74f51906b744403817da9486ea51c0d128b8b30ab7444002a2bb7f87ea51c07e2a5db00ab74440afa3607c87ea51c0857d3b8908b744405b88c4f388ea51c00800338408b74440",-71.6645305,41.42994491666667)
T,_th=uv_transform(ANG)

def pw(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW",off=0.0):
    # Stage-5: panelized wall quads (<=1.6 m) so centroid-sorted renders
    # do not let one large wall triangle occlude openings/features.
    def seg(p,q):
        n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.6)); m=max(1,math.ceil(abs(h1-h0)/1.8))
        for i in range(n):
            a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
            for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat,off)
    if "N" in sides: seg((u0,v1),(u1,v1))
    if "S" in sides: seg((u1,v0),(u0,v0))
    if "E" in sides: seg((u1,v0),(u1,v1))
    if "W" in sides: seg((u0,v1),(u0,v0))
def pg(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.3,mat="roof",gable="wall"):
    # Panelized gable roof + subdivided gable triangles (same reason).
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0-over+(u1-u0+2*over)*i/n; b=u0-over+(u1-u0+2*over)*(i+1)/n
            s.B.roof_quad(mat,(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad(mat,(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            m=max(2,math.ceil((v1-v0)/1.4))
            for i in range(m):
                va=v0+(v1-v0)*i/m; vb=v0+(v1-v0)*(i+1)/m
                ha=ridge-(ridge-eave)*abs(va-vm)/((v1-v0)/2); hb=ridge-(ridge-eave)*abs(vb-vm)/((v1-v0)/2)
                s.B.g.triangle(gable,P(s.T(u,va),eave),P(s.T(u,vb),eave),P(s.T(u,vb),hb))
                s.B.g.triangle(gable,P(s.T(u,va),eave),P(s.T(u,vb),hb),P(s.T(u,va),ha))
    else:
        um=(u0+u1)/2; n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0-over+(v1-v0+2*over)*i/n; b=v0-over+(v1-v0+2*over)*(i+1)/n
            s.B.roof_quad(mat,(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad(mat,(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            m=max(2,math.ceil((u1-u0)/1.4))
            for i in range(m):
                ua=u0+(u1-u0)*i/m; ub=u0+(u1-u0)*(i+1)/m
                ha=ridge-(ridge-eave)*abs(ua-um)/((u1-u0)/2); hb=ridge-(ridge-eave)*abs(ub-um)/((u1-u0)/2)
                s.B.g.triangle(gable,P(s.T(ua,v),eave),P(s.T(ub,v),eave),P(s.T(ub,v),hb))
                s.B.g.triangle(gable,P(s.T(ua,v),eave),P(s.T(ub,v),hb),P(s.T(ua,v),ha))
def pshed(s,u0,u1,v0,v1,ha,hb,along="v",over=0.25,mat="roof"):
    # Panelized shed roof; along="v": height ha at v0 -> hb at v1;
    # along="u": height ha at u0 -> hb at u1.
    if along=="v":
        n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            aa=a-over if i==0 else a; bb=b+over if i==n-1 else b
            s.B.roof_quad(mat,(s.T(aa,v0-over),ha),(s.T(bb,v0-over),ha),(s.T(bb,v1+over),hb),(s.T(aa,v1+over),hb))
    else:
        n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            aa=a-over if i==0 else a; bb=b+over if i==n-1 else b
            s.B.roof_quad(mat,(s.T(u0-over,bb),ha),(s.T(u0-over,aa),ha),(s.T(u1+over,aa),hb),(s.T(u1+over,bb),hb))
def pbox(s,u0,u1,v0,v1,h0,h1,mat="trim"):
    n=max(1,math.ceil(max(u1-u0,v1-v0)/1.8))
    for i in range(n):
        if (u1-u0)>=(v1-v0): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h0,h1,mat=mat)
        else: s.box(u0,u1,v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n,h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix round (judge): clear gambrel break (steep lower /
    # shallow upper slope), five equal bays, three facade + one north
    # shed dormers with casements, weathered shingle, pale clapboard
    # west wall only, shutters, lower ell.
    pw(s,-6.5,5.6,-8.0,0.3,0,2.9)
    prof=[(-8.0,2.9),(-6.2,5.3),(-3.85,6.7),(-1.5,5.3),(0.3,2.9)]
    for (y0,h0),(y1,h1) in zip(prof,prof[1:]):
        n=8
        for i in range(n):
            a=-6.8+12.7*i/n; b=-6.8+12.7*(i+1)/n
            s.B.roof_quad("roof",(s.T(a,y0-0.25 if y0==-8.0 else y0),h0),(s.T(b,y0-0.25 if y0==-8.0 else y0),h0),(s.T(b,y1+0.25 if y1==0.3 else y1),h1),(s.T(a,y1+0.25 if y1==0.3 else y1),h1))
    for x in (-6.5,5.6):  # subdivided gambrel gable ends
        for (y0,h0),(y1,h1) in zip(prof,prof[1:]):
            s.B.g.triangle("wall",P(s.T(x,y0),2.9),P(s.T(x,y1),2.9),P(s.T(x,y1),h1))
            s.B.g.triangle("wall",P(s.T(x,y0),2.9),P(s.T(x,y1),h1),P(s.T(x,y0),h0))
    pw(s,-6.5,5.6,-8.0,0.3,0,2.9,mat="trim",sides="W",off=0.03)  # clapboard west
    pw(s,0.9,5.5,0.3,7.6,0,2.5); pg(s,0.9,5.5,0.3,7.6,2.5,4.2,axis="v")
    s.chimney(-0.45,-3.85,5.6,7.3,w=1.15,mat="accent")
    # five equal bays: central door+transom, two 6/9 windows each side
    s.win(((-1.45,-8.0),(0.55,-8.0)),0.5,1.1,0.15,2.5,"door")
    for x in (-5.0,-2.8,1.9,4.3):
        s.win(((x-0.8,-8.0),(x+0.8,-8.0)),0.5,0.95,0.9,2.6)
        for dx in (-0.88,0.56): s.box(x+dx,x+dx+0.32,-8.15,-8.0,0.9,2.6,mat="accent")
    for x in (-5.0,-2.8,1.9): s.win(((x-0.8,0.3),(x+0.8,0.3)),0.5,0.95,0.9,2.6)
    for y in (-6.0,-2.0):
        s.win(((-6.5,y+0.8),(-6.5,y-0.8)),0.5,0.9,0.9,2.55)
        s.win(((5.6,y-0.8),(5.6,y+0.8)),0.5,0.9,0.9,2.55)
    for v in (-4.85,-3.85,-2.85):  # east attic triple window
        s.win(((5.6,v-0.35),(5.6,v+0.35)),0.5,0.55,3.7,5.0)
    # three facade shed dormers + one north, casement divisions
    for x in (-4.2,-0.45,3.3):
        pw(s,x-0.55,x+0.55,-7.55,-6.1,3.55,4.85,sides="EWS")
        pshed(s,x-0.55,x+0.55,-7.55,-6.1,4.85,5.3,along="v")
        s.win(((x-0.5,-7.55),(x+0.5,-7.55)),0.5,0.75,3.8,4.65)
        s.box(x-0.04,x+0.04,-7.68,-7.58,3.8,4.65,mat="trim")
        s.box(x-0.38,x+0.38,-7.68,-7.58,4.18,4.27,mat="trim")
    pw(s,-1.0,0.1,-1.6,-0.15,3.55,4.85,sides="EWN")
    pshed(s,-1.0,0.1,-1.6,-0.15,5.3,4.85,along="v")
    s.win(((-0.95,-0.15),(0.05,-0.15)),0.5,0.75,3.8,4.65)
    s.box(-0.49,-0.41,-0.28,-0.18,3.8,4.65,mat="trim")
    for y in (2.2,5.2): s.win(((5.5,y-0.75),(5.5,y+0.75)),0.5,0.9,0.85,2.4)
    s.win(((2.4,7.6),(4.0,7.6)),0.5,1.0,0.15,2.35,"door")
    s.win(((1.2,7.6),(2.2,7.6)),0.5,0.8,0.9,2.3)
    s.band(-6.5,5.6,-8.0,0.3,0,0.5,mat="roof",off=0.09)
    s.band(0.9,5.5,0.3,7.6,0,0.45,mat="roof",off=0.09)
    s.band(-6.5,5.6,-8.0,0.3,2.68,2.92,mat="trim",off=0.07)
    s.steps(((-1.45,-8.0),(0.55,-8.0)),0.5,w=1.7,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9m/total 7.3m from documented storeys/form and nomination photos; Overture height 5.030325412750244.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: near-white wall texture + explicit wall/trim colours so
    # documented white/shingle/contrasting colours read in renders too.
    r=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,r)
if __name__=="__main__":
    main()
