#!/usr/bin/env python3
"""Ivyside Farm (1301 Naaman's Rd., Claymont).
Evidence: Three sections: earliest "two-bay, two-and-a-half story, gable roofed, single-pile ... uncoursed Brandywine granite" facing south, one dormer, greenhouse replacing porch; 1853 block "two-story, three-bay, side-hall, double pile ... uncoursed Brandywine granite", gable asphalt-shingle roof, boxed cornice/eave returns, linked interior chimney, paired dormers, quarter-round gable windows, shuttered six-over-six, sidelight/transom entrance; 1907 two-story shingle section + west frame kitchen addition, screened shed porch north. Photos 1-3 viewed: stone main block with dormers/shutters, early stone section, white frame addition, greenhouse. Ancillary barn/carriage/corncrib/chicken house not in footprint, not modelled.
MATCH: Top candidate accepted: exact name, score 51.0, dist 14.0 m. Stepped footprint matches three attached sections + greenhouse/porch lobes.
Form: 1853 granite main block (east), early granite section (center) with greenhouse, 1907 frame/shingle west addition, north screened porch; gable roofs, dormers, shutters implied by trim bands, chimneys. Uncertainties: Main entrance placed on south long facade per photos (text says block faces east — orientation uncertainty flagged); section splits read from footprint steps.
Frame u at 169.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002324"; NAME='Ivyside Farm'; GERS="09ffc87a-8755-4497-9170-a66c7ce4507c"
ANG=169.2; EAVE=6.8; TOTAL=9.8
WALL=[0.48, 0.44, 0.4, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="ashlar"
ANCHOR=(-75.47689950714286, 39.821261764285715)
FOOTPRINTS=[
 {'gersId': '09ffc87a-8755-4497-9170-a66c7ce4507c', 'version': 2, 'outline': [[-75.4770126, 39.8212916], [-75.4770266, 39.8212353], [-75.4769499, 39.821224], [-75.476958, 39.8211912], [-75.4769, 39.8211827], [-75.476891, 39.8212189], [-75.4767412, 39.8211969], [-75.4767218, 39.8212747], [-75.4768456, 39.8212929], [-75.4768379, 39.8213236], [-75.4769043, 39.8213334], [-75.4769111, 39.8213062], [-75.476943, 39.8213109], [-75.4769501, 39.8212824], [-75.4770126, 39.8212916]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000ea31db5f87de52c0613d491520e943409d94939a87de52c00ee9013d1ee943402695df5886de52c05c5837de1de9434032e4d87a86de52c0aae111cb1ce9434098dd938785de52c03f45c4831ce943406e30d46185de52c0b52d6fb31de94340f9a985ed82de52c0cd89e2fa1ce943409412279c82de52c01fc484871fe94340754f68a384de52c0f0f7302020e94340937f1c8384de52c06cb7b82121e9434098f49c9985de52c0660eee7321e943405c6622b685de52c04380c28f20e9434098c3ee3b86de52c096ac2fb720e94340bb54b65986de52c0e4631cc81fe94340ea31db5f87de52c0613d491520e94340",-75.47689950714286,39.821261764285715)
T,_th=uv_transform(ANG)
def bx(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)

def massing(s):
    s.walls(-14.7,-3.9,-4.3,4.5,0,6.8)  # 1853 granite main block
    s.roof_gable(-14.7,-3.9,-4.3,4.5,6.8,9.8,axis="u",over=0.35)
    s.walls(-3.9,4.7,-4.6,4.5,0,6.0)  # earliest granite section
    s.roof_gable(-3.9,4.7,-4.6,4.5,6.0,8.7,axis="u",over=0.3)
    s.walls(4.7,10.1,-1.4,4.9,0,5.8,mat='trim')  # 1907 frame/shingle west addition (pale)
    s.roof_gable(4.7,10.1,-1.4,4.9,5.8,8.2,axis="u",over=0.3)
    s.walls(-1.6,1.9,-7.7,-4.5,0,2.6,mat='accent')  # greenhouse south of early section
    s.roof_shed_v(-1.6,1.9,-7.8,-4.5,2.6,3.6,mat='accent')
    s.walls(-1.6,3.5,4.5,8.4,0,2.7,mat='trim')  # screened shed porch, north
    s.roof_shed_v(-1.6,3.5,4.5,8.5,3.6,2.8)
def openings(s):
    a,b=(-14.7,-4.3),(-3.9,-4.3)  # main south facade, three bays
    s.win((a,b),0.72,1.5,0.15,3.1,"door")
    for t in (0.18,0.45):
        s.win((a,b),t,1.15,1.0,3.2); s.win((a,b),t,1.15,4.0,6.1)
    s.win((a,b),0.72,1.15,4.0,6.1)
    for t in (0.25,0.55,0.85): s.win(((-3.9,4.5),(-14.7,4.5)),t,1.1,1.0,3.1); s.win(((-3.9,4.5),(-14.7,4.5)),t,1.1,4.0,6.0)
    s.win(((-14.7,-4.3),(-14.7,4.5)),0.5,1.1,1.0,3.1); s.win(((-14.7,-4.3),(-14.7,4.5)),0.5,0.9,7.3,8.6)  # gable/quarter-round approx
    # early section: two bays south
    for t in (0.3,0.72): s.win(((-3.9,-4.6),(4.7,-4.6)),t,1.1,1.0,3.0); s.win(((-3.9,-4.6),(4.7,-4.6)),t,1.1,3.9,5.7)
    for t in (0.3,0.7): s.win(((4.7,-1.4),(10.1,-1.4)),t,1.1,1.0,3.0); s.win(((4.7,-1.4),(10.1,-1.4)),t,1.1,3.8,5.5)
    s.win(((10.1,-1.4),(10.1,4.9)),0.5,1.1,1.0,3.0)
def refine(s):
    s.dormer(-12.2,-4.0,'S',6.6,w=1.2,h=1.5,depth=1.6); s.dormer(-6.4,-4.0,'S',6.6,w=1.2,h=1.5,depth=1.6)  # paired dormers
    s.dormer(-12.2,4.2,'N',6.6,w=1.2,h=1.5,depth=1.6); s.dormer(-6.4,4.2,'N',6.6,w=1.2,h=1.5,depth=1.6)
    s.dormer(0.4,-4.3,'S',5.9,w=1.1,h=1.4,depth=1.5)  # early-section dormer
    s.chimney(-5.2,0.1,7.5,10.1,w=0.95)  # linked interior chimney, south end of main
    s.chimney(3.6,0,6.5,9.2,w=0.9); s.chimney(8.8,1.7,6.2,8.7,w=0.8)
    s.band(-14.7,-3.9,-4.3,4.5,6.45,6.8,mat='trim',off=0.1)  # boxed cornice
    s.steps(((-14.7,-4.3),(-3.9,-4.3)),0.72,w=2.0,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1853 main block eave 6.8 m, ridge 9.8 m; early section lower; Overture height 6.12 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
