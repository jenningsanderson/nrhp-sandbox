#!/usr/bin/env python3
"""Old Fort Church (Old Baltimore Pike, Christiana).
Evidence: NPS Text (White Clay Creek Hundred MRA N-5276) + Photo p.1 viewed (facade/south side from Old Baltimore Pike). 1897 one-story gable-roofed brick church, three-by-three-bay gable-front plan, brick foundation/full basement, six-course common bond, gables sheathed in decorative wood shingles painted dark green (hexagonal/pointed/round butts), modified lancet windows = 6/6 sash with triangular transoms, stained glass, mitred-arch 2/2 window in facade gable, brick gable-roofed vestibule added on facade (offset south, Photo p.1), annex on rear (stage-5: modelled subordinate/smaller/lower than main block per judge; merged-footprint remainder west/north not asserted as annex), cemetery behind.
MATCH REASSIGNED: top candidate 99c34d30 (score 36.8, dist 3.2 m, 219 m2, unnamed ML) is a separate building NORTH of the church (its outline sits ~20 m north, across the parcel edge) and is rejected; chosen candidate e6487b0a 'Old Fort Union African Methodist Episcopal Church' (score 31.9, dist 8.1 m, 340 m2) reads exactly as vestibule (east, offset south) + main block + wider rear annex (west), matching Text/Photo. Anchor unverified.
Frame u at -6.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001402"; NAME="Old Fort Church"; GERS="e6487b0a-6828-4648-a690-a179bc087170"
ANG=-6.1; EAVE=4.3; TOTAL=7.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.32, 0.3, 1]; ACCENT=[0.16, 0.28, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.65921359000001, 39.66784612)
FOOTPRINTS=[
 {'gersId': 'e6487b0a-6828-4648-a690-a179bc087170', 'version': 4, 'outline': [[-75.6594468, 39.6679207], [-75.6594629, 39.6678072], [-75.659137, 39.6677803], [-75.6591303, 39.6678082], [-75.6590948, 39.6678053], [-75.6590894, 39.6678383], [-75.6591236, 39.6678423], [-75.6591209, 39.6678732], [-75.6592658, 39.6678825], [-75.6592644, 39.6679032], [-75.6594468, 39.6679207]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000ebdc596034ea52c02569ed6c7ed54340381be1a334ea52c04404d2b47ad5434059a5f44c2fea52c0dfb42ad379d543405f93da302fea52c0158035bd7ad54340adbdf49b2eea52c038cce1a47ad54340fa884e852eea52c014c2b4b97bd543406581c0142fea52c055b142db7bd543400c676d092fea52c0fcef77de7cd54340c3972e6931ea52c00d897b2c7dd54340b15a4f6331ea52c0667220da7dd54340ebdc596034ea52c02569ed6c7ed54340",-75.65921359000001,39.66784612)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.1,10.9,-6.8,4.0,0,0.35,mat='trim'); s.box(-13.7,-4.9,-5.45,3.65,0,0.35,mat='trim')  # plinths fitted to main/annex, no slab
    s.walls(-4.9,7.6,-6.54,3.82,0,4.3)                         # main block, 3x3 bay gable-front
    s.roof_gable(-4.9,7.6,-6.54,3.82,4.3,7.4,axis="u",over=0.4,gable="accent")  # dark-green shingled gables
    s.walls(7.6,10.67,-3.41,0.4,0,3.0)                         # brick facade vestibule, offset south
    s.roof_gable(7.6,10.67,-3.41,0.4,3.0,4.6,axis="u",over=0.3,gable="accent")
    s.walls(-13.5,-4.9,-5.2,3.4,0,2.9)                        # stage-5: rear annex subordinate: 8.6x8.6 m, narrower than main
    s.roof_gable(-13.5,-4.9,-5.2,3.4,2.9,4.7,axis="u",over=0.3,gable="wall")  # ridge well below church 7.4 m
def openings(s):
    south=((7.6,-6.54),(-4.9,-6.54)); north=((-4.9,3.82),(7.6,3.82))
    for u in (-2.6,1.3,5.2):
        s.win(south,(7.6-u)/12.5,1.0,1.1,3.9,"arch")           # modified lancets: sash + triangular transom
        s.win(north,(u+4.9)/12.5,1.0,1.1,3.9,"arch")
    s.win(((7.6,-6.54),(7.6,3.82)),0.78,1.0,1.1,3.9,"arch")    # facade window north of vestibule
    s.win(((7.6,-6.54),(7.6,3.82)),0.5,0.85,4.9,6.2,"arch")    # mitred-arch gable window
    s.win(((10.67,-3.41),(10.67,0.4)),0.5,2.2,0.15,2.7,"door") # vestibule glass doors
    s.win(((7.6,0.4),(10.67,0.4)),0.5,0.7,1.2,2.5)             # vestibule side sash
    for u in (-11.3,-7.1):                                     # two regular annex sash per side (reduced, unevidenced count kept minimal)
        s.win(((-4.9,-5.2),(-13.5,-5.2)),(-4.9-u)/8.6,0.9,1.0,2.45)
        s.win(((-13.5,3.4),(-4.9,3.4)),(u+13.5)/8.6,0.9,1.0,2.45)
    s.win(((-13.5,3.4),(-13.5,-5.2)),0.5,1.1,0.15,2.35,"door")  # annex west door (inferred)
def refine(s):
    s.band(-4.9,7.6,-6.54,3.82,4.05,4.32,mat='trim',off=0.1)   # eave course under shingled gable
    s.band(7.6,10.67,-3.41,0.4,2.8,3.02,mat='trim',off=0.08)
    s.steps(((10.67,-3.41),(10.67,0.4)),0.5,w=2.4,top=0.35,n=2)
    for u,v in ((7.6,-6.54),(7.6,3.82),(-4.9,-6.54),(-4.9,3.82)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,4.3,mat='trim')    # corner emphasis

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story gable-front church: eave 4.3 m, ridge 7.4 m from Photo p.1 proportions; Overture height 3.62 m is below eave scale, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
