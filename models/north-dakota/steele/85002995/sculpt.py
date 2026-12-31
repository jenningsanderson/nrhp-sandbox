#!/usr/bin/env python3
"""Steele County Courthouse (1925), Washington Ave, Finley.
Evidence read/viewed: nomination description + Photos PDF (1985, from
southwest): three-story flat-roofed 89x64ft, load-bearing hollow tile,
pressed brick + Indiana limestone, Classical Revival; limestone-faced base,
brick cornice, limestone pillars/pilasters, spandrels with projecting-header
pattern / eight-spoked square, frieze 'STEELE COUNTY COURT HOUSE' (lettering
not modelled); aluminium glass doors, 3rd-floor side/back transoms bricked.
Photo: tall columns across south front upper floors, base story windows,
central south entry with steps/rail. Log cabin + shed on site not modelled.
Match: point-in-footprint 532.5m2 (=89x64ft). Anchor = ring vertex-mean.
Frame u east, v north; principal front south (-v).
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; separate judge follows)."""
import math, sys
from pathlib import Path
REF="85002995"; NAME='Steele County Courthouse'; GERS="13bcf34d-28d5-40ff-b8d2-6cd6dad4d8e4"
ANG=0; EAVE=11.2; TOTAL=11.6
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-97.83840244999999,47.51456265)
FOOTPRINTS=[
 {"gersId": "13bcf34d-28d5-40ff-b8d2-6cd6dad4d8e4", "version": 2, "outline": [[-97.8382214, 47.5146505], [-97.8385835, 47.5146505], [-97.8385835, 47.5144748], [-97.8382214, 47.5144748], [-97.8382214, 47.5146505]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000abf35e6ba57558c05e2f4d11e0c14740c6dd205aab7558c05e2f4d11e0c14740c6dd205aab7558c0de4e6c4fdac14740abf35e6ba57558c0de4e6c4fdac14740abf35e6ba57558c05e2f4d11e0c14740",-97.83840244999999,47.51456265)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(-13.8,13.8,-9.9,9.9,0,3.6,mat="trim")        # limestone-faced base story
    s.walls(-13.6,13.6,-9.7,9.7,3.6,11.2)              # pressed-brick upper floors
    s.box(-13.9,13.9,-10.0,10.0,11.2,11.6,mat="wall")  # brick cornice/parapet, flat roof
    s.box(-13.2,13.2,-9.3,9.3,11.55,11.65,mat="roof")
def identity(s):
    for u in (-11,-6.6,-2.2,2.2,6.6,11):               # limestone pillars, south front
        s.column(u,-9.95,3.6,10.6,0.34,mat="trim")
    for u in (-8.8,-4.4,0,4.4,8.8):                    # five bays, two upper floors
        s.win(((-13.6,-9.7),(13.6,-9.7)),(u+13.6)/27.2,2.0,4.3,6.9)
        s.win(((-13.6,-9.7),(13.6,-9.7)),(u+13.6)/27.2,2.0,7.9,10.4)
        s.win(((13.6,9.7),(-13.6,9.7)),(13.6-u)/27.2,2.0,4.3,6.9)
        s.win(((13.6,9.7),(-13.6,9.7)),(13.6-u)/27.2,2.0,7.9,10.4)
        s.win(((-13.8,-9.9),(13.8,-9.9)),(u+13.8)/27.6,1.7,1.0,2.9)   # base windows
        s.win(((13.8,9.9),(-13.8,9.9)),(13.8-u)/27.6,1.7,1.0,2.9)
    for v in (-5.5,0,5.5):                             # end elevations, three bays
        for seg,t in [(((13.6,9.7),(13.6,-9.7)),(9.7-v)/19.4),(((-13.6,-9.7),(-13.6,9.7)),(v+9.7)/19.4)]:
            s.win(seg,t,1.8,4.3,6.9); s.win(seg,t,1.8,7.9,10.4)
        s.win(((13.8,9.9),(13.8,-9.9)),(9.9-v)/19.8,1.5,1.0,2.9)
        s.win(((-13.8,-9.9),(-13.8,9.9)),(v+9.9)/19.8,1.5,1.0,2.9)
    for u in (-11,-6.6,-2.2,2.2,6.6,11):               # pilasters north + ends (approx rhythm)
        s.box(u-0.3,u+0.3,9.7,10.0,3.6,10.6,mat="trim")
    s.win(((-13.8,-9.9),(13.8,-9.9)),0.5,2.0,0.15,3.3,"door")  # south entry
    s.win(((13.8,9.9),(-13.8,9.9)),0.5,1.6,0.15,3.0,"door")
def finish(s):
    s.band(-13.6,13.6,-9.7,9.7,10.55,11.2,mat="trim",off=0.09)  # frieze/cornice
    s.band(-13.8,13.8,-9.9,9.9,3.45,3.75,mat="trim",off=0.08)   # base water table
    for u in (-8.8,-4.4,0,4.4,8.8):                    # patterned spandrel panels, south
        s.box(u-1.0,u+1.0,-9.85,-9.68,7.05,7.8,mat="accent")
    s.steps(((-13.8,-9.9),(13.8,-9.9)),0.5,w=3.0,top=0.35,n=2)
    s.rail(((-1.8,-10.6),(1.8,-10.6)),0.35,1.15,n=7)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three stories: limestone base 3.6m + two brick floors to cornice 11.2m, parapet 11.6m; Overture height 10.04m. Plan 27.2x19.4m vs nomination 89x64ft.',photo_credit='NRHP nomination Photos PDF (L. Martin Perry, 1985)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
