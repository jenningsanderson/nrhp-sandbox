#!/usr/bin/env python3
"""Northern Lights Masonic Lodge (1916 Craftsman), Ninth St, Cooperstown.
Section 7 + Photo 1 viewed: rectangular 55ft N-S x 87ft E-W, steel frame, Hebron
chocolate brick, Bedford limestone trim, flat roof not visible, parapet; three
parts raised basement (recessed brick every sixth course banding), main two
floors, parapet, stone horizontal courses between; 12/12 and 6/6 fenestration,
bricked implied openings preserving front rhythm; 8x12ft entry vestibule projects
front west facade, double metal doors colored glass; south wall windows second
floor only (blue room), north rooms club/billiard. Photo: stepped parapet centre,
paired windows with shutters, entry porch left of centre.
Match: certain: point-in-footprint 420m2, plan 25.7x16.3m vs nomination 87x55ft, front W on 9th St. Chosen 0bf7e449-d85f-43ab-bc33-a000e777d97e v2 score 90.0 0.0m 420.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: Hebron chocolate-brick colour + wall factor, 3-step centre parapet with limestone coping, taller projecting vestibule with stone surround/cap, shuttered paired front windows, bricked implied centre openings, thicker limestone courses, basement banding lines (S 2nd-floor-only kept)."""
import sys
from pathlib import Path
REF="87001775"; NAME='Northern Lights Masonic Lodge'; GERS="0bf7e449-d85f-43ab-bc33-a000e777d97e"
ANG=0; EAVE=10.2; TOTAL=11.6
WALL=[0.35, 0.23, 0.17, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-98.12346565,47.443290149999996)
FOOTPRINTS=[
 {"gersId": "0bf7e449-d85f-43ab-bc33-a000e777d97e", "version": 2, "outline": [[-98.1232958, 47.4433641], [-98.123636, 47.4433636], [-98.1236355, 47.4432162], [-98.1232953, 47.4432167], [-98.1232958, 47.4433641]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fc2e1114e48758c038dca227c0b84740ee26f8a6e98758c0501e7123c0b84740fa47dfa4e98758c05907f64ebbb847400850f811e48758c041c52753bbb84740fc2e1114e48758c038dca227c0b84740",-98.12346565,47.443290149999996)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-12.8,12.8,-8.2,8.2,0,10.2)                 # main block 87x55ft
    s.box(-13.0,13.0,-8.4,8.4,10.2,10.65,mat="wall")    # parapet
    s.box(-12.2,12.2,-7.6,7.6,10.6,10.7,mat="roof")     # flat roof
    s.box(-13.1,-12.7,-4.6,4.6,10.2,10.85,mat="wall")   # stepped centre parapet, 3 steps
    s.box(-13.1,-12.7,-3.2,3.2,10.85,11.25,mat="wall")
    s.box(-13.1,-12.7,-1.8,1.8,11.25,11.6,mat="wall")
    s.box(-13.16,-12.64,-1.9,1.9,11.6,11.78,mat="trim") # limestone coping
    s.walls(-15.6,-12.8,-2.1,2.1,0,5.0)                 # projecting 8x12ft W entry vestibule
    s.box(-15.85,-12.55,-2.35,2.35,5.0,5.4,mat="trim")  # vestibule stone cap

def identity(s):
    s.box(-15.72,-15.55,-1.35,1.35,0.1,4.0,mat="trim")  # limestone entry surround
    s.win(((-15.6,-2.1),(-15.6,2.1)),0.5,1.9,0.3,3.6,"door") # double metal doors, coloured glass
    for v in (-6.2,-3.4,3.4,6.2):                       # W front paired shuttered windows
        for d in (-0.7,0.7):
            s.win(((-12.8,8.2),(-12.8,-8.2)),(8.2-(v+d))/16.4,1.05,2.0,4.4)
            s.win(((-12.8,8.2),(-12.8,-8.2)),(8.2-(v+d))/16.4,1.05,6.2,9.2)
            for _h0,_h1 in ((2.0,4.4),(6.2,9.2)):       # shutters
                s.box(-12.95,-12.8,v+d-1.05,v+d-0.62,_h0,_h1,mat="trim")
                s.box(-12.95,-12.8,v+d+0.62,v+d+1.05,_h0,_h1,mat="trim")
    for _h0,_h1 in ((2.0,4.4),(6.2,9.2)):               # bricked implied centre openings
        s.win(((-12.8,8.2),(-12.8,-8.2)),0.5,1.5,_h0,_h1,mat="wall")
    for u in (-9,-4.5,0,4.5,9):                         # N elevation
        s.win(((-12.8,8.2),(12.8,8.2)),(u+12.8)/25.6,1.5,2.0,4.4)
        s.win(((-12.8,8.2),(12.8,8.2)),(u+12.8)/25.6,1.5,6.2,9.2)
    for u in (-9,-4.5,0,4.5,9):                         # S: second floor only
        s.win(((12.8,-8.2),(-12.8,-8.2)),(12.8-u)/25.6,1.5,6.2,9.2)
        s.win(((12.8,-8.2),(-12.8,-8.2)),(12.8-u)/25.6,1.2,0.6,1.8)
    for v in (-4.5,0,4.5):                              # E rear
        s.win(((12.8,-8.2),(12.8,8.2)),(v+8.2)/16.4,1.4,2.0,4.4)
        s.win(((12.8,-8.2),(12.8,8.2)),(v+8.2)/16.4,1.4,6.2,9.2)

def finish(s):
    for h in (2.85,5.5,9.7):                            # limestone division courses, thicker
        s.band(-12.8,12.8,-8.2,8.2,h,h+0.42,mat="trim",off=0.1)
    for h in (0.95,1.9):                                # recessed-brick basement banding
        s.band(-12.8,12.8,-8.2,8.2,h,h+0.22,mat="trim",off=0.06)
    s.steps(((-15.6,-2.1),(-15.6,2.1)),0.5,w=3.0,top=0.3,n=2)
    s.chimney(8.0,4.0,10.2,12.0,0.8,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Raised basement+2 floors parapet 10.2m/stepped centre 11.0m from photo; Overture height 7.46m mean.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
