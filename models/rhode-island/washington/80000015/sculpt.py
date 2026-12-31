#!/usr/bin/env python3
"""Allen-Madison House (80000015), North Kingstown, Washington County, RI.
Evidence: 1801 Federal two-and-a-half-storey timber-frame house, stuccoed stone foundation, clapboard, gable roof, oblong five bays across east entrance front, two rooms deep, brick centre chimney (photo fig.1 east elevation).
Evidence: One-and-a-half-storey gabled ell four bays x two at rear (northwest), shed-roofed gallery/porch along its south side (fig.2 rear from southwest); one-storey columned screened sitting-porch along north end of main house; shed dormer-like projection NW second floor over ell junction; bracketed hood + diamond window at rear SW door.
Evidence: Sparse Federal trim: fascia + modest moldings under eaves/gables, second-floor front/rear windows high with cornice breaking over them, splayed lintels, 6/6 sash (some 12/12, 9/9 north). Pedimented front entrance: fluted Doric pilasters, full entablature/pediment, semicircular fanlight with ribs/festoons/keystone, six-panel door (fig.3).
Match: Chosen candidate 0 (b327c06b) score 32.3 dist 7.7m area 172.3m2, sole candidate: east main block 10.1x12.0m five-bay + northwest ell in L-plan converges with Section 7/figs.1-2. Assumptive (score<34), held, anchor unverified.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="80000015"; NAME="Allen-Madison House"; GERS="b327c06b-57c3-4f28-8193-13ee16044d1b"
ANG=0; EAVE=5.8; TOTAL=9.2
WALL=[0.96, 0.95, 0.92]; ROOF=[0.30, 0.29, 0.27]; ACCENT=[0.20, 0.15, 0.12]; TEXTURE="clapboard"
TRIM=[0.97, 0.96, 0.93, 1]
ANCHOR=(-71.4208449625, 41.618374)
FOOTPRINTS=[
 {'gersId': 'b327c06b-57c3-4f28-8193-13ee16044d1b', 'version': 2, 'outline': [[-71.4207398, 41.6182992], [-71.4207343, 41.6184072], [-71.4208472, 41.6184104], [-71.4208464, 41.6184271], [-71.4209367, 41.6184297], [-71.4209403, 41.6183591], [-71.4208561, 41.6183567], [-71.4208589, 41.6183026], [-71.4207398, 41.6182992]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000000a48a066edda51c04d929d6d24cf44408db38e4fedda51c033ce95f727cf44403e271829efda51c0cec06d1228cf4440eb28bd25efda51c0e5ba849e28cf4440ea0b7ca0f0da51c0033054b428cf4440618495aff0da51c08dd7176426cf44409d746c4eefda51c099e1f54f26cf4440c1ee2a5aefda51c01104238a24cf44400a48a066edda51c04d929d6d24cf4440",-71.4208449625,41.618374)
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
    # stage-5 fix round (judge): five equal bays both storeys, upper
    # windows high with cornice breaking over them, pedimented
    # entrance with Doric pilasters/entablature/fanlight, ell roof
    # separated, legible north sitting-porch + ell gallery, white
    # clapboard, plain stuccoed foundation. Match stays assumptive.
    pw(s,-1.0,9.1,-8.1,3.9,0,5.8); pg(s,-1.0,9.1,-8.1,3.9,5.8,8.8,axis="v")
    pw(s,-7.8,-0.1,-1.8,6.0,0,3.2); pg(s,-7.8,-0.1,-1.8,6.0,3.2,5.6,axis="u")
    s.band(-7.8,-0.1,-1.8,6.0,2.92,3.22,mat="trim",off=0.09)
    s.chimney(4.0,-2.1,6.4,9.2,w=1.7,mat="accent")  # stage-7 larger stack
    s.box(3.08,4.92,-3.02,-1.18,9.06,9.24,mat="accent")  # solid cap
    # north columned sitting-porch
    # stage-7: north sitting-porch as a full columned volume (2.0 m
    # deep, fat columns, beam, screened lower panels), not a sliver.
    pbox(s,1.9,8.1,3.9,5.9,0,0.35,mat="trim")
    pshed(s,1.8,8.2,3.9,6.05,3.62,3.18,along="v")
    pbox(s,1.9,8.1,5.55,5.85,2.92,3.2,mat="trim")  # porch beam
    for x in (2.25,3.7,5.15,6.6,7.85): s.column(x,5.7,0.35,2.98,r=0.15)
    pbox(s,2.0,8.0,5.62,5.78,0.35,1.3,mat="wall")   # screened parapet panels
    s.rail(((2.1,5.72),(7.9,5.72)),1.3,1.42,n=14)
    # ell south gallery porch
    # stage-7: ell south gallery likewise deepened/columned/beamed.
    pbox(s,-7.7,-0.3,-3.65,-1.8,0,0.3,mat="trim")
    pshed(s,-7.8,-0.2,-3.8,-1.8,2.52,3.02,along="v")
    pbox(s,-7.7,-0.3,-3.62,-3.34,2.28,2.54,mat="trim")
    for x in (-7.35,-5.5,-3.65,-1.8): s.column(x,-3.48,0.3,2.34,r=0.14)
    s.rail(((-7.55,-3.52),(-0.45,-3.52)),0.3,1.18,n=12)
    pw(s,-2.2,-0.6,4.6,6.0,3.9,5.3,sides="EWN")  # NW shed-dormer projection
    pshed(s,-2.2,-0.6,4.6,6.0,5.55,5.3,along="v")
    s.win(((-1.7,6.0),(-0.7,6.0)),0.5,0.7,4.15,5.1)
    s.win(((9.1,-2.9),(9.1,-1.3)),0.5,1.15,0.15,2.65,"door")
    for y in (-6.9,-4.6,0.4,2.7):  # stage-7 wider proud sash
        s.win(((9.1,y-0.85),(9.1,y+0.85)),0.5,1.14,0.95,2.8)
        s.win(((9.1,y-0.85),(9.1,y+0.85)),0.5,1.14,4.0,5.75)
        s.box(9.1,9.24,y-0.57,y+0.57,0.95,2.8,mat="accent")
        s.box(9.1,9.24,y-0.57,y+0.57,4.0,5.75,mat="accent")
        s.box(9.24,9.3,y-0.57,y+0.57,1.8,1.95,mat="trim")
        s.box(9.24,9.3,y-0.57,y+0.57,4.8,4.95,mat="trim")
    s.win(((9.1,-2.9),(9.1,-1.3)),0.5,1.14,4.0,5.75)
    s.box(9.1,9.24,-2.67,-1.53,4.0,5.75,mat="accent")
    for x in (1.5,4.0,6.5):
        s.win(((x-0.8,-8.1),(x+0.8,-8.1)),0.5,0.95,0.95,2.8)
        s.win(((x-0.8,-8.1),(x+0.8,-8.1)),0.5,0.95,4.0,5.75)
    for x in (3.2,6.8): s.win(((x-0.8,3.9),(x+0.8,3.9)),0.5,0.95,0.95,2.8)
    for x in (-6.6,-4.6,-2.6): s.win(((x-0.75,-1.8),(x+0.75,-1.8)),0.5,0.9,0.85,2.5)
    for y in (0.4,3.4): s.win(((-7.8,y+0.75),(-7.8,y-0.75)),0.5,0.9,0.85,2.5)
    s.win(((-1.0,-7.3),(-1.0,-6.3)),0.5,0.65,0.15,2.4,"door")
    s.band(-1.0,9.1,-8.1,3.9,0,0.55,mat="trim",off=0.09)  # plain stucco foundation
    s.band(-1.0,9.1,-8.1,3.9,5.5,5.82,mat="trim",off=0.09)
    s.band(-7.8,-0.1,-1.8,6.0,0,0.45,mat="trim",off=0.08)
    # pedimented entrance: pilasters, entablature, fanlight disc
    # stage-7: full pedimented entrance (3.5 m wide, apex 4.65) with
    # fluted Doric pilasters on plinths, full entablature, and a large
    # semicircular fanlight with ribs + keystone (fig.3), not a hood.
    for v in (-3.45,-0.75):
        s.box(9.1,9.58,v-0.22,v+0.22,0.32,3.35,mat="trim")
        s.box(9.08,9.62,v-0.3,v+0.3,0,0.34,mat="trim")       # plinth
        s.box(9.58,9.64,v-0.06,v+0.06,0.4,3.28,mat="accent") # flute shadow
    s.box(9.08,9.62,-3.85,-0.35,3.32,3.68,mat="trim")
    s.B.g.triangle("trim",P(s.T(9.62,-3.85),3.68),P(s.T(9.62,-0.35),3.68),P(s.T(9.62,-2.1),4.8))
    s.B.g.triangle("trim",P(s.T(9.1,-3.85),3.68),P(s.T(9.62,-3.85),3.68),P(s.T(9.1,-2.1),4.8))
    s.B.g.triangle("trim",P(s.T(9.62,-0.35),3.68),P(s.T(9.1,-0.35),3.68),P(s.T(9.1,-2.1),4.8))
    s.box(9.56,9.68,-3.85,-0.35,3.6,3.74,mat="trim")
    s.B.g.triangle("accent",P(s.T(9.66,-3.5),3.8),P(s.T(9.66,-0.7),3.8),P(s.T(9.66,-2.1),4.6))  # tympanum shadow line
    s.win(((9.1,-2.9),(9.1,-1.3)),0.5,1.42,2.3,3.7,"disc")
    s.box(9.42,9.56,-2.78,-1.42,2.62,3.3,mat="accent")  # fanlight field, proud
    for v in (-2.62,-2.36,-2.1,-1.84,-1.58):              # fanlight ribs
        s.box(9.56,9.63,v-0.045,v+0.045,2.66,3.42,mat="trim")
    s.box(9.56,9.66,-2.24,-1.96,3.36,3.7,mat="trim")     # keystone
    s.steps(((9.1,-2.9),(9.1,-1.3)),0.5,w=1.9,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/total 9.2m from documented storeys/form and nomination photos; Overture height 4.731339454650879.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: near-white wall texture + explicit wall/trim colours so
    # documented white/shingle/contrasting colours read in renders too.
    r=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,r)
if __name__=="__main__":
    main()
