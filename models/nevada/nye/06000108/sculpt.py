#!/usr/bin/env python3
"""Manhattan School (Gold St. bet. Mineral St. and Sexter Ave., Manhattan).
Evidence: 1913 single-story school, 2,816 sq ft, rectangular with 8x25 ft entry foyer projecting south, hipped roof with intersecting gable over entry, bell tower on foyer, flagstaff on ridge, double-hung windows, originally pressed-metal ashlar/shingle panels, later stucco over walls (Section 7 pp.1-2; Photos PDF not digitized, photo log in Text). Outhouse contributing, not modelled.
MATCH: Top candidate point-in-footprint, name Manhattan Museum & Library, score 105.
Frame u at 163.41 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -12.12..12.13 m, V -8.37..4.36 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="06000108"; NAME='Manhattan School'; GERS="72f1c210-062a-4c6f-87ef-5df255556e06"
ANG=163.41; EAVE=4.2; TOTAL=7.6
U0,U1,V0,V1=-12.12,12.13,-8.37,4.36
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-117.0748596125, 38.5395346875)
FOOTPRINTS=[
 {'gersId': '72f1c210-062a-4c6f-87ef-5df255556e06', 'version': 2, 'outline': [[-117.0746937, 38.5395772], [-117.0749685, 38.5396417], [-117.0750048, 38.5395472], [-117.0749304, 38.5395297], [-117.0749377, 38.5395107], [-117.074811, 38.5394809], [-117.0748023, 38.5395037], [-117.0747285, 38.5394864], [-117.0746937, 38.5395772]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e7ad15c8c7445dc068d59ddd10454340bbeead48cc445dc06787aefa12454340c1c2eee0cc445dc0fe52f5e10f4543407a5ee0a8cb445dc0405c284f0f45434033af7ec7cb445dc0c92bc6af0e454340639813b4c9445dc08828cbb50d454340990a968fc9445dc016c90d750e45434011e50b5ac8445dc08251eee30d454340e7ad15c8c7445dc068d59ddd10454340",-117.0748596125,38.5395346875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,4.2)
    s.roof_hip(U0,U1,V0,V1,4.2,7.6,5.41,over=0.45)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.143, 0.286, 0.429, 0.571, 0.714, 0.857],1.0,1.2,3.4); W(((U1,V1),(U0,V1)),[0.143, 0.286, 0.429, 0.571, 0.714, 0.857],1.0,1.2,3.4)
    W(((U1,V0),(U1,V1)),[0.25, 0.5, 0.75],1.0,1.2,3.4); W(((U0,V1),(U0,V0)),[0.25, 0.5, 0.75],1.0,1.2,3.4)
    s.walls(-1.3,1.3,V0-2.4,V0,0,3.6); s.roof_gable(-1.3,1.3,V0-2.4,V0+0.6,3.6,5.0,axis='v',over=0.35)
    s.box(-0.75,0.75,V0-2.1,V0-0.6,5.0,6.6,mat='wall'); s.cone(0,V0-1.35,1.05,6.6,7.6,seg=4)
    W((( -1.3,V0-2.4),(1.3,V0-2.4)),[0.5],1.2,0.1,2.6,'door')
    # stage 3: materials / refinement
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.07); s.box(-0.05,0.05,-0.05,0.05,5.6,7.4,mat='accent')  # flagstaff
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m from 12 ft ceilings (Section 7); ridge/bell tower from photo-log form, inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
