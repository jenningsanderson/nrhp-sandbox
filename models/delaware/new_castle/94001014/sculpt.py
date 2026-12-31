#!/usr/bin/env python3
"""Walnut Green School (Jct. of DE 82 and Owl's Nest Rd., Greenville).
Evidence: NPS Text Sec.7 + Photos viewed in cache-NC34. Sec.7: one-room stone school, east half early-19th-c., west half c.1919, rear wings c.1924, Colonial Revival remodelling. Rectangular symmetrical five-bay one-story gambrel-roofed white-stuccoed stone main block, wood-shingle roof, centred arched entrance vestibule (green tin arched roof, curved pediment, five-light transom, white weatherboard, double-leaf doors), 8/8 sash with paneled shutters front and rear, east end no openings except louvered lunette, west large tapered exterior stone chimney with lunette, telescoping two-section frame gable rear wings perpendicular at centre (white weatherboard, 6/6 sash, differing heights, east door adjoining wing, two brick chimneys), pump gazebo + stone walls contributing, modern garage noncontributing. Photos pp.1,3,5,7,9,11 vestibule viewed.
MATCH: Top candidate kept (score 63.1>=34): exact name, 1.9 m, 223.4 m2. Footprint u-11.25..8.78/v-7.05..-0.5 main + wing u-4.7..2.8/v-0.5..11.5 (ANG 0); vestibule and west chimney protrude slightly beyond footprint per Sec.7/photos; gazebo/garage not modelled.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held, pending independent judge."""
import math, sys
from pathlib import Path
REF="94001014"; NAME="Walnut Green School"; GERS="2fc9ffcf-8908-40ea-9bfa-bc362a86d518"
ANG=0; EAVE=3.4; TOTAL=8.0
WALL=[0.92, 0.90, 0.84, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.12, 0.22, 0.17, 1]; TEXTURE="stucco"
ANCHOR=(-75.62533788888888, 39.79359373333333)
FOOTPRINTS=[
 {'gersId': '2fc9ffcf-8908-40ea-9bfa-bc362a86d518', 'version': 2, 'outline': [[-75.6252352, 39.7935308], [-75.6252358, 39.7935891], [-75.6253047, 39.7935887], [-75.6253057, 39.7936981], [-75.6253934, 39.7936976], [-75.6253924, 39.7935897], [-75.6254696, 39.7935893], [-75.625469, 39.7935295], [-75.6252352, 39.7935308]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000b71380da03e852c0322fd16a92e54340755204dd03e852c0257bdf5394e543403f2201fe04e852c0d27c845094e5434027e0320205e852c0dc323be697e5434097080a7206e852c0f47409e297e54340af4ad86d06e852c0a2f8e75894e543401a29a5b107e852c04ffa8c5594e543405bea20af07e852c0a374e95f92e54340b71380da03e852c0322fd16a92e54340",-75.62533788888888,39.79359373333333)
T,_th=uv_transform(ANG)

def gambrel(s):
    # main block u-11.25..8.78, v-7.05..-0.5, centre v-3.78; eave 3.4, break 5.6, ridge 7.4
    for v0,v1,h0,h1 in ((-7.2,-5.95,3.4,5.6),(-5.95,-3.78,5.6,7.4),(-0.35,-1.6,3.4,5.6),(-1.6,-3.78,5.6,7.4)):
        s.B.roof_quad('roof',(s.T(-11.45,v0),h0),(s.T(8.98,v0),h0),(s.T(8.98,v1),h1),(s.T(-11.45,v1),h1))
    prof=[(-7.05,3.4),(-5.95,5.6),(-3.78,7.4),(-1.6,5.6),(-0.5,3.4)]
    for u in (-11.25,8.78):
        for i in range(1,4):
            s.B.g.triangle('wall',P(s.T(u,prof[0][0]),prof[0][1]),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
def massing(s):
    s.box(-11.45,8.98,-7.25,-0.3,0,0.45,mat='trim')  # stone foundation
    s.walls(-11.25,8.78,-7.05,-0.5,0.3,3.4)  # one-story main block
    gambrel(s)
    s.walls(-4.7,2.8,-0.5,5.5,0,3.0)  # adjoining rear wing (kitchen)
    s.roof_gable(-4.7,2.8,-0.5,5.5,3.0,4.65,axis="v",over=0.3)
    s.walls(-4.2,2.3,5.5,11.5,0,2.7)  # northern telescoping wing, lower
    s.roof_gable(-4.2,2.3,5.5,11.5,2.7,4.2,axis="v",over=0.3)
    s.walls(-2.95,0.45,-8.65,-7.05,0,3.0)  # entrance vestibule (protrudes south)
    s.roof_gable(-2.95,0.45,-8.65,-7.05,3.0,3.95,axis="v",over=0.18,mat='accent')  # green tin arched roof, approximated
def openings(s):
    F=((-11.25,-7.05),(8.78,-7.05)); R=((8.78,-0.5),(-11.25,-0.5))
    for t in (0.11,0.29,0.71,0.89): s.win(F,t,1.1,1.15,3.05)  # front 8/8 sash
    for t in (0.11,0.29,0.71,0.89): s.win(R,t,1.1,1.15,3.05)  # rear 8/8 sash
    s.win(((-2.95,-8.65),(0.45,-8.65)),0.5,1.7,0.25,2.75,"door")  # vestibule double doors
    s.win(((-2.95,-8.65),(0.45,-8.65)),0.5,1.5,2.85,3.55,"arch")  # arched transom/pediment
    s.win(((8.78,-7.05),(8.78,-0.5)),0.5,0.85,5.35,6.25,"disc")  # east lunette
    for seg in (((2.8,-0.5),(2.8,5.5)),((-4.7,5.5),(-4.7,-0.5))):
        for t in (0.3,0.7): s.win(seg,t,0.9,1.15,2.75)  # wing 6/6 sash
    for seg in (((2.3,5.5),(2.3,11.5)),((-4.2,11.5),(-4.2,5.5))):
        for t in (0.3,0.7): s.win(seg,t,0.9,1.05,2.5)
    s.win(((2.8,-0.5),(2.8,5.5)),0.12,0.95,0.3,2.5,"door")  # adjoining wing east door
    s.win(((-4.2,11.5),(2.3,11.5)),0.5,0.9,1.05,2.5)  # north wing end window
def refine(s):
    s.box(-12.15,-11.2,-4.85,-2.7,0,7.55,mat='wall')  # west tapered stone chimney (protrudes)
    s.box(-12.3,-11.05,-5.0,-2.55,7.55,8.0,mat='trim')  # chimney cap band
    s.win(((-12.15,-4.85),(-12.15,-2.7)),0.5,0.8,5.9,6.8,"disc")  # west lunette in chimney
    s.band(-11.25,8.78,-7.05,-0.5,3.18,3.42,mat='trim',off=0.09)  # eave course, little overhang
    s.chimney(-0.95,0.6,3.6,5.3,w=0.7,mat='roof')  # rear wing furnace flue
    s.chimney(-0.95,11.2,3.4,4.9,w=0.7,mat='roof')  # north wing stove chimney
    for cu in (-9.05,-5.45,3.0,6.6):  # front shutters
        for du in (-0.85,0.85): s.box(cu+du-0.24,cu+du+0.24,-7.19,-7.05,1.15,3.05,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 3.4 m, steep gambrel ridge 7.4 m (near-full second storey inside; interior 17\'7"x60\'9"), west stone chimney 8.0 m, from Sec.7 + Photos pp.3,5,9; Overture height 4.72 m between eave and ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
