#!/usr/bin/env python3
"""Congregational Church--Grand Isle (01000224), Grand Isle, Grand Isle County, VT.
Evidence: 1853-54 Greek Revival gable-front brick church (seven-course American bond), 3x3 bays, monumental wooden entrance portico, central two-stage bell tower and octagonal spire.
Evidence: Main body stated 30x48 ft on gray marble watertable/cut stone foundation, brick corner pilasters with wooden capitals; dark gray slate roof, moderate slope, portico an extension of the roof line.
Evidence: Pedimented portico: full entablature, clapboard tympanum with louvered triangular vent, four fluted wooden Doric columns on square marble bases.
Evidence: Tower: clapboard first stage with corner pilasters/entablature, smaller louvered belfry, cone-shaped octagonal spire, weathervane; spire height roughly equals both tower stages combined.
Evidence: Nine colored-glass memorial windows: tall rectangular with marble lintels, 2 front flanking door, 3 each east/west, smaller segmental-arch rear centre; white trim; paneled front door under portico with stairs.
Match: Chosen f06c3331 score90 point-in-footprint, name 'United Methodist Church'; outline 18.8x14.4m is oversize vs stated 30x48ft body (portico included, width still large) - footprintProblem oversize, stage-5 remodel to documented 30x48 ft body inside the oversize outline. Rejected d38b4398 Grand Isle Free Library 33m east.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -81 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/refinement (judged, held), stage-5 fix round (candidate,
pending independent re-judge)."""
import sys
from pathlib import Path
REF="01000224"; NAME="Congregational Church--Grand Isle"; GERS="f06c3331-5083-47e3-853a-0c5246e313af"
ANG=-81; EAVE=7.8; TOTAL=19.5
WALL=[0.55, 0.3, 0.24]; ROOF=[0.28, 0.29, 0.32]; ACCENT=[0.18, 0.24, 0.3]; TEXTURE="brick"
ANCHOR=(-73.2955533, 44.722579575)
FOOTPRINTS=[
 {'gersId': 'f06c3331-5083-47e3-853a-0c5246e313af', 'version': 1, 'outline': [[-73.2954809, 44.7226729], [-73.2956606, 44.722654], [-73.2956257, 44.7224863], [-73.295446, 44.7225051], [-73.2954809, 44.7226729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ee85b828e95252c04d9aab8b805c4640cfed6f1aec5252c06b2920ed7f5c4640db560e88eb5252c06e275b6e7a5c4640faee5696e85252c0bbd80f0c7b5c4640ee85b828e95252c04d9aab8b805c4640",-73.2955533,44.722579575)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (judge: oversize outline drove a 14.4 m-wide body): body
    # remodelled to the documented 30x48 ft (9.14x14.63 m) inside the
    # 18.8x14.4 m outline, centred on the anchor; portico depth 2.8 m.
    # Outline stays flagged oversize in README/index; anchor unchanged.
    s.walls(-8.7,5.9,-4.57,4.57,0,7.8)
    s.roof_gable(-8.7,8.7,-4.57,4.57,7.8,10.4,axis="u",gable="wall")
    # clapboard portico tympanum over the front gable triangle
    s.B.g.triangle("trim",P(T(8.74,-4.57),7.8),P(T(8.74,4.57),7.8),P(T(8.74,0),10.4))
    s.box(5.9,8.7,-4.57,4.57,0,0.5,mat="trim")  # portico platform
    s.band(5.9,8.7,-4.57,4.57,7.12,7.8,mat="trim",off=0.14)  # full entablature
    s.band(-8.7,5.9,-4.57,4.57,7.25,7.8,mat="trim",off=0.1)  # body cornice
    for v in (-3.9,-1.3,1.3,3.9):  # four Doric columns on marble bases
        s.box(7.9,8.6,v-0.35,v+0.35,0.5,0.95,mat="trim")
        s.cyl(8.25,v,0.26,0.95,7.12,mat="trim",seg=18)
        s.box(7.92,8.58,v-0.33,v+0.33,6.82,7.12,mat="trim")
    # louvered triangular vent in the tympanum (was a disc/wagon-wheel)
    s.B.g.triangle("trim",P(T(8.78,-0.88),8.22),P(T(8.78,0.88),8.22),P(T(8.78,0),9.72))
    s.B.g.triangle("accent",P(T(8.82,-0.7),8.34),P(T(8.82,0.7),8.34),P(T(8.82,0),9.54))
    for h,w in ((8.72,0.46),(9.02,0.3)):
        s.box(8.8,8.86,-w,w,h,h+0.09,mat="trim")
    # two-stage tower over the front wall, octagonal spire, weathervane
    s.box(5.35,7.05,-0.85,0.85,9.5,12.4,mat="trim")
    s.band(5.35,7.05,-0.85,0.85,12.05,12.4,mat="trim",off=0.12)
    s.box(5.62,6.78,-0.58,0.58,12.4,14.9,mat="trim")
    for v in (-0.62,0.62): s.box(5.85,6.55,v-0.05,v+0.05,12.75,14.55,mat="accent")
    for u in (5.58,6.82): s.box(u-0.05,u+0.05,-0.35,0.35,12.75,14.55,mat="accent")
    s.cone(6.2,0,0.98,14.9,19.0,seg=8); s.cyl(6.2,0,0.08,19.0,19.5,mat="accent",seg=6)
    # nine memorial windows: 3+3 sides, 2 front flanking door, rear arch
    for v in (-4.57,4.57):
        seg=((-8.7,v),(5.9,v))
        for u in (-6.43,-1.4,3.63): s.win(seg,(u+8.7)/14.6,1.1,2.0,6.4)
    seg=((5.9,-4.57),(5.9,4.57))
    for v in (-2.6,2.6): s.win(seg,(v+4.57)/9.14,1.1,2.0,6.4)
    s.win(seg,0.5,1.6,0.5,3.5,"door")
    s.win(((-8.7,-4.57),(-8.7,4.57)),0.5,1.1,3.2,6.1,"arch")
    # marble watertable, brick corner pilasters, entrance steps
    s.band(-8.7,5.9,-4.57,4.57,0,0.9,mat="trim",off=0.08)
    for u,v in ((-8.7,-4.57),(-8.7,4.57),(5.9,-4.57),(5.9,4.57)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.9,7.25,mat="wall")
    s.steps(((8.7,-4.57),(8.7,4.57)),0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m/ridge 10.4m/spire 19.5m; body remodelled stage-5 to documented 30x48ft inside oversize 18.8x14.4m outline.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
