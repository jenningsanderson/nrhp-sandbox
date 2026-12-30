#!/usr/bin/env python3
"""Dagen's Grocery (1905 store/hotel + 1920s cream station), 616 Central Ave, Jud.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (2005): two conjoined
wood-framed buildings, rectangular two-story store/hotel, pressed tin siding,
flat tar roof behind foot-high parapet, metal cornice on doubled scroll
brackets at corners + centre north; north facade hotel lobby entry east end
flanked by two 1/1 windows, west storefront wooden bulkhead + two 6/6 display
windows separated by asphalt-shingled shed-roof entry addition jutting 5-6ft,
door in its west wall; six 1/1 second-story windows north (eastern two +
ground one boarded 1952); west facade two upper windows + Coca-Cola billboard
first floor + cream station door centre, boarded display window, 'Cream
Station' sign; cream station single-story south side, metal gable roof,
faux-brick asphalt, boomtown facade; south facade entry shed centre with
wood stair to roof + second-story door, SE half three upper + two ground 1/1;
east wall one ground + one upper window. Barn south NOT modelled (separate).
MATCH FLAG (held): nearest plausible footprint 30.9m NE, score 9.1, 122.6m2,
13.5x9.0m on Jud's 42-degree grid; grain bins north rejected as too small.
Identity assumptive. Anchor = ring vertex-mean. Frame u NE along front,
v NW; front (north facade) at +v, cream station at -v (south).
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="05000659"; NAME="Dagen's Grocery"; GERS="053ea9c3-7bce-415c-a9b2-95a4a4ff2264"
ANG=42; EAVE=7.4; TOTAL=7.8
WALL=[0.86, 0.84, 0.77, 1]; ROOF=[0.32, 0.27, 0.23, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="clapboard"  # light pressed-tin pattern; dark glass
ANCHOR=(-98.89751395,46.527427849999995)
FOOTPRINTS=[
 {"gersId": "053ea9c3-7bce-415c-a9b2-95a4a4ff2264", "version": 1, "outline": [[-98.8974087, 46.5274389], [-98.8974881, 46.5274989], [-98.8976192, 46.5274168], [-98.8975398, 46.5273568], [-98.8974087, 46.5274389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005669e6246fb958c0b1112d1e834347402683ed7170b958c086167e1585434740bf10cd9772b958c034aec96482434740f0f6c54a71b958c05fa9786d804347405669e6246fb958c0b1112d1e83434740",-98.89751395,46.527427849999995)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-6.75,6.75,-4.5,4.5,0,7.4)                 # two-story store/hotel, pressed tin
    s.box(-6.9,6.9,-4.65,4.65,7.4,7.8,mat="wall")      # foot-high parapet, flat tar roof
    s.box(-6.5,6.5,-4.25,4.25,7.75,7.85,mat="roof")
    s.walls(-6.7,-2.0,-8.3,-4.5,0,3.3,mat="roof")      # cream station: faux-brick asphalt, distinct from tin
    s.roof_gable(-6.7,-2.0,-8.3,-4.5,3.3,4.7,axis="u",over=0.25,mat="trim")  # pale metal gable roof
    s.box(-7.0,-6.68,-8.3,-4.5,0,5.15,mat="roof")      # raised boomtown facade, west end, above ridge
    s.box(-7.06,-6.62,-8.36,-4.44,5.15,5.35,mat="trim")  # boomtown cap
def identity(s):
    # north/front facade (+v): hotel entry east, storefront west, six upper windows
    s.win(((-6.75,4.5),(6.75,4.5)),(5.2+6.75)/13.5,1.15,0.15,3.0,"door")
    for u in (3.6,6.3):
        s.win(((-6.75,4.5),(6.75,4.5)),(u+6.75)/13.5,0.95,1.1,3.2)
    for u in (-5.6,-1.6):
        s.win(((-6.75,4.5),(6.75,4.5)),(u+6.75)/13.5,2.0,0.8,3.3)  # 6/6 display windows
        s.box(u-1.0,u+1.0,4.5,4.62,0.1,0.75,mat="trim")            # wooden bulkhead
    s.walls(-4.5,-2.7,4.5,6.2,0,3.1,mat="roof")        # asphalt-shingled shed entry addition
    s.roof_shed_v(-4.5,-2.7,4.5,6.2,3.7,3.15,over=0.2)
    s.win(((-4.5,6.2),(-4.5,4.5)),0.5,1.0,0.15,2.7,"door")  # door in west wall of shed
    for i,u in enumerate((-5.6,-3.4,-1.2,1.0,3.2,5.4)):     # six upper 1/1 windows
        s.win(((-6.75,4.5),(6.75,4.5)),(u+6.75)/13.5,0.95,4.6,6.7)
    for u in (3.2,5.4):                                # BOTH eastern upper windows boarded (1952)
        s.box(u-0.55,u+0.55,4.52,4.68,4.55,6.75,mat="trim")
    s.box(5.75,6.85,4.52,4.68,1.05,3.25,mat="trim")    # eastern ground window boarded
    # west end (-u): two upper windows, billboard, cream station door
    for v in (-2.2,2.2):
        s.win(((-6.75,-4.5),(-6.75,4.5)),(v+4.5)/9,0.95,4.6,6.7)
    s.box(-6.92,-6.74,-3.4,3.4,0.7,3.4,mat="trim"); s.box(-6.98,-6.9,-3.15,3.15,0.95,3.15,mat="accent")  # billboard panel, framed
    s.win(((-7.0,-8.3),(-7.0,-4.5)),0.5,1.05,0.15,2.7,"door")  # cream station door, west
    s.box(-7.12,-6.98,-7.9,-7.0,1.1,2.7,mat="trim")    # boarded display window on boomtown face
    # south facade (-v): SE half three upper + two ground; entry shed centre
    for u in (1.8,3.8,5.8):
        s.win(((6.75,-4.5),(-6.75,-4.5)),(6.75-u)/13.5,0.95,4.6,6.7)
    for u in (3.2,5.6):
        s.win(((6.75,-4.5),(-6.75,-4.5)),(6.75-u)/13.5,0.95,1.1,3.2)
    s.walls(-1.6,1.4,-6.6,-4.5,0,3.2)                  # small entry shed (1904 store)
    s.box(-1.75,1.55,-6.75,-4.5,3.2,3.4,mat="roof")
    s.win(((6.75,-4.5),(-6.75,-4.5)),(6.75-0.6)/13.5,1.0,3.9,6.2,"door")  # 2nd-story door over shed
    # east end (+u): one ground south of centre, one upper centre
    s.win(((6.75,4.5),(6.75,-4.5)),(4.5-(-1.5))/9,0.95,1.1,3.2)
    s.win(((6.75,4.5),(6.75,-4.5)),0.5,0.95,4.6,6.7)
def finish(s):
    s.band(-6.75,6.75,-4.5,4.5,7.05,7.42,mat="trim",off=0.09)   # metal cornice
    s.brackets(((-6.75,4.62),(6.75,4.62)),7.05,n=9)            # scroll brackets (approx)
    s.box(-7.18,-7.0,-7.7,-5.1,3.6,4.25,mat="trim")            # Cream Station sign board above west door
    for i in range(6):                                          # wood stair up south shed wall
        s.box(1.55,2.35,-6.6+i*0.36,-6.25+i*0.36,0,0.55*(i+1),mat="trim")
    s.steps(((-6.75,4.5),(6.75,4.5)),(5.2+6.75)/13.5,w=1.6,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two 12ft ceilings + parapet: eave/parapet 7.4-7.8m from Section 7 interior heights + 2005 photos; no Overture height. Footprint 13.5x9.0m main block; cream station modelled attached south per text/photos, extending beyond footprint.',photo_credit='NRHP nomination Photos PDF (Pauline Bergman, 2005)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
