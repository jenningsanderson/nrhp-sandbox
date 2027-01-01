#!/usr/bin/env python3
"""Church of St. Francis Xavier--Catholic (85001753), 13th St., N. and Montana Ave., Benson.
Evidence: 1917 Masqueray Renaissance church, tan Hebron brick + gray Bedford limestone, Latin cross plan, west facade projecting narthex with three-bay Tuscan portico (four engaged columns, entablature, balustrade), bullseye window, three entrances, square two-story tower with arched openings, corner pedestals/urns/balustrade, polygonal metal dome on octagonal base + cross, large round-arched stained windows, transepts, gabled parapets. Photos viewed.
MATCH: GERS 95594c6c-2719-4510-a815-553fc7544e0d v4 score 39.0 dist 1.0m area 1119.5m2 sources ['OpenStreetMap', 'Microsoft ML Buildings'] evidence ['dist 1.0m']. awaiting judge; footprint 1119m2 includes transept/ML inflation, church modelled to Latin-cross plan within it
Anchor = footprint ring vertex-mean (-95.59769672,45.31823121), never NRHP point [-95.59792375799998, 45.31829879000003].
Frame: u at -22.6deg, modelled bounds u -18..18 v -8..8 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001753"; NAME="Church of St. Francis Xavier--Catholic"; GERS="95594c6c-2719-4510-a815-553fc7544e0d"
ANG=-22.6; EAVE=9.0; TOTAL=28.0
U0,U1,V0,V1=-18,18,-8,8
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.82, 0.79, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.59769672,45.31823121)
FOOTPRINTS=[{'gersId': '95594c6c-2719-4510-a815-553fc7544e0d', 'version': 4, 'outline': [[-95.5976119, 45.3183732], [-95.5978275, 45.3184368], [-95.5979742, 45.3181908], [-95.5978618, 45.3181576], [-95.5978817, 45.3181242], [-95.5976471, 45.318055], [-95.5976049, 45.3181258], [-95.5975495, 45.3181095], [-95.5974109, 45.3183421], [-95.5975977, 45.3183971], [-95.5976119, 45.3183732]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d48cfb453fe657c021f6f873c0a84640904946ce42e657c0e4eb7c89c2a846408336943545e657c0adf1e379baa84640c6a1235e43e657c0a77c6363b9a846401f189bb143e657c07888354bb8a8464027439fd93fe657c026aab706b6a846407a5b9f283fe657c0c581a158b8a846406f0f42403ee657c00186e5cfb7a846408871edfa3be657c05138166fbfa846408c6a6c0a3fe657c014d2753cc1a84640d48cfb453fe657c021f6f873c0a84640",-95.59769672,45.31823121)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,13.2,axis='u',over=0.35)
    s.walls(5,11.5,-11.5,11.5,0,EAVE); s.roof_gable(5,11.5,-11.5,11.5,EAVE,13.2,axis='v',over=0.35)
    s.walls(-20.6,U0,-7,7,0,8.2)
    s.walls(-19.2,-14.2,-3.6,3.6,11.5,18.5); s.walls(-18.4,-15.0,-2.8,2.8,18.5,22.5)
    s.cyl(-16.7,0,2.9,22.5,23.4,mat='trim',seg=8); s.cone(-16.7,0,3.1,23.4,27.2,seg=8)
    # Stage 2: openings/features
    W=((-20.6,7),(-20.6,-7)); S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1))
    for t in (0.22,0.5,0.78):
        s.win(W,t,1.7,0.4,3.8,'door' if t!=0.5 else 'arch')
    s.win(W,0.5,1.7,5.6,7.4,'disc')
    for t in (0.18,0.38,0.58):
        s.win(S,t,1.7,2.2,7.6,'arch'); s.win(N,t,1.7,2.2,7.6,'arch')
    for seg in (((5,-11.5),(11.5,-11.5)),((11.5,11.5),(5,11.5))):
        s.win(seg,0.5,2.2,2.4,8.0,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,2.0,2.6,8.0,'arch')
    for seg in (((-19.2,3.6),(-14.2,3.6)),((-14.2,-3.6),(-19.2,-3.6)),((-19.2,3.6),(-19.2,-3.6))):
        for t in (0.28,0.5,0.72):
            s.win(seg,t,0.75,13.2,17.2,'arch')
    for seg in (((-18.4,2.8),(-15.0,2.8)),((-15.0,-2.8),(-18.4,-2.8))):
        for t in (0.36,0.64):
            s.win(seg,t,0.7,19.4,21.9,'arch')
    # Stage 3: materials/refinement
    for v in (-6,-2,2,6):
        s.column(-21.1,v,0,6.4,0.34,mat='trim')
    s.box(-21.5,-20.2,-7.4,7.4,6.4,7.3,mat='trim')
    s.rail(((-21.3,-7.2),(-21.3,7.2)),7.3,8.15,n=15)
    s.band(-19.2,-14.2,-3.6,3.6,17.9,18.5,mat='trim',off=0.09)
    s.column(-16.7,0,27.0,28.6,0.06,mat='trim')
    s.box(-17.25,-16.15,-0.06,0.06,28.05,28.18,mat='trim')
    s.steps(W,0.5,w=9.0,top=0.8,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m, nave ridge 13.2m, dome+cross ~28.6m from photo proportion (tower dominates facade).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
