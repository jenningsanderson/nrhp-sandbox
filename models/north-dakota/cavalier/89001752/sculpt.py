#!/usr/bin/env python3
"""US Post Office-Langdon (1937-39), 323 Eighth Ave, NE corner Fourth St.
Evidence read/viewed: Section 7 + Photos PDF pp.1-4 (1989 front/rear):
Starved Classicism, fireproof concrete/hollow tile/steel, red matte face
brick American bond, wood window trim, limestone lintels/sills/parapet
coping, concrete front steps, composition flat roof, skylight filled 1980s,
small metal utility building rear (not modelled), set back from Eighth Ave
(facing south) and Fourth St (west), driveway east side to rear parking,
mailing vestibule/loading platform rear north ell. Photos: five-bay south
front, centre entry with surround + steps/rail, tall multi-pane windows with
light lintels, four windows west side, rear windows + loading canopy east
rear, tall brick chimney NE. Match: nearest footprint 8.6m, score 31.4,
224.0m2; larger eastern neighbour across driveway rejected (driveway east
per text). Anchor = ring vertex-mean. Frame u east, v north; front south.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; separate judge follows)."""
import math, sys
from pathlib import Path
REF="89001752"; NAME='US Post Office--Langdon'; GERS="5aab8ef7-7084-431c-893f-44b3875214ba"
ANG=0; EAVE=4.6; TOTAL=6.8
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-98.36944765,48.7614151)
FOOTPRINTS=[
 {"gersId": "5aab8ef7-7084-431c-893f-44b3875214ba", "version": 2, "outline": [[-98.3693562, 48.76149], [-98.3695395, 48.7614898], [-98.3695391, 48.7613402], [-98.3693558, 48.7613404], [-98.3693562, 48.76149]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cae42f88a39758c0931d1b817861484022c50089a69758c0699e6d7f78614840f8455387a69758c0a7107e9873614840a0658286a39758c0d18f2b9a73614840cae42f88a39758c0931d1b8178614840",-98.36944765,48.7614151)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-6.75,6.75,-8.25,8.25,0,4.6)               # red brick single-story block
    s.box(-6.95,6.95,-8.45,8.45,4.6,5.0,mat="wall")    # parapet, limestone coping line
    s.box(-6.4,6.4,-7.9,7.9,4.95,5.08,mat="roof")      # composition flat roof
    s.walls(1.5,6.75,8.25,10.0,0,3.2)                  # rear mailing vestibule/loading ell
    s.box(0.8,7.6,9.6,12.2,3.25,3.5,mat="roof")        # rear loading canopy (Photo rear)
def identity(s):
    for u in (-5.0,-2.5,2.5,5.0):                      # south front tall windows
        s.win(((-6.75,-8.25),(6.75,-8.25)),(u+6.75)/13.5,1.35,1.15,3.85)
    s.win(((-6.75,-8.25),(6.75,-8.25)),0.5,1.7,0.35,3.55,"door")  # centre entry
    for v in (-5.5,-2.0,1.5,5.0):                      # west side four windows
        s.win(((-6.75,-8.25),(-6.75,8.25)),(v+8.25)/16.5,1.25,1.15,3.85)
    for v in (-5.5,-1.5,2.5):                          # east side windows
        s.win(((6.75,8.25),(6.75,-8.25)),(8.25-v)/16.5,1.25,1.15,3.85)
    for u in (-5.0,-2.5,0):                            # rear windows
        s.win(((6.75,8.25),(-6.75,8.25)),(6.75-u)/13.5,1.25,1.15,3.85)
    s.win(((6.75,10.0),(1.5,10.0)),0.5,2.2,0.35,3.0,"door")  # loading platform door
def finish(s):
    s.band(-6.75,6.75,-8.25,8.25,4.35,4.62,mat="trim",off=0.08)  # limestone lintel/coping band
    s.band(-6.75,6.75,-8.25,8.25,0.95,1.18,mat="trim",off=0.06)  # sill band
    s.box(-1.7,1.7,-8.5,-8.28,3.75,4.3,mat="trim")     # entry surround/sign panel
    s.chimney(5.6,7.2,5.0,6.8,0.8,mat="wall")          # tall rear brick chimney
    for u in (1.2,4.2,7.2):
        s.column(u,11.9,0,3.25,0.09,mat="trim")        # canopy posts
    s.steps(((-6.75,-8.25),(6.75,-8.25)),0.5,w=2.6,top=0.4,n=3)
    s.rail(((-1.5,-9.15),(-1.5,-8.25)),0.4,1.25,n=3)
    s.rail(((1.5,-8.25),(1.5,-9.15)),0.4,1.25,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single-story Starved Classicism: parapet 4.6-5.0m, rear chimney 6.8m from 1989 photos; Overture height 3.37m is a mean. Footprint 13.5x16.5m.',photo_credit='NRHP nomination Photos PDF (USPS, 1989)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
