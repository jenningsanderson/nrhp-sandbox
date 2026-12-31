#!/usr/bin/env python3
"""Six Principle Baptist Church (78000022), North Kingstown, Washington County, RI.
Evidence: Small one-room meetinghouse only 26x38 ft, rebuilt Greek Revival 1842 over c.1703-10 core; one-storey gable-roofed clapboarded timber building, central front entrance on east gable end (photo 1 facade from south-southeast).
Evidence: Windows two on each long side, 12/12 sash set high with fascia across their tops; two smaller shorter windows high at west end. Plain panelled corner pilasters, flat fascia under eaves, plain enframements.
Evidence: Doorway flat unfluted Doric pilasters, frieze + simple flat cornice, two tall vertical door panels. Recent cement basement and very shallow gabled west extension (lavatory/stair), narrower and lower, original rear clapboarding/high windows visible inside it.
Match: Chosen candidate 0 (4b50dcbe) score 38.8 dist 1.2m area 96.0m2: rotated rectangle 11.6x8.4m = documented 38x26ft (11.6x7.9m) plus west extension. Rejected Stony Lane Baptist Church 75m south (517.8m2, different modern church) despite name similarity.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 168.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="78000022"; NAME="Six Principle Baptist Church"; GERS="4b50dcbe-5748-4e19-81e4-a45e8f31898f"
ANG=168.5; EAVE=3.4; TOTAL=5.5
WALL=[0.97, 0.96, 0.93]; ROOF=[0.45, 0.43, 0.40]; ACCENT=[0.16, 0.15, 0.14]; TEXTURE="clapboard"
TRIM=[0.98, 0.97, 0.94, 1]
ANCHOR=(-71.49091154999999, 41.593013825)
FOOTPRINTS=[
 {'gersId': '4b50dcbe-5748-4e19-81e4-a45e8f31898f', 'version': 4, 'outline': [[-71.490833, 41.5930403], [-71.4909699, 41.5930613], [-71.4909901, 41.5929873], [-71.4908532, 41.5929664], [-71.490833, 41.5930403]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000bb3d0ce69df51c0e2da9abee8cb444081f4030d6cdf51c0fa02c46ee9cb44403a8abd616cdf51c0bf380202e7cb4440c4488a236adf51c03dd0af52e6cb44400bb3d0ce69df51c0e2da9abee8cb4440",-71.49091154999999,41.593013825)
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
    # stage-5 fix round (judge): invented east-gable window removed,
    # centred door with Doric pilasters/frieze/flat cornice, two equal
    # high 12/12 windows per long side with fascia across their tops,
    # two smaller high west windows, lower roof pitch, white
    # clapboard, shallow narrower west extension as distinct volume.
    pw(s,-5.8,4.6,-4.2,4.2,0,3.4); pg(s,-5.8,4.6,-4.2,4.2,3.4,5.5,axis="u")
    pw(s,4.6,5.8,-3.4,3.4,0,2.7); pg(s,4.6,5.8,-3.4,3.4,2.7,3.9,axis="u")
    s.band(4.6,5.8,-3.4,3.4,2.42,2.72,mat="trim",off=0.08)
    s.win(((-5.8,-0.8),(-5.8,0.8)),0.5,1.15,0.15,2.75,"door")
    for v in (-0.95,0.95): s.box(-6.02,-5.78,v-0.17,v+0.17,0,3.0,mat="trim")
    s.box(-6.04,-5.78,-1.3,1.3,3.0,3.22,mat="trim")   # frieze
    s.box(-6.12,-5.74,-1.45,1.45,3.22,3.42,mat="trim")  # flat cornice
    for v in (4.2,-4.2):
        for u in (-2.6,1.4): s.win(((u-0.8,v),(u+0.8,v)),0.5,1.0,1.55,3.32)
        pbox(s,-5.8,4.6,v-0.07,v+0.07,3.32,3.52,mat="trim")  # fascia over tops
    for v in (-1.8,1.8): s.win(((5.8,v-0.65),(5.8,v+0.65)),0.5,0.85,1.85,2.95)
    s.band(-5.8,4.6,-4.2,4.2,3.12,3.42,mat="trim",off=0.09)
    s.band(-5.8,5.8,-4.2,4.2,0,0.5,mat="roof",off=0.08)
    for (u,v) in [(-5.8,-4.2),(-5.8,4.2),(4.6,-4.2),(4.6,4.2)]:
        s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,3.4,mat="trim")
    s.steps(((-5.8,-0.8),(-5.8,0.8)),0.5,w=1.9,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 5.5m from documented storeys/form and nomination photos; Overture height 2.9525976181030273.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
