#!/usr/bin/env python3
"""Cedar Hill (14001077), Warwick, Kent County, RI.
Evidence: 1871-77 Gothic Revival granite mansion, 3.5 storeys (appears 2.5, cornice above 2nd floor), four full-height gabled projecting pavilions, cross-gable/hip roof, gabled dormers, pointed-arch windows, ornate bargeboards (Section 7).
Evidence: Main block approx 57ft N-S x 44-50ft E-W, 53ft high; 3.5-storey gable-roofed service ell west (37x28ft, slightly lower); massive hip-roofed porte-cochere north (18ft sq, Tudor arches); elaborate 1-storey hip-roofed wood wrap-around porch east/south/west (12ft wide E/S).
Evidence: Pink salt-and-pepper granite walls, gray-blue granite trim/belt courses/quoins/lintels; six chimneys paired pots; tripartite 1st-floor windows, paired 2nd, wall dormers pointed-arch. Complex: carpenter shop, stable, fire station contributing - mansion only, flagged.
Match: Chosen 31a5c4fd score 38.9, polygon-overlap 1.00, area 492.9m2, margin 8.9 over next; outline 29.7x21.5m fits main block+ell+porch/porte-cochere. Rejected 455cf07b/82b26761 etc. as estate outbuildings within polygon. Identity: confident, complex main only.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials,
stage-5 judge fixes (candidate; stage-4 was the judge gate)."""
import sys
from pathlib import Path
REF="14001077"; NAME="Cedar Hill"; GERS="31a5c4fd-8aae-448f-a24e-2b7de2f2b264"
ANG=3; EAVE=11.0; TOTAL=16.2
WALL=[0.78, 0.62, 0.58]; ROOF=[0.3, 0.28, 0.27]; ACCENT=[0.4, 0.47, 0.56]; TEXTURE="stone"  # pink granite / gray-blue trim
ANCHOR=(-71.4529377875, 41.6784087875)
FOOTPRINTS=[
 {'gersId': '31a5c4fd-8aae-448f-a24e-2b7de2f2b264', 'version': 2, 'outline': [[-71.4530328, 41.6783799], [-71.4530221, 41.6783078], [-71.45277, 41.6783211], [-71.4527776, 41.6784452], [-71.4528264, 41.678444], [-71.45283, 41.6785017], [-71.4531273, 41.6784896], [-71.4531161, 41.678381], [-71.4530328, 41.6783799]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fb00497dfedc51c0c3610e27d5d6444060f76750fedc51c094cf3ccad2d6444009a7052ffadc51c0e757ce39d3d644402117e64efadc51c06810d54ad7d64440fdb0941bfbdc51c06e15c440d7d644407429ae2afbdc51c0e4e3c924d9d64440309ba50900dd51c08b5649bfd8d64440a1b2abdaffdc51c0289d4830d5d64440fb00497dfedc51c0c3610e27d5d64440",-71.4529377875,41.6784087875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u east, v north; main block, west service ell, porch/porte-cochere)
    s.walls(-3.5,10.5,-8.7,8.7,0,11.0); s.roof_hip(-3.5,10.5,-8.7,8.7,11.0,15.2,3.2)
    s.walls(-14.8,-3.5,-2.8,8.4,0,10.2); s.roof_gable(-14.8,-3.5,-2.8,8.4,10.2,14.2,axis="u")
    for (a,b,c,d) in [(10.5,12.6,-3.2,3.2),(0.5,6.5,8.7,10.6),(-1.0,5.0,-10.4,-8.7),(-5.3,-3.5,-7.6,-3.9)]:
        s.walls(a,b,c,d,0,11.0)  # four full-height pavilions E/N/S/W
    # steep Gothic pavilion gables (ridge near documented 53 ft total)
    s.roof_gable(10.5,12.6,-3.2,3.2,11.0,16.0,axis="u"); s.roof_gable(0.5,6.5,8.7,10.6,11.0,15.8,axis="v")
    s.roof_gable(-1.0,5.0,-10.4,-8.7,11.0,15.8,axis="v"); s.roof_gable(-5.3,-3.5,-7.6,-3.9,11.0,15.8,axis="u")
    for (u,v) in [(12.6,0),(3.5,10.6),(2.0,-10.4),(-5.3,-5.75)]:  # bargeboard finials
        s.cone(u,v,0.22,15.75,16.45,mat="accent",seg=6)
    s.brackets(((12.75,-3.0),(12.75,3.0)),11.0,n=9); s.brackets(((-5.45,-7.4),(-5.45,-4.1)),11.0,n=6)
    # east pavilion tripartite pointed 1st floor, paired 2nd
    for dv,w in ((-1.55,0.85),(0,1.25),(1.55,0.85)):
        s.win(((12.6,-3.2),(12.6,3.2)),(dv+3.2)/6.4,w,1.0,4.6,"gothic")
    for dv in (-0.85,0.85): s.win(((12.6,-3.2),(12.6,3.2)),(dv+3.2)/6.4,0.95,5.6,8.6,"gothic")
    for v in (-6.2,-3.4,3.4,6.2):  # paired rhythm flanking pavilion
        for dv in (-0.62,0.62):
            s.win(((10.5,-8.7),(10.5,8.7)),(v+dv+8.7)/17.4,0.85,1.0,4.6,"gothic")
            s.win(((10.5,-8.7),(10.5,8.7)),(v+dv+8.7)/17.4,0.8,5.6,8.6,"gothic")
    s.win(((10.5,-8.7),(10.5,8.7)),0.5,1.9,0.15,3.6,"door")
    for u in (-1.5,8.0):
        for dv in (-0.62,0.62):
            s.win(((-3.5,8.7),(10.5,8.7)),(u+dv+3.5)/14,0.85,1.0,4.6,"gothic"); s.win(((-3.5,8.7),(10.5,8.7)),(u+dv+3.5)/14,0.8,5.6,8.6,"gothic")
            s.win(((-3.5,-8.7),(10.5,-8.7)),(u+dv+3.5)/14,0.85,1.0,4.6,"gothic"); s.win(((-3.5,-8.7),(10.5,-8.7)),(u+dv+3.5)/14,0.8,5.6,8.6,"gothic")
    for dv,w in ((-1.5,0.85),(0,1.2),(1.5,0.85)):  # N/S pavilion tripartite
        s.win(((0.5,10.6),(6.5,10.6)),(3.5+dv-0.5)/6,w,5.6,8.6,"gothic")
        s.win(((-1.0,-10.4),(5.0,-10.4)),(2.0+dv+1.0)/6,w,1.0,4.6,"gothic")
        s.win(((-1.0,-10.4),(5.0,-10.4)),(2.0+dv+1.0)/6,w*0.85,5.6,8.6,"gothic")
    for u in (-12.5,-9.0,-5.5):
        s.win(((-14.8,8.4),(-3.5,8.4)),(u+14.8)/11.3,1.1,1.2,4.2); s.win(((-14.8,8.4),(-3.5,8.4)),(u+14.8)/11.3,1.0,5.4,8.2)
        s.win(((-14.8,-2.8),(-3.5,-2.8)),(u+14.8)/11.3,1.1,1.2,4.2); s.win(((-14.8,-2.8),(-3.5,-2.8)),(u+14.8)/11.3,1.0,5.4,8.2)
    for v in (0.5,3.0,5.5): s.win(((-14.8,-2.8),(-14.8,8.4)),(v+2.8)/11.2,1.05,1.2,4.2)
    # wrap-around porch east+south, porte-cochere north
    for v in range(-8,5,2): s.column(13.9,v,0.25,4.4,r=0.24)
    s.box(10.4,14.2,-8.9,4.5,0,0.25,mat="accent"); s.roof_hip(10.4,14.2,-8.9,4.5,4.4,5.7,1.3,over=0.15)
    s.rail(((14.05,-8.7),(14.05,4.3)),0.25,1.25,n=17)
    for u in range(-2,14,2): s.column(u,-10.6,0.25,4.4,r=0.24)
    s.box(-2.5,14.2,-11.0,-8.6,0,0.25,mat="accent"); s.roof_hip(-2.5,14.2,-11.0,-8.6,4.4,5.7,1.1,over=0.15)
    s.rail(((-2.3,-10.85),(14.05,-10.85)),0.25,1.25,n=21)
    for u in (1.2,5.8):
        s.box(u-0.45,u+0.45,11.8,12.7,0,5.2,mat="wall"); s.box(u-0.45,u+0.45,8.6,9.4,0,5.2,mat="wall")
    s.roof_hip(0.2,6.8,8.5,13.0,5.2,7.4,1.6); s.win(((0.5,10.6),(6.5,10.6)),0.5,1.8,0.15,3.6,"door")
    for u in (-1.0,8.0): s.dormer(u,7.6,"N",11.2,w=1.3,h=2.0,depth=1.6)
    for u in (-1.0,8.0): s.dormer(u,-7.6,"S",11.2,w=1.3,h=2.0,depth=1.6)
    for v in (-6.0,6.0): s.dormer(9.4,v,"E",11.2,w=1.3,h=2.0,depth=1.6)  # pointed wall dormers, E
    for v in (-6.0,6.0): s.win(((10.5,-8.7),(10.5,8.7)),(v+8.7)/17.4,0.9,9.3,11.0,"gothic")
    for (u,v) in [(0,4),(7,4),(0,-4),(7,-4),(-9,5.5),(-12,0)]: s.chimney(u,v,13.4,16.2,w=0.95,mat="wall")
    for h0,h1 in ((0,1.0),(4.9,5.25),(8.9,9.25),(10.65,11.0)): s.band(-3.5,10.5,-8.7,8.7,h0,h1,mat="accent",off=0.1)
    s.band(-14.8,-3.5,-2.8,8.4,4.9,5.25,mat="accent",off=0.1); s.band(-14.8,-3.5,-2.8,8.4,0,1.0,mat="accent",off=0.08)
    for v in (-8.7,8.7): s.box(10.3,10.7,v-0.25,v+0.25,0,11.0,mat="accent")  # gray-blue quoins
    for (a,b,c,d) in [(10.5,12.6,-3.2,3.2),(0.5,6.5,8.7,10.6),(-1.0,5.0,-10.4,-8.7),(-5.3,-3.5,-7.6,-3.9)]:
        s.band(a,b,c,d,4.9,5.25,mat="accent",off=0.09); s.band(a,b,c,d,10.65,11.0,mat="accent",off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main block about 53ft/16.2m above grade per Section 7; cornice above 2nd floor, 3.5 storeys inside; Overture height 7.23m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
