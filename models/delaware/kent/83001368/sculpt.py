#!/usr/bin/env python3
"""N. C. Downs House (SR 1412, Kenton).
Evidence: Text K-1636: c.1820 '3-bay, 2-story brick', Flemish facade common-bond other walls, corbelled brick cornice, interior gable-end chimneys, four added dormers two each roof face, central pent roof evidence facade, first floor 6/9 second 6/6, recessed door transom; 1-1/2-story frame kitchen wing west gable end 3-bay central door interior chimney brick foundation weatherboard under asbestos, small 1-story wing attached, short rear wing central. Photo SE: whitewashed brick main, two facade dormers, frame wing left, gable attic windows.
MATCH: TOP candidate chosen: named 'N. C. Downs House' OSM score48.3 dist91.5m area104.4m2, 13.6x7.6m rectangle east toward Road 1412; unnamed 48f9bbf9 108.0m2 west is likely duplicate/neighbour outline. Rectangle merges main+west wing; rear wing not in outline. Identity high (name), split inferred.
Frame u at 11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001368"; NAME="N. C. Downs House"; GERS="e4ce10c4-fb91-4e64-8b79-1a1624bcb181"
ANG=11; EAVE=6.0; TOTAL=9.7
WALL=[0.88, 0.82, 0.75, 1]  # stage-5: whitewashed brick (photo), brick texture retained
ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.69968834, 39.23522488)
FOOTPRINTS=[
 {'gersId': 'e4ce10c4-fb91-4e64-8b79-1a1624bcb181', 'version': 1, 'outline': [[-75.6996195, 39.2352071], [-75.6996364, 39.2352748], [-75.6997916, 39.2352516], [-75.6997747, 39.2351838], [-75.6996195, 39.2352071]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003509de90c6ec52c0bc2429441b9e4340d645c0d7c6ec52c056c9117c1d9e4340fe00b562c9ec52c0742a74b91c9e43405ec4d21bc9ec52c046c6b4801a9e43403509de90c6ec52c0bc2429441b9e4340",-75.69968834,39.23522488)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-2.6,5.6,-3.2,4.7,0,0.4,mat='roof'); s.box(-8.3,-2.4,-2.3,4.7,0,0.4,mat='roof')  # tight brick foundations
    s.walls(-2.5,5.5,-3.1,4.6,0,6.0); s.roof_gable(-2.5,5.5,-3.1,4.6,6.0,9.0,axis="u",over=0.35)
    s.walls(-8.2,-2.5,-2.2,4.6,0,4.2,mat='trim'); s.roof_gable(-8.2,-2.5,-2.2,4.6,4.2,6.4,axis="u",over=0.3,gable='trim')  # frame kitchen wing, pale weatherboard not brick
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((5.5,-3.1),(-2.5,-3.1),[0.19,0.81],1.0,0.9,3.0); W((5.5,-3.1),(-2.5,-3.1),[0.19,0.5,0.81],0.95,3.9,5.7)
    W((5.5,-3.1),(-2.5,-3.1),[0.5],1.1,0.4,3.0,"door")
    W((-2.5,-2.2),(-8.2,-2.2),[0.2,0.8],0.9,0.9,2.7); W((-2.5,-2.2),(-8.2,-2.2),[0.5],1.0,0.4,2.7,"door")
    W((5.5,-3.1),(5.5,4.6),[0.35,0.65],0.75,4.6,6.2)
    W((-2.5,4.6),(5.5,4.6),[0.25,0.75],0.95,0.9,2.9); W((-8.2,4.6),(-2.5,4.6),[0.35,0.7],0.85,0.9,2.6)
def refine(s):
    s.band(-2.5,5.5,-3.1,4.6,5.7,6.0,mat='wall',off=0.11)
    s.dormer(-0.6,-3.1,"S",5.75,w=1.2,h=1.4,depth=2.1); s.dormer(3.6,-3.1,"S",5.75,w=1.2,h=1.4,depth=2.1)
    s.dormer(-0.6,4.6,"N",5.75,w=1.2,h=1.4,depth=2.1); s.dormer(3.6,4.6,"N",5.75,w=1.2,h=1.4,depth=2.1)
    # stage-5: lost central pent roof NOT rebuilt (nomination records only evidence of it; photo shows none)
    s.chimney(5.0,0.75,7.6,9.7,w=0.95,mat='wall'); s.chimney(-2.0,0.75,7.6,9.5,w=0.9,mat='wall')
    s.chimney(-7.6,1.2,5.4,7.2,w=0.8,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.0/ridge 9.0m, wing eave 4.2/ridge 6.4m, chimneys 9.7m from Photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
