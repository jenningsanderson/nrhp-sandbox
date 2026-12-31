#!/usr/bin/env python3
"""Phillips, Thomas, Mill Complex (708 and 712 Nottingham Rd., Newark).
Evidence: NPS Text (White Clay Creek Hundred MRA N-6757) + Photos pp.1,3,5 houses, p.7 mill viewed. Complex = mill owner's house, miller's house, grist mill (1795, extended late 19th c.); modelled building is the matched mill only, houses flagged not modelled. Mill: banked two-and-a-half-story gable-roofed, uncoursed rubble fieldstone basement/first floor, weatherboarded frame second story/attic, randomly placed windows/doors, 6/9 sash first/second floors, 6/6 attic, two deeply set Dutch doors one at each endwall, iron overshot waterwheel enclosed in board-and-batten lean-to at western end of northwest elevation (footprint north lean-to strip).
MATCH: top candidate, name 'Thomas Phillips Mill', score 34.9, dist 18.6 m, 221 m2; unnamed 753 m2 candidate is a merged/oversize footprint NW, house candidates are the separate residences, all rejected for the mill model. Anchor unverified.
Frame u at 2.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001403"; NAME="Phillips, Thomas, Mill Complex"; GERS="b046793b-2a8f-472f-8017-7f601136ed6e"
ANG=2.7; EAVE=7.2; TOTAL=10.6
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.7771382125, 39.69134785)
FOOTPRINTS=[
 {'gersId': 'b046793b-2a8f-472f-8017-7f601136ed6e', 'version': 2, 'outline': [[-75.7772401, 39.6913697], [-75.7772326, 39.6912507], [-75.7770523, 39.6912574], [-75.7770598, 39.6913764], [-75.7770817, 39.6913756], [-75.7770828, 39.6913922], [-75.7771787, 39.6913887], [-75.7771777, 39.6913721], [-75.7772401, 39.6913697]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000f2a8424dbef152c0017965cd7ed84340a598cd2dbef152c026eb26e77ad8434005f29139bbf152c01a0f5b1f7bd8434053020759bbf152c0f59c99057fd843407cf4e1b4bbf152c04ea0e3fe7ed843402f127fb9bbf152c0d1da238a7fd8434075e9ba4bbdf152c077a9c76c7fd843408d2b8947bdf152c0f56e87e17ed84340f2a8424dbef152c0017965cd7ed84340",-75.7771382125,39.69134785)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.8,7.1,-10.55,4.85,0,0.4,mat='trim')               # banked stone plinth
    s.walls(-8.6,6.88,-10.35,2.84,0,2.75,mat='trim')           # stage-5: rubble fieldstone lower level, correct lower height (Photo p.7); 'trim' recoloured warm stone in main(), distinct from pale metal roof
    s.walls(-8.6,6.88,-10.35,2.84,2.75,7.2)                    # weatherboarded frame second story (taller, per photo)
    s.roof_gable(-8.6,6.88,-10.35,2.84,7.2,10.6,axis="u",over=0.4)  # steep gable, attic above
    s.walls(-3.25,4.97,2.84,4.67,0,3.1,mat='wall')             # board-and-batten waterwheel lean-to, north
    s.roof_shed_v(-3.25,4.97,2.84,4.67,3.85,3.05,over=0.25)
def openings(s):
    west=((-8.6,2.84),(-8.6,-10.35)); east=((6.88,-10.35),(6.88,2.84))
    for seg in (west,east):
        s.win(seg,0.45,1.25,0.25,2.6,"door")                    # deeply set Dutch door, each endwall
        s.win(seg,0.72,0.85,1.15,2.55); s.win(seg,0.35,0.85,4.3,6.2); s.win(seg,0.65,0.85,4.3,6.2)
        s.win(seg,0.5,0.75,7.9,9.3)                             # attic 6/6
    south=((6.88,-10.35),(-8.6,-10.35)); north=((-8.6,2.84),(6.88,2.84))
    for u in (-6.0,-1.0,3.8):
        s.win(south,(6.88-u)/15.48,0.85,1.15,2.55); s.win(south,(6.88-u)/15.48,0.85,4.4,6.3)
    for u in (-6.2,5.8): s.win(north,(u+8.6)/15.48,0.8,4.4,6.2)  # random placement, lean-to covers centre
    s.win(((-3.25,4.67),(4.97,4.67)),0.5,1.1,0.2,2.4,"door")   # lean-to access (inferred)
def refine(s):
    s.band(-8.6,6.88,-10.35,2.84,2.62,2.88,mat='trim',off=0.1)  # stone/frame transition course at corrected stone top
    s.band(-8.6,6.88,-10.35,2.84,6.95,7.22,mat='wall',off=0.1)  # eave course (frame, not stone)
    for u in (-8.6,6.88):                                       # quoin emphasis at original-block seam ends
        for v in (-10.35,2.84): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,2.75,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Banked 2.5-story mill: eave 7.2 m, ridge 10.6 m from Photo p.7 proportions; Overture height 5.73 m is below ridge, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    # stage-5: 'trim' bucket carries the rubble-fieldstone lower level,
    # plinth, quoins and transition course; recolour it warm brown-grey
    # stone, clearly distinct from the pale cool metal roof (ROOF).
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.54,0.47,0.39,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
