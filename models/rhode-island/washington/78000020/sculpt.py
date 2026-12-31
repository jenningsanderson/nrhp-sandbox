#!/usr/bin/env python3
"""Simon Lillibridge Farm (78000020), Exeter, Washington County, RI.
Evidence: Farmstead: modest story-and-a-half centre-chimney frame house with two ells, plus shed/outhouse/barn/wagon shed and cemetery (photo 1 house from southeast). House faces east, set back from Summit Rd.
Evidence: Original house slightly irregular five-bay facade, prominent stone chimney rising well forward of roof ridge; small almost-square gable ell on rear (west, early-19th c.); longer three-bay north ell set back slightly from facade plane (c.1840); enclosed porch behind north ell (1977).
Evidence: Long low clapboarded shed behind rear ell almost touching it (connected-architecture appearance), partitioned, ice-house section west; barn about 150ft north, two-storey gable frame/granite — separate building. Front windows enlarged, sash replaced.
Match: Chosen candidate 1 (d232d9c9) score 30.0 polygon-overlap 1.00 dist 46.0m from parcel centroid area 210.0m2: connected east main block + north ell + rear ell + west shed plan converges with Section 7/photo 1. Candidate 3 (92.2m2, north) is barn-scale separate footprint, not modelled; small candidates are outbuildings. Mapillary 300m: 0 panoramas, none used.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 97.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="78000020"; NAME="Simon Lillibridge Farm"; GERS="d232d9c9-ee26-4e9f-ad19-b966e1262c68"
ANG=97.0; EAVE=3.2; TOTAL=7.3
WALL=[0.96, 0.95, 0.91]; ROOF=[0.32, 0.30, 0.28]; ACCENT=[0.44, 0.40, 0.35]; TEXTURE="clapboard"  # stage-7: paler stone/weathered tone
TRIM=[0.97, 0.96, 0.93, 1]
ANCHOR=(-71.71183283636364, 41.57144277272727)
FOOTPRINTS=[
 {'gersId': 'd232d9c9-ee26-4e9f-ad19-b966e1262c68', 'version': 4, 'outline': [[-71.7118182, 41.5714521], [-71.7118639, 41.571448], [-71.7118655, 41.5714576], [-71.7119203, 41.5714526], [-71.7119198, 41.5714498], [-71.711977, 41.5714446], [-71.7119709, 41.5714068], [-71.7119137, 41.571412], [-71.711911, 41.5713956], [-71.7118562, 41.5714006], [-71.7118573, 41.571407], [-71.7118116, 41.5714112], [-71.7118026, 41.5713558], [-71.7116931, 41.5713657], [-71.7117098, 41.5714684], [-71.7117132, 41.5714681], [-71.7117219, 41.5715219], [-71.7117786, 41.5715167], [-71.7117753, 41.5714961], [-71.7118143, 41.5714925], [-71.7118089, 41.5714594], [-71.7118193, 41.5714585], [-71.7118182, 41.5714521]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000017000000a56cec6d8eed51c0825da85725c94440fe6c9a2d8fed51c0abae433525c94440a56950348fed51c07c86cb8525c94440f276291a90ed51c06a1bda5b25c94440fe97101890ed51c023275d4425c9444045a0fa0791ed51c0e73cbe1825c9444009cd64ee90ed51c0235ba7db23c94440c2c47afe8fed51c05f45460724c9444069aa27f38fed51c0068ab37d23c944401c9d4e0d8fed51c017f5a4a723c94440cfbaeb118fed51c04dda54dd23c9444076ba3d528eed51c0b848900024c944404c0d7e2c8eed51c0a1b0d52f22c944407d5237618ced51c030c7e18222c9444088cf42a78ced51c0465964e025c944406b8885b58ced51c0871ae0dd25c94440351603da8ced51c051b92ea127c94440883fd4c78ded51c015cf8f7527c9444070e6fcb98ded51c051a5c1c826c94440cfd4905d8eed51c063b48eaa26c944401ca0ea468eed51c0f3fee49425c94440588a89728eed51c0b742588d25c94440a56cec6d8eed51c0825da85725c94440",-71.71183283636364,41.57144277272727)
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
    # stage-5 fix round (judge): large stone chimney forward of the
    # ridge, regular five-bay facade + three-bay north ell, lower main
    # roof, white clapboard house/ells vs weathered shed, separated
    # 1977 enclosed porch behind the north ell. Barn/outbuildings are
    # separate footprints, still unmodelled.
    pw(s,-9.8,1.6,-10.5,-1.3,0,3.2); pg(s,-9.8,1.6,-10.5,-1.3,3.2,5.35,axis="u")  # stage-7 lower pitch
    pw(s,1.6,7.6,-10.2,-5.5,0,2.8); pg(s,1.6,7.6,-10.2,-5.5,2.8,4.6,axis="u")
    pw(s,-4.4,2.0,-1.3,2.5,0,2.6); pg(s,-4.4,2.0,-1.3,2.5,2.6,4.3,axis="v")
    pw(s,2.2,7.2,-5.5,-3.0,0,2.3); pshed(s,2.2,7.2,-5.5,-3.0,2.95,2.35,along="v")
    s.band(2.2,7.2,-5.5,-3.0,2.18,2.34,mat="trim",off=0.1)  # stage-7 porch eave line
    for x in (2.35,7.05): s.box(x-0.11,x+0.11,-3.22,-3.0,0,2.3,mat="trim")
    pw(s,-2.6,2.0,2.5,11.9,0,2.2,mat="accent"); pg(s,-2.6,2.0,2.5,11.9,2.2,3.7,axis="v",gable="accent")
    # stage-7: stone chimney scaled/toned to documented proportion --
    # 1.25x1.45 m (was 2.0x2.0 dark block), still well forward of the
    # ridge (v=-5.9, chimney centre v=-7.7) and rising 1.35 m above it,
    # paler stone, no dark banding, single light cap.
    pw(s,-4.72,-3.48,-8.42,-6.98,2.6,6.7,mat="accent")
    s.box(-4.84,-3.36,-8.54,-6.86,6.52,6.7,mat="trim")
    s.box(-4.55,-3.65,-8.25,-7.15,6.7,6.82,mat="accent")
    s.win(((-4.9,-10.5),(-3.3,-10.5)),0.5,1.1,0.15,2.5,"door")
    for u in (-8.4,-6.3,-1.9,0.2):  # five-bay facade, equal sash
        s.win(((u-0.85,-10.5),(u+0.85,-10.5)),0.5,1.18,0.85,2.65)
        s.box(u-0.59,u+0.59,-10.66,-10.5,0.85,2.65,mat="accent")  # stage-7 proud sash
        s.box(u-0.59,u+0.59,-10.72,-10.66,1.68,1.82,mat="trim")
    for v in (-8.6,-5.9,-3.0): s.win(((-9.8,v-0.8),(-9.8,v+0.8)),0.5,0.95,0.9,2.6)
    s.win(((-9.8,-6.6),(-9.8,-5.2)),0.5,0.75,3.6,4.9)
    for u in (2.8,4.6,6.4):  # three-bay north ell, equal sash
        s.win(((u-0.8,-10.2),(u+0.8,-10.2)),0.5,1.12,0.85,2.45)
        s.box(u-0.56,u+0.56,-10.36,-10.2,0.85,2.45,mat="accent")
        s.box(u-0.56,u+0.56,-10.42,-10.36,1.58,1.72,mat="trim")
    s.win(((7.6,-8.6),(7.6,-7.0)),0.5,1.0,0.15,2.4,"door")
    for u in (3.4,5.8): s.win(((u-0.7,-3.0),(u+0.7,-3.0)),0.5,0.9,0.85,2.1)
    for u in (-3.2,0.6): s.win(((u-0.7,2.5),(u+0.7,2.5)),0.5,0.9,0.85,2.3)
    s.win(((-1.4,11.9),(1.2,11.9)),0.5,1.5,0.15,2.1,"door")
    for v in (5.0,8.5): s.win(((2.0,v-0.7),(2.0,v+0.7)),0.5,0.85,0.8,2.0)
    s.band(-9.8,1.6,-10.5,-1.3,0,0.55,mat="roof",off=0.09)
    s.band(1.6,7.6,-10.2,-5.5,0,0.45,mat="roof",off=0.08)
    s.band(2.2,7.2,-5.5,-3.0,0,0.4,mat="roof",off=0.08)
    s.steps(((-4.9,-10.5),(-3.3,-10.5)),0.5,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2m/total 7.3m from documented storeys/form and nomination photos; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
