#!/usr/bin/env python3
"""Baldwin's Arcade (1881), Steele Ave & 3rd St, Hope.
Evidence read/viewed: nomination Section 7 description + Photos PDF pp.1-3:
rectangular balloon-framed two-story, gabled roof, false front; south facade
48'3in, depth 71'2in; two storefronts flanking central double-doored entry to
second floor, recessed tapering entries between glass display windows, chevron
beveled-siding panels below; covered walkway/arcade REMOVED (not modelled);
false front clapboard 4in to weather, paired brackets, wood cornice, five
equidistant second-floor windows, semicircle + flanking consoles crowning;
sides clapboard (west later simulated-brick metal), equidistant double-hung
second-floor windows; present shingled roof single gable. Photo 1 SE corner:
stepped false front, storefronts, two chimneys on east roof slope.
Match: point-in-footprint, named 'Steele County Historical Society', 343.2m2.
Anchor = footprint ring vertex-mean. Frame u east, v north; front south (-v).
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; separate judge follows)."""
import math, sys
from pathlib import Path
REF="75001306"; NAME="Baldwin's Arcade"; GERS="25e4cc19-58b7-4516-85c9-391d40c008a8"
ANG=0; EAVE=7.6; TOTAL=10.2
WALL=[0.92, 0.89, 0.82, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.15, 0.18, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-97.72125700000001,47.32249645)
FOOTPRINTS=[
 {"gersId": "25e4cc19-58b7-4516-85c9-391d40c008a8", "version": 2, "outline": [[-97.7211544, 47.322596], [-97.7213596, 47.322596], [-97.7213596, 47.3223969], [-97.7211544, 47.3223969], [-97.7211544, 47.322596]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000075d7c864276e58c003e962d34aa94740f6a974c12a6e58c003e962d34aa94740f6a974c12a6e58c078ea364d44a9474075d7c864276e58c078ea364d44a9474075d7c864276e58c003e962d34aa94740",-97.72125700000001,47.32249645)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-7.7,7.7,-11,11,0,7.6)                     # two-story balloon frame
    s.roof_gable(-7.7,7.7,-10.4,11,7.6,9.8,axis="v",over=0.35)  # shingled gable, ridge N-S
    s.box(-7.7,7.7,-11.25,-10.75,7.6,9.3,mat="wall")   # false front concealing gable
    s.box(-3.6,3.6,-11.25,-10.75,9.3,10.2,mat="wall")  # stepped raised centre (Photo 1)
def identity(s):
    # south storefronts: display windows + recessed entries, central double door
    for u in (-6.2,-3.4,3.4,6.2):
        s.win(((-7.7,-11),(7.7,-11)),(u+7.7)/15.4,2.2,0.7,3.4)
        s.box(u-1.1,u+1.1,-11.12,-11.0,0.15,0.65,mat="accent")  # chevron panel bulkhead
    for u in (-4.8,4.8):
        s.win(((-7.7,-11),(7.7,-11)),(u+7.7)/15.4,1.1,0.15,3.2,"door")
    s.win(((-7.7,-11),(7.7,-11)),0.5,1.8,0.15,3.3,"door")       # central entry to 2nd floor
    for u in (-6.0,-3.0,0.0,3.0,6.0):                          # five equidistant windows
        s.win(((-7.7,-11),(7.7,-11)),(u+7.7)/15.4,0.95,4.7,6.9)
    for v in (-7.5,-3.5,0.5,4.5,8.5):                          # side double-hung, 2nd floor
        s.win(((7.7,11),(7.7,-11)),(11-v)/22,0.95,4.7,6.9)
        s.win(((-7.7,-11),(-7.7,11)),(v+11)/22,0.95,4.7,6.9)
    for u in (-4.5,0.0,4.5):                                   # rear windows
        s.win(((7.7,11),(-7.7,11)),(7.7-u)/15.4,0.95,4.7,6.9)
    s.win(((7.7,11),(-7.7,11)),0.5,1.1,0.15,2.6,"door")
def finish(s):
    s.band(-7.7,7.7,-11.25,-10.75,9.05,9.35,mat="trim",off=0.1)  # false-front cornice
    s.brackets(((-7.7,-11.3),(7.7,-11.3)),9.05,n=12)            # paired brackets (approx)
    s.box(-1.4,1.4,-11.35,-11.15,9.35,10.05,mat="trim")         # semicircle crest panel
    s.box(-6.9,-5.9,-11.35,-11.15,9.3,9.85,mat="trim")          # flanking consoles
    s.box(5.9,6.9,-11.35,-11.15,9.3,9.85,mat="trim")
    s.band(-7.7,7.7,-11,11,3.55,3.85,mat="trim",off=0.07)       # storefront sign band line
    s.chimney(4.6,-2.0,8.6,10.3,0.55,mat="accent")              # Photo 1 chimneys
    s.chimney(4.6,5.0,8.6,10.3,0.55,mat="accent")
    s.steps(((-7.7,-11),(7.7,-11)),0.5,w=2.2,top=0.18,n=1)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/false-front top 10.2m from 1974-75 photos + two-story form; Overture height 4.64m is a mean, not ridge. Plan 15.4x22.0m footprint vs nomination 48'3in x 71'2in.",photo_credit='NRHP nomination Photos PDF (Steele County Historical Society)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
