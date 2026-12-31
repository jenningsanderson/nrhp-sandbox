#!/usr/bin/env python3
"""Malbone (76000039), Newport, Newport County, RI.
Evidence: 1848-49 A.J. Davis Gothic Revival 'Pointed Style' country house, vermiculated brownstone with smooth ashlar trim, facing east; 2.5-storey main block two rooms deep, 44 ft deep x 34 ft wide, gable-breaking-gable roof, two interior chimneys with triple tile pots; 1.5-storey north wing two bays, peaked gables over projecting bay units; east facade three widely spaced bays flanked by hexagonal corner towers, northern non-functional 2.5 storeys, larger southern stair tower windows three levels, protruding corner stones, crenellated caps; central double doors, arcaded porch with Gothic colonettes, semi-hexagonal wooden bay above with diamond-paned sash, circular four-part window in central gable; south garden side one-storey porch and wide two-storey semi-hexagonal bay; west rear one-storey trellis porch Tudor-arched trusses; heavy segmented arches first-storey windows, delicate labels second storey.
Match: Chosen candidate score 120.0, point-in-footprint/polygon, area 253 m2; footprint is main block plus north wing (one of 3 contributing buildings, hence one-of-several; outbuildings excluded). Documented main block 44x34 ft matches footprint south block.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, math, sys
from pathlib import Path
REF="76000039"; NAME='Malbone'; GERS="7d739108-490a-409b-8bf3-5fd75fa13a02"
ANG=8; EAVE=8.0; TOTAL=11.6
WALL=[0.48, 0.36, 0.3]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.2, 0.26]; TRIM=[0.66, 0.56, 0.48]; TEXTURE="ashlar"
ANCHOR=(-71.30991874, 41.50506455)
FOOTPRINTS=[
 {'gersId': '7d739108-490a-409b-8bf3-5fd75fa13a02', 'version': 2, 'outline': [[-71.3099548, 41.5050654], [-71.309996, 41.5050605], [-71.3099684, 41.5049314], [-71.3098263, 41.5049484], [-71.3098539, 41.5050775], [-71.3098746, 41.505075], [-71.3098979, 41.5051839], [-71.309978, 41.5051743], [-71.3099548, 41.5050654]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000090000003f4fa84cd6d351c0ababa7fba5c04440037976f9d6d351c02e008dd2a5c04440c832b385d6d351c09bdc9497a1c04440347cb031d4d351c072153026a2c044406fc273a5d4d351c004392861a6c044401c3746fcd4d351c07b832f4ca6c044405766005ed5d351c09d7bb4dda9c04440b01ef7add6d351c0cda32c8da9c044403f4fa84cd6d351c0ababa7fba5c04440",-71.30991874,41.50506455)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.0])
def build():
    s=UVSculptor(PTS,T,_th)
    # main block south, north wing; east facade +u
    s.walls(-6.1,5.6,-14,0.5,0,8.0)
    s.roof_gable(-6.1,5.6,-14,0.5,8.0,11.6,axis="v")   # gable-breaking-gable, ridge N-S
    s.walls(-3.2,3.6,0.5,12.8,0,5.6)
    s.roof_gable(-3.2,3.6,0.5,12.8,5.6,8.4,axis="v")
    # hexagonal corner towers east, crenellated
    s.cyl(5.6,-13.2,1.85,0,9.6,mat="wall",seg=6)
    s.cyl(5.6,-0.2,1.55,0,9.0,mat="wall",seg=6)
    s.cyl(5.6,-13.2,2.0,9.6,10.0,mat="trim",seg=6); s.cyl(5.6,-0.2,1.7,9.0,9.4,mat="trim",seg=6)
    # SECTION2 openings/features
    s.win(((5.6,-14),(5.6,0.5)),0.5,1.9,0.3,3.5,"gothic")  # double entrance east centre
    s.box(5.6,7.3,-8.6,-4.9,3.65,3.95,mat="trim")          # arcaded porch roof
    for v in (-8.3,-6.75,-5.2): s.column(7.05,v,0.3,3.65,r=0.11)
    s.prism([(5.6,-8.4),(6.7,-7.6),(6.7,-5.9),(5.6,-5.1)],4.1,6.9,mat="trim",cap="roof")  # semi-hex bay above
    s.win(((6.7,-7.6),(6.7,-5.9)),0.5,1.15,4.5,6.55,"gothic")
    s.win(((5.6,-14),(5.6,0.5)),0.5,1.0,8.7,9.7,"disc")    # circular gable window
    for v in (-10.8,-2.7):
        s.win(((5.6,-14),(5.6,0.5)),(v+14)/14.5,1.15,1.15,3.9,"arch")
        s.win(((5.6,-14),(5.6,0.5)),(v+14)/14.5,1.05,4.8,7.3,"gothic")
    for h0,h1 in ((1.4,3.4),(4.6,6.6),(7.5,9.1)):
        s.win(((7.35,-14.6),(7.35,-11.8)),0.5,0.8,h0,h1,"gothic")
    s.win(((7.05,-1.4),(7.05,1.0)),0.5,0.75,4.8,6.8,"gothic")
    # south garden: 2-storey semi-hex bay + porch
    s.prism([(-4.8,-14),(-4.2,-15.5),(-1.4,-15.5),(-0.8,-14)],0,6.8,mat="wall",cap="roof")
    s.win(((-4.2,-15.5),(-1.4,-15.5)),0.5,1.7,1.1,3.7,"arch"); s.win(((-4.2,-15.5),(-1.4,-15.5)),0.5,1.6,4.5,6.5,"gothic")
    s.box(0.2,4.6,-15.6,-14,3.3,3.6,mat="roof")
    for u in (0.6,2.4,4.2): s.column(u,-15.35,0.25,3.3,r=0.1)
    s.win(((-6.1,-14),(5.6,-14)),0.78,1.15,1.15,3.9,"arch")
    # west rear trellis porch
    s.box(-7.7,-6.1,-13.5,0,3.3,3.55,mat="trim")
    for v in range(-13,1,3): s.column(-7.45,v,0.25,3.3,r=0.09)
    for v in (-11,-6.75,-2.5):
        s.win(((-6.1,0.5),(-6.1,-14)),(0.5-v)/14.5,1.1,1.15,3.9,"arch")
        s.win(((-6.1,0.5),(-6.1,-14)),(0.5-v)/14.5,1.0,4.8,7.3,"gothic")
    # north wing peaked bay units east
    for v in (3.8,9.8):
        s.prism([(3.6,v-2.1),(4.7,v-1.4),(4.7,v+1.4),(3.6,v+2.1)],0,5.6,mat="wall",cap="roof")
        s.pyramid(4.15,v,0.85,2.2,5.6,7.4)
        s.win(((4.7,v-1.4),(4.7,v+1.4)),0.5,1.25,1.1,3.7,"gothic")
        s.win(((4.7,v-1.4),(4.7,v+1.4)),0.5,1.0,4.2,5.35,"gothic")
    s.win(((-3.2,12.8),(3.6,12.8)),0.5,1.1,1.2,3.8,"gothic")
    s.chimney(-0.3,-10.5,10.2,12.6,w=0.9,mat="accent"); s.chimney(-0.3,-3,10.2,12.6,w=0.9,mat="accent")
    for dx in (-0.28,0,0.28):
        s.cyl(-0.3+dx,-10.5,0.13,12.6,13.15,mat="trim",seg=8); s.cyl(-0.3+dx,-3,0.13,12.6,13.15,mat="trim",seg=8)
    # SECTION3 materials/refinement: ashlar trim bands, crenellations
    s.band(-6.1,5.6,-14,0.5,0,0.8,mat="trim",off=0.14)
    s.band(-6.1,5.6,-14,0.5,7.7,8.05,mat="trim",off=0.15)
    s.band(-3.2,3.6,0.5,12.8,5.35,5.65,mat="trim",off=0.13)
    for k in range(6):
        a=k*1.047; s.box(5.6+1.75*math.cos(a)-0.22,5.6+1.75*math.cos(a)+0.22,-13.2+1.75*math.sin(a)-0.22,-13.2+1.75*math.sin(a)+0.22,10.0,10.55,mat="trim")
        s.box(5.6+1.45*math.cos(a)-0.2,5.6+1.45*math.cos(a)+0.2,-0.2+1.45*math.sin(a)-0.2,-0.2+1.45*math.sin(a)+0.2,9.4,9.9,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0 m / gable total 11.6 m from documented 2.5 storeys; Overture height 7.5 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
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
