#!/usr/bin/env python3
"""Combellack Adobe Row House (Central St., Tonopah).
Evidence: Three adjacent one-story rooms, north pair 12x25 ft, south room 15x20 ft, rubble/adobe poured-in-place walls originally plastered, flat roofs hidden by parapets north/south/east, Central Street facade three bays each door+window, double-hung windows, transom over four-panel doors, central doorway enclosed, north doorway gabled canopy + concrete steps.
MATCH: REASSIGNED by size: top 7e25ccf9 272 m2 merged rejected; chosen acb8cdf2 85 m2 vs documented ~90 m2, 12.3 m assumptive.
Frame u at -145.79 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -5.46..4.72 m, V -5.33..3.28 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003226"; NAME='Combellack Adobe Row House'; GERS="acb8cdf2-4be7-4295-96e9-8a6913a40479"
ANG=-145.79; EAVE=3.3; TOTAL=3.8
U0,U1,V0,V1=-5.46,4.72,-5.33,3.28
WALL=[0.74, 0.64, 0.5, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.4, 0.34, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-117.22937493333335, 38.0655686)
FOOTPRINTS=[
 {'gersId': 'acb8cdf2-4be7-4295-96e9-8a6913a40479', 'version': 4, 'outline': [[-117.2293575, 38.0656382], [-117.2294562, 38.065585], [-117.2293988, 38.0655188], [-117.2293604, 38.0655395], [-117.2293685, 38.0655488], [-117.2293082, 38.0655813], [-117.2293575, 38.0656382]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e96514cbad4e5dc0252f21d56608434053b70e69af4e5dc0d80ddb166508434077ef4d78ae4e5dc0f7a287eb62084340d73f3ed7ad4e5dc0508c2c9963084340e38e37f9ad4e5dc0622530e76308434019ed4cfcac4e5dc0555dd1f764084340e96514cbad4e5dc0252f21d566084340",-117.22937493333335,38.0655686)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,3.3)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,3.05,3.3,mat='roof')
    s.band(U0,U1,V0,V1,2.75,3.3,mat='wall',off=0.05)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.25, 0.5, 0.75],1.0,1.0,2.6); W(((U1,V1),(U0,V1)),[0.25, 0.5, 0.75],1.0,1.0,2.6)
    W(((U1,V0),(U1,V1)),[0.5],1.0,1.0,2.6); W(((U0,V1),(U0,V0)),[0.5],1.0,1.0,2.6)
    W(((U0,V0),(U1,V0)),[0.18,0.5,0.82],1.0,0.05,2.5,'door')
    # stage 3: materials / refinement
    s.roof_gable(U0+0.4,U0+2.6,V0-1.1,V0,2.6,3.2,axis='u',over=0.15)  # north canopy (bay inferred)
    s.steps(((U0+0.4,V0-1.2),(U0+2.6,V0-1.2)),0.5,w=1.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story adobe, parapet height inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
