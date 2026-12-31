#!/usr/bin/env python3
"""St Paul's Lutheran Church (1917), Hazen vicinity. Section 7 + Photos 1-2 viewed: rectangular wood church 40x28ft, 12ft ceilings, entrance east up concrete stairs to double doors, 2 windows flanking front door, 4 windows north, 4 + vestry door south, apsidal bay west behind altar, 1/1 sash with fixed half-circle above each, narrow eaves gable returns, single-story steeple atop ridge east end, pyramidal roof + white cross, 4 louvered arches, vinyl siding mimicking wood, asphalt shingles, concrete foundation partial basement. Match: certain reassignment: nomination UTM 14/311588/5255906 converts onto this footprint 212m S of census point; 40x28ft church within oversize ML outline. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="05000625"; NAME="St. Paul's Lutheran Church"; GERS="b2a1f5b4-8aa2-417b-a7c9-ee1266d6e24e"
ANG=0; EAVE=4.8; TOTAL=11.5
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.25, 0.3, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-101.49853519999999,47.4293774)
FOOTPRINTS=[
 {"gersId": "b2a1f5b4-8aa2-417b-a7c9-ee1266d6e24e", "version": 4, "outline": [[-101.498638, 47.429341], [-101.498381, 47.429341], [-101.498381, 47.429432], [-101.498638, 47.429432], [-101.498638, 47.429341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bea25bafe95f59c07dea58a5f4b64740a8fc6b79e55f59c07dea58a5f4b64740a8fc6b79e55f59c08dedb5a0f7b64740bea25bafe95f59c08dedb5a0f7b64740bea25bafe95f59c07dea58a5f4b64740",-101.49853519999999,47.4293774)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-6.1,6.1,-4.3,4.3,0,4.8)
    s.cyl(-6.1,0,2.6,0,4.2,mat="wall",seg=12)    # west apsidal bay
    s.roof_gable(-6.1,6.1,-4.3,4.3,4.8,7.9,axis="u",over=0.35)
    s.walls(3.9,6.1,-1.1,1.1,6.2,9.0)            # steeple on ridge east end
    s.pyramid(5.0,0,1.5,1.5,9.0,11.0)
def identity(s):
    s.win(((6.1,-4.3),(6.1,4.3)),0.5,1.9,1.0,3.6,"door")       # east double doors
    for v in (-2.9,2.9): s.win(((6.1,-4.3),(6.1,4.3)),(v+4.3)/8.6,0.95,1.9,4.2,"arch")
    for u in (-4.2,-1.4,1.4,4.2):
        s.win(((-6.1,-4.3),(6.1,-4.3)),(u+6.1)/12.2,0.95,1.9,4.2,"arch")
        s.win(((6.1,4.3),(-6.1,4.3)),(6.1-u)/12.2,0.95,1.9,4.2,"arch")
    s.win(((3.9,-1.1),(6.1,-1.1)),0.5,0.8,7.0,8.6,"arch")      # louvered steeple arch
def finish(s):
    s.band(-6.1,6.1,-4.3,4.3,0,0.9,mat="trim",off=0.07)         # concrete foundation
    s.box(4.88,5.12,-0.1,0.1,11.0,11.9,mat="trim")              # cross
    s.box(4.65,5.35,-0.1,0.1,11.45,11.65,mat="trim")
    s.steps(((6.1,-4.3),(6.1,4.3)),0.5,w=2.8,top=1.0,n=5)       # concrete flight

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/steeple cross 11.5m from photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
