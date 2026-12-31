#!/usr/bin/env python3
"""Koon House #2 (99001248), 2959 AR 167, Sheridan, Grant County, Arkansas.
Evidence: NPS nomination Text PDF Section 7 read + exterior photo(s) viewed in Text PDF
(Photos PDF is a 1924-byte placeholder, not digitized separately). Koon House #2: single-story intersecting-gable vertical-log residence, irregular plan with carport on northern elevation and gable projection from southern elevation, gable-roof porch anchoring eastern/front elevation sheltering pair of three-over-one windows and two single-leaf entrances, group of three three-over-one windows in north-extending gable wall, small brick chimney at intersection of southern gable with main east-west gable, asphalt shingle roof, concrete-block piers. Photo viewed from south (Text PDF p.12): long log house, carport and shed explaining oversize merged footprint.
MATCH: ASSUMPTIVE identity_held + merged/complex: score 29.5 (<34), nearest dist 10.5m (<=25m) on AR 167 matching 2959 AR 167, area 274.2m2 far oversize for the log house - footprint evidently merges house+carport+shed (photo); margin 29.5. Sculpted as house massing within merged outline, footprint fit expected low. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, v north-ish; explicit hand dimensions, no generator."""
import math, sys
from pathlib import Path
REF="99001248"; NAME="Koon House #2"; GERS="59181e16-9e9b-4359-b107-662258a7197e"
ANG=0.0; EAVE=2.9; TOTAL=4.7
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.48, 0.3, 0.24, 1]; TEXTURE="vertical log"
ANCHOR=(-92.39975250,34.26779938)
FOOTPRINTS=[{'gersId': '59181e16-9e9b-4359-b107-662258a7197e', 'version': 4, 'outline': [[-92.39973, 34.267697], [-92.399729, 34.267746], [-92.399681, 34.267746], [-92.39968, 34.267912], [-92.399751, 34.267913], [-92.399752, 34.267842], [-92.399848, 34.267842], [-92.399849, 34.267697], [-92.39973, 34.267697]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ba4e232d951957c0601e32e543224140d190f128951957c042d13c804522414049f59d5f941957c042d13c804522414061376c5b941957c05d1abff04a224140c5e23785951957c02d9622f94a224140aea06989951957c0643f8ba548224140bfd7101c971957c0643f8ba548224140a7954220971957c0601e32e543224140ba4e232d951957c0601e32e543224140",-92.39975250,34.26779938)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing within merged outline - main E-W northern block + southern gable section + carport
    s.walls(-8.9,6.7,-1.0,7.5,0,EAVE); s.walls(-8.9,2.2,-11.3,-1.0,0,EAVE)
    s.roof_gable(-8.9,6.7,-1.0,7.5,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(-8.9,2.2,-11.3,1.5,EAVE,4.45,axis='v',over=0.35)
    s.band(-8.9,6.7,-11.3,7.5,0,0.45,mat='accent',off=0.03)
    # Stage 2: openings - east front porch pair+doors, south pair, north windows
    E=((6.7,-1.0),(6.7,7.5)); S=((2.2,-11.3),(-8.9,-11.3)); N=((-8.9,7.5),(6.7,7.5)); W=((-8.9,7.5),(-8.9,-11.3))
    s.win(E,0.35,1.6,0.95,2.5); s.win(E,0.68,1.0,0.3,2.45,'door')
    for t in (0.35,0.65): s.win(S,t,1.05,0.95,2.5)
    for t in (0.25,0.5,0.75): s.win(N,t,1.05,0.95,2.5)
    for t in (0.3,0.55,0.8): s.win(W,t,1.0,0.95,2.5)
    # Stage 3: east gable porch, north carport, chimney at gable intersection
    s.roof_gable(4.6,7.6,0.6,4.6,2.95,4.15,axis='u',over=0.3)
    for v in (0.95,4.25): s.column(7.3,v,0.3,2.95,0.11)
    s.box(4.6,7.6,0.6,4.6,0,0.3,mat='trim')
    s.box(-8.9,-2.0,7.5,11.8,2.55,2.75,mat='roof')
    for u in (-8.5,-5.4,-2.4): s.column(u,11.45,0,2.55,0.11)
    s.chimney(-3.3,0.4,3.9,5.15,0.6,mat='accent')
    s.steps(E,0.68,w=1.5,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.7m from nomination form/photo proportion; Overture height 3.19m noted.",photo_credit="NRHP nomination Text PDF photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
