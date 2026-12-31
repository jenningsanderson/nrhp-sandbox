#!/usr/bin/env python3
"""Henry Marchant Farm (79000009), South Kingstown, Washington County, RI.
Evidence: Henry Marchant House (RIHPHC nomination copy; NPS pdfhost Text for 79000009 is a different property, St. James Episcopal, Wisconsin — Photos PDF is correct): two-and-a-half-storey gable-roof centre-chimney timber-frame clapboard five-bay five-room house, shallow one-storey lean-to across rear, traditionally 1750-60, details suggest 1720-40 (photo fig.2 facade from southeast).
Evidence: Chief ornament centre entrance: Doric pilasters, cushion-frieze entablature, large pediment overlapping sill of window above (fig.3). First-storey facade/side windows splayed lintels; second-storey front/rear abut eaves, cornice mitered around frames; original 8/12 sash.
Evidence: Cellar only beneath front parlours, stone steps + bulkhead; attic smoking chamber east of chimney. Farm sits well back from South County Trail on ninety acres.
Match: Chosen candidate 0 (c32ab757) score 30.0 polygon-overlap 1.00 dist 65.4m from parcel centroid area 93.5m2, sole candidate in polygon: main block 6.4x13.0m (five-bay east facade) + west lean-to strip on north portion. Next buildings 174m+ east. Identity assumptive/one-of-several, held. Mapillary 300m: 0 panoramas, none used.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix, stage-7 fix round, stage-9 fix round (candidate)."""
import sys, json, math
from pathlib import Path
REF="79000009"; NAME="Henry Marchant Farm"; GERS="c32ab757-3941-4241-9cfb-ff9af925553f"
ANG=0; EAVE=5.6; TOTAL=10.0
WALL=[0.96, 0.95, 0.92]; ROOF=[0.30, 0.28, 0.26]; ACCENT=[0.20, 0.15, 0.12]; TEXTURE="clapboard"
TRIM=[0.97, 0.96, 0.93, 1]
ANCHOR=(-71.59770833333333, 41.48128966666667)
FOOTPRINTS=[
 {'gersId': 'c32ab757-3941-4241-9cfb-ff9af925553f', 'version': 4, 'outline': [[-71.597723, 41.481305], [-71.597723, 41.481223], [-71.597646, 41.481223], [-71.597646, 41.481341], [-71.597756, 41.481341], [-71.597756, 41.481305], [-71.597723, 41.481305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000004a44f81741e651c05d33f9669bbd44404a44f81741e651c0a08a1bb798bd4440742502d53fe651c0a08a1bb798bd4440742502d53fe651c0aa9cf6949cbd444038bf61a241e651c0aa9cf6949cbd444038bf61a241e651c05d33f9669bbd44404a44f81741e651c05d33f9669bbd4440",-71.59770833333333,41.48128966666667)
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
    # windows abutting eaves, large entrance pediment overlapping the
    # sill above, enlarged centred chimney, lean-to across full rear,
    # white clapboard, stray facade diamond gone (panelized walls).
    pw(s,-1.2,5.2,-7.4,5.7,0,5.6); pg(s,-1.2,5.2,-7.4,5.7,5.6,8.7,axis="v")
    pw(s,-4.0,-1.2,-7.4,5.7,0,2.8); pshed(s,-4.0,-1.2,-7.4,5.7,2.7,4.2,along="u")
    # stage-9: large SOLID centre stack raised well clear of the
    # 8.7 m ridge (facade photo: stack stands ~1.2 m proud of it).
    # Segmented masonry (2 columns x 2 lifts) and a 2x2 solid cap
    # slab, so no single diagonal reads as a hollow diamond frame.
    for (va,vb) in ((-1.85,-0.85),(-0.85,0.15)):
        for (ha,hb) in ((6.0,7.8),(7.8,9.55)):
            s.box(1.0,3.0,va,vb,ha,hb,mat="accent")
    s.box(0.90,3.10,-1.95,0.25,9.55,9.72,mat="trim")  # corbel band
    for (va,vb) in ((-2.0,-1.425),(-1.425,-0.85),(-0.85,-0.275),(-0.275,0.30)):
        s.box(0.85,3.15,va,vb,9.72,9.90,mat="accent")  # solid cap slab
    s.box(0.85,3.15,-2.0,0.30,9.90,9.98,mat="trim")  # solid pale cap top
    s.win(((5.2,-1.65),(5.2,-0.05)),0.5,1.15,0.15,2.6,"door")
    # stage-7: wider proud sash; upper windows abut the 5.6 m eaves
    # (tops 5.58, cornice mitered round them); stronger splayed lintels.
    for y in (-5.9,-3.4,1.7,4.2):
        s.win(((5.2,y-0.85),(5.2,y+0.85)),0.5,1.12,0.95,2.75)
        s.win(((5.2,y-0.85),(5.2,y+0.85)),0.5,1.12,3.85,5.58)
        s.box(5.2,5.34,y-0.56,y+0.56,0.95,2.75,mat="accent")
        s.box(5.2,5.34,y-0.56,y+0.56,3.85,5.58,mat="accent")
        s.box(5.34,5.4,y-0.56,y+0.56,1.78,1.92,mat="trim")
        s.box(5.34,5.4,y-0.56,y+0.56,4.65,4.79,mat="trim")
        s.box(5.2,5.42,y-0.72,y+0.72,2.75,3.01,mat="trim")  # splayed lintel
    s.win(((5.2,-1.65),(5.2,-0.05)),0.5,1.12,3.7,5.58)
    s.box(5.2,5.34,-1.41,-0.29,3.7,5.58,mat="accent")
    for x in (0.6,3.4):
        s.win(((x-0.8,-7.4),(x+0.8,-7.4)),0.5,0.95,0.95,2.75)
        s.win(((x-0.8,-7.4),(x+0.8,-7.4)),0.5,0.95,3.7,5.55)
        s.win(((x-0.8,5.7),(x+0.8,5.7)),0.5,0.95,0.95,2.75)
        s.win(((x-0.8,5.7),(x+0.8,5.7)),0.5,0.95,3.7,5.55)
    s.win(((1.2,-7.4),(2.8,-7.4)),0.5,0.8,6.2,7.4)
    for y in (-5.5,-3.0,0.5,3.5): s.win(((-4.0,y+0.7),(-4.0,y-0.7)),0.5,0.85,0.85,2.35)
    for y in (-5.5,-3.0,1.7,4.2): s.win(((-1.2,y+0.75),(-1.2,y-0.75)),0.5,0.9,3.9,5.5)
    s.band(-1.2,5.2,-7.4,5.7,0,0.55,mat="roof",off=0.09)
    s.band(-1.2,5.2,-7.4,5.7,5.32,5.62,mat="trim",off=0.09)
    # Doric pilasters, cushion-frieze entablature, large pediment
    # stage-7: LARGE pediment (3.8 m wide, apex 4.55) overlapping the
    # sill (3.7) of the window above, per Section 7/fig.3 -- not a hood.
    for v in (-2.3,0.6): s.box(5.2,5.62,v-0.22,v+0.22,0,3.1,mat="trim")
    s.box(5.18,5.66,-2.75,1.05,3.0,3.35,mat="trim")
    for v in (-2.35,-1.75,-1.15,-0.55,0.05,0.65):  # cushion-frieze blocks
        s.box(5.66,5.76,v-0.19,v+0.19,3.05,3.3,mat="accent")
    s.B.g.triangle("trim",P(s.T(5.66,-2.75),3.35),P(s.T(5.66,1.05),3.35),P(s.T(5.66,-0.85),4.55))
    s.B.g.triangle("trim",P(s.T(5.2,-2.75),3.35),P(s.T(5.66,-2.75),3.35),P(s.T(5.2,-0.85),4.55))
    s.B.g.triangle("trim",P(s.T(5.66,1.05),3.35),P(s.T(5.2,1.05),3.35),P(s.T(5.2,-0.85),4.55))
    s.box(5.6,5.72,-2.75,1.05,3.28,3.42,mat="trim")  # pediment bed mould
    s.B.g.triangle("accent",P(s.T(5.7,-2.45),3.48),P(s.T(5.7,0.75),3.48),P(s.T(5.7,-0.85),4.38))  # tympanum shadow line
    s.steps(((5.2,-1.65),(5.2,-0.05)),0.5,w=1.9,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 10.0m (stage-9: centre stack raised clear of ridge per facade photo) from documented storeys/form and nomination photos; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: near-white wall texture + explicit wall/trim colours so
    # documented white/shingle/contrasting colours read in renders too.
    r=write_model(SPEC,build().B.g,HERE,"candidate",stage=9,texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
        if m["name"]=="wall": m["pbrMetallicRoughness"]["baseColorFactor"]=WALL+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,r)
if __name__=="__main__":
    main()
