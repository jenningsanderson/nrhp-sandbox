#!/usr/bin/env python3
"""Stiles, Ezra, House (72000116), Newport, Newport County, RI.
Evidence: Large two-and-one-half-story five-bay gambrel-roofed house, four rooms each principal floor around two large interior brick chimneys; turned west to face Clarke St on new high brownstone foundation abutting sidewalk; original pegged window frames/moulded cornices, two pedimented front dormers; Greek Revival doorway in panelled recess with one-story flat-roofed portico on Doric columns, transom/sidelights, panelled corner pilasters; two-story clapboarded kitchen ell with brick end wall/interior chimney at rear; two-story bay windows from front rooms at either side.
Match: Top Murray Judicial Complex 4d72af5e 33.1/6.9m area810 rejected as wrong named courthouse/merged. Reassigned 87b7ebaf v4 area196m2: east side of Clarke St directly across from Central Baptist Church (13-17 Clarke), place coordinates 41.489337,-71.313386 fall inside it, size/plan fit five-bay house plus rear ell. Provisional flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="72000116"; NAME="Stiles, Ezra, House"; GERS="87b7ebaf-777e-449e-876f-786f72271929"
ANG=90; EAVE=6.8; TOTAL=10.4
WALL=[0.92, 0.90, 0.84]; ROOF=[0.42, 0.31, 0.24]; ACCENT=[0.13, 0.16, 0.19]; TRIM=[0.95, 0.93, 0.88]; TEXTURE="clapboard"
ANCHOR=(-71.31334481, 41.48932011)
FOOTPRINTS=[
 {'gersId': '87b7ebaf-777e-449e-876f-786f72271929', 'version': 4, 'outline': [[-71.3134464, 41.489396], [-71.3134392, 41.4892872], [-71.3134305, 41.4892875], [-71.3134301, 41.4892812], [-71.3134151, 41.4892698], [-71.3133068, 41.4892739], [-71.313308, 41.4892921], [-71.3132841, 41.489293], [-71.313285, 41.4893063], [-71.3132495, 41.4893076], [-71.3132546, 41.4893841], [-71.313316, 41.4893818], [-71.3133172, 41.4894009], [-71.3134464, 41.489396]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000e00000022437d810fd451c088653387a4be444034524a630fd451c0fb2c85f6a0be444069c4cc3e0fd451c0ba6b09f9a0be444040451f3d0fd451c0194630c4a0be4440a52435fe0ed451c0d2f58e64a0be444053e7f6370dd451c0a8a4f386a0be4440d064ff3c0dd451c078d89f1fa1be4440d6f6c0d80cd451c0b4942c27a1be4440f35487dc0cd451c0071dbe96a1be4440417fa1470cd451c095d7a5a1a1be44409494055d0cd451c059576023a4be444011548d5e0dd451c0f9201510a4be44408ed195630dd451c005114eb0a4be444022437d810fd451c088653387a4be4440",-71.31334481,41.48932011)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(-3,10,-4,6,0,6.8)
    for i in range(12):  # sharpened symmetric gambrel, break v=4.2/-2.2 at 9.3
        a=-3+13*i/12; b=-3+13*(i+1)/12
        s.B.roof_quad("roof",(s.T(a,6.35),6.75),(s.T(b,6.35),6.75),(s.T(b,4.2),9.3),(s.T(a,4.2),9.3))
        s.B.roof_quad("roof",(s.T(b,-4.35),6.75),(s.T(a,-4.35),6.75),(s.T(a,-2.2),9.3),(s.T(b,-2.2),9.3))
    s.roof_gable(-3,10,-2.2,4.2,9.3,10.4,axis="u",over=0.05)
    for u in (-3,10):
        prof=[(-4,6.8),(-2.2,9.3),(1,10.4),(4.2,9.3),(6,6.8)]
        for i in range(1,len(prof)-1):
            s.B.g.triangle("wall",P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    # rear kitchen ell separated: lower eave/ridge, junction band, own fenestration below
    s.walls(0,7,-8.5,-4,0,5.4); s.roof_gable(0,7,-8.5,-4,5.4,7.1,axis="u",over=0.25)
    s.band(0,7,-8.5,-4,5.15,5.45,mat="trim",off=0.1)
    s.walls(-3.4,-1.2,5.2,7.0,0,6.2); s.walls(8.2,10.4,5.2,7.0,0,6.2)
    # --- identity/openings ---
    for u in (0.6,6.4):  # intermediate bays only; end bays are the bay windows (no slit artefacts)
        s.win(((-3,6),(10,6)),(u+3)/13,1.1,1.5,3.7)
        s.win(((-3,6),(10,6)),(u+3)/13,1.1,4.25,6.35)
    s.win(((-3,6),(10,6)),(3.5+3)/13,1.1,4.25,6.35)
    s.win(((-3,6),(10,6)),(3.5+3)/13,1.25,0.85,3.55,"door",mat="trim")
    for du in (-1.15,1.15):
        s.win(((-3,6),(10,6)),(3.5+du+3)/13,0.5,1.1,3.4,mat="trim")
        s.column(3.5+du*1.45,7.45,0.85,3.95,r=0.16)
    s.box(1.55,5.45,6.0,7.75,3.95,4.25,mat="trim")
    s.steps(((-3,6),(10,6)),0.5,w=2.4,top=0.85,n=4)
    for u in (-2.3,9.3):
        s.win(((u-1.1,7.0),(u+1.1,7.0)),0.5,1.25,1.4,3.6)
        s.win(((u-1.1,7.0),(u+1.1,7.0)),0.5,1.25,4.15,6.0)
    for v in (-2,1,4):
        s.win(((10,-4),(10,6)),(v+4)/10,1.05,1.5,3.7)
        s.win(((10,-4),(10,6)),(v+4)/10,1.05,4.25,6.35)
        s.win(((-3,6),(-3,-4)),(6-v)/10,1.05,1.5,3.7)
        s.win(((-3,6),(-3,-4)),(6-v)/10,1.05,4.25,6.35)
    for u in (1.2,3.5,5.8):
        s.win(((0,-8.5),(7,-8.5)),u/7,0.95,1.2,3.2)
        s.win(((0,-8.5),(7,-8.5)),u/7,0.95,3.7,5.1)
    s.win(((0,-8.5),(7,-8.5)),0.5,1.05,0.2,2.9,"door",mat="trim")
    for v in (-7.2,-5.4):
        s.win(((7,-8.5),(7,-4)),(v+8.5)/4.5,0.9,1.2,3.2)
        s.win(((7,-8.5),(7,-4)),(v+8.5)/4.5,0.9,3.7,5.1)
    # Stage-7: SOUTH ell gable end (u=0) fenestrated with explicit proud
    # boxes -- segment-offset windows there fell inside the wall plane and
    # rendered blank. Two bays x two floors + attic window in the gable.
    for v in (-7.2,-5.4):
        for h0,h1 in ((1.65,3.2),(3.7,5.1)):
            s.box(-0.15,0.02,v-0.54,v+0.54,h0-0.07,h1+0.07,mat="trim")
            s.box(-0.22,-0.08,v-0.45,v+0.45,h0,h1,mat="accent")
            s.box(-0.26,-0.20,v-0.04,v+0.04,h0,h1,mat="trim")
            s.box(-0.26,-0.20,v-0.45,v+0.45,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat="trim")
    s.box(-0.15,0.02,-6.72,-5.88,5.65,6.55,mat="trim")  # south gable attic
    s.box(-0.22,-0.08,-6.63,-5.97,5.74,6.46,mat="accent")
    s.box(6.98,7.15,-6.72,-5.88,5.65,6.55,mat="trim")  # north gable attic
    s.box(7.08,7.22,-6.63,-5.97,5.74,6.46,mat="accent")
    # --- materials/refinement ---
    # Stage-7 HIGH brownstone foundation with real depth (palette kept):
    # 1.45 m tall, 0.20 m proud on ends/rear with a deeper plinth and trim
    # water-table; front held to portico/door sill height. Basement lights
    # proud in the foundation face so the height reads.
    for p,q in (((-3,6),(-3,-4)),((10,-4),(10,6)),((10,-4),(-3,-4))):
        s.seg(p,q,0,1.45,mat="roof",off=0.20)
        s.seg(p,q,0,0.38,mat="roof",off=0.30)
        s.seg(p,q,1.45,1.58,mat="trim",off=0.24)
    s.seg((-3,6),(10,6),0,0.82,mat="roof",off=0.20)
    s.seg((-3,6),(10,6),0,0.38,mat="roof",off=0.30)
    for v in (-2.2,0.8,3.8):  # basement lights, both gambrel ends
        s.box(-3.64,-3.44,v-0.42,v+0.42,0.55,1.18,mat="trim")
        s.box(-3.74,-3.62,v-0.34,v+0.34,0.63,1.10,mat="accent")
        s.box(10.44,10.64,v-0.42,v+0.42,0.55,1.18,mat="trim")
        s.box(10.62,10.74,v-0.34,v+0.34,0.63,1.10,mat="accent")
    for p,q in (((0,-4),(0,-8.5)),((7,-8.5),(7,-4)),((7,-4),(0,-4))):
        s.seg(p,q,0,1.18,mat="roof",off=0.18)
        s.seg(p,q,0,0.34,mat="roof",off=0.27)
        s.seg(p,q,1.18,1.30,mat="trim",off=0.22)
    s.seg((0,-8.5),(7,-8.5),0,0.55,mat="roof",off=0.18)  # rear door face
    for v in (-7.2,-5.4):  # ell south basement lights
        s.box(-0.32,-0.18,v-0.38,v+0.38,0.42,0.98,mat="trim")
        s.box(-0.40,-0.30,v-0.30,v+0.30,0.50,0.90,mat="accent")
    s.band(-3,10,-4,6,6.55,6.85,mat="trim",off=0.12)
    for u in (-2.85,9.85): s.box(u-0.18,u+0.18,5.85,6.2,0,6.8,mat="trim")
    s.dormer(0.8,5.65,"N",6.85,w=1.3,h=1.75,depth=1.5)
    s.dormer(6.2,5.65,"N",6.85,w=1.3,h=1.75,depth=1.5)
    s.chimney(1.2,1.0,9.2,10.95,w=1.05,mat="roof")
    s.chimney(5.8,1.0,9.2,10.95,w=1.05,mat="roof")
    s.chimney(3.5,-7.6,6.2,8.1,w=0.9,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.2m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
