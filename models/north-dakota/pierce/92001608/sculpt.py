#!/usr/bin/env python3
"""St Paul's Episcopal Church Rugby (1903 Late Gothic Revival, DeRemer), 404
DeSmet St. Section 7 + Photos #1-4 viewed: essentially one story raised basement
uneven site, plan ~34x57ft asymmetric, E-W nave, apse west hipped+gabled, two
side porches (vestibule/vestry) gabled entrances at side, large front-facing
nave gable east, steep gabled roof asphalt, local split fieldstone coursed ashlar
pink/grey/tan, wood shingle gable ends stained green, buttress-extended corners,
pointed-arch stained glass apse/porches/front, rectangular recessed nave windows
five bays fitted to eaves, basement windows five sets S full height, small
hipped wood-shingle basement entrance south, cross on front gable.
Match: assumptive reassignment by plan size/address (312 2nd Ave SW coords at W edge); merged NW candidate rejected oversize. Chosen e060b32f-3f3b-4989-a1c0-518a4d192612 v2 score 16.5 23.5m 264.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: split-fieldstone colour/stone texture + wall factor, green shingle gable ends (accent), regular five-bay nave+basement rhythm, stone (not blue) basement band."""
import sys
from pathlib import Path
REF="92001608"; NAME="St. Paul's Episcopal Church"; GERS="e060b32f-3f3b-4989-a1c0-518a4d192612"
ANG=0; EAVE=4.8; TOTAL=9.6
WALL=[0.58, 0.5, 0.43, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.27, 0.42, 0.33, 1]; TEXTURE="stone"
ANCHOR=(-99.99849223333335,48.3659763)
FOOTPRINTS=[
 {"gersId": "e060b32f-3f3b-4989-a1c0-518a4d192612", "version": 2, "outline": [[-99.9983847, 48.3659702], [-99.9983847, 48.3660526], [-99.9986355, 48.3660526], [-99.9986355, 48.3659061], [-99.9984565, 48.3659061], [-99.9984565, 48.3659702], [-99.9983847, 48.3659702]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ead4f088e5ff58c0c1278c1cd82e4840ead4f088e5ff58c0d2cec4cfda2e4840fa47dfa4e9ff58c0d2cec4cfda2e4840fa47dfa4e9ff58c01574d602d62e4840a27e17b6e6ff58c01574d602d62e4840a27e17b6e6ff58c0c1278c1cd82e4840ead4f088e5ff58c0c1278c1cd82e4840",-99.99849223333335,48.3659763)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-10.6,8.0,-0.7,8.4,0,4.8)                   # nave E-W, front gable E
    s.roof_gable(-10.6,8.0,-0.7,8.4,4.8,9.6,axis="u",over=0.5)
    s.walls(-10.6,-6.4,-0.7,8.4,0,4.4)                  # W apse block
    s.roof_hip(-10.6,-6.4,-0.7,8.4,4.4,7.8,2.0,over=0.4)
    s.walls(-6.0,2.6,-7.8,-0.7,0,3.9)                   # side porches S in footprint
    s.roof_gable(-6.0,2.6,-7.8,-0.7,3.9,6.4,axis="v",over=0.4)
    s.walls(2.6,5.2,-4.2,-0.7,0,3.2)                    # basement entrance enclosure
    s.roof_hip(2.6,5.2,-4.2,-0.7,3.2,4.4,1.0,over=0.3)
    s.band(-10.6,8.0,-0.7,8.4,0,1.6,mat="trim",off=0.05)     # raised stone basement (not blue)

def identity(s):
    s.win(((8.0,-0.7),(8.0,8.4)),0.5,2.2,2.4,7.6,"gothic")   # front pointed-arch window
    s.win(((8.0,-0.7),(8.0,8.4)),0.5,1.5,0.3,2.8,"door")
    for u in (-6.0,-3.0,0.0,3.0,6.0):                   # nave five regular bays N/S
        s.win(((-10.6,8.4),(8.0,8.4)),(u+10.6)/18.6,1.3,2.35,4.6)
        s.win(((8.0,-0.7),(-10.6,-0.7)),(8.0-u)/18.6,1.3,2.35,4.6)
        s.win(((8.0,-0.7),(-10.6,-0.7)),(8.0-u)/18.6,1.1,0.35,1.65)  # basement under each bay
        s.win(((-10.6,8.4),(8.0,8.4)),(u+10.6)/18.6,1.1,0.35,1.65)
    s.win(((-10.6,8.4),(-10.6,-0.7)),0.5,1.9,2.2,6.2,"gothic") # apse window W
    s.win(((-6.0,-7.8),(2.6,-7.8)),0.32,1.6,1.4,4.8,"gothic")  # porch windows S
    s.win(((-6.0,-7.8),(2.6,-7.8)),0.72,1.6,1.4,4.8,"gothic")
    s.win(((2.6,-7.8),(2.6,-0.7)),0.5,1.2,0.3,2.7,"door")      # porch side entrance

def finish(s):
    for x,y in ((8.0,-0.7),(8.0,8.4),(-10.6,-0.7),(-10.6,8.4)):  # buttress corners
        s.box(x-0.45,x+0.45,y-0.45,y+0.45,0,4.9,mat="wall")
    s.box(7.85,8.15,3.78,3.92,8.9,10.1,mat="trim")      # front gable cross
    s.box(7.85,8.15,3.45,4.25,9.55,9.72,mat="trim")
    s.box(7.7,8.08,0.4,7.7,4.8,7.0,mat="accent")     # green wood-shingle gable end
    s.box(-10.75,-10.45,0.4,7.7,4.8,6.4,mat="accent") # green shingle apse gable
    s.steps(((2.6,-7.8),(2.6,-0.7)),0.5,w=2.0,top=0.5,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Raised basement+one story eave 4.8m/steep gable 9.6m from photos; plan 34x57ft in 18.5x16.2m L footprint.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
