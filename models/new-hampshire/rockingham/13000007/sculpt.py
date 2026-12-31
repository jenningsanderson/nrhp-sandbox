#!/usr/bin/env python3
"""North School (13000007), 63 Amesbury Rd., Kensington, NH.
Evidence: Text+photos in Text PDF: 1842 Brick School, 1-story 4-bay gable-front brick, lower frame rear ell 1920, exterior brick rear chimney, granite steps, 4-light transom 6-panel door, 3x 12/12 facade windows, 5x 6/6 west wall, rear 12/12, gable 6/6 attic windows, corbelled brick cornice returns, plaque 'North School 1842' at cornice, south-facing set back from Moulton Ridge Rd.
MATCH: REJECTED tranche top candidates 222-280m from offset NPS point, unnamed/no convergence. Reassigned e01f1554 (tranche candidate 4) from state file: centroid 1m from nomination lat/lon 42.939576,-70.949395, area123 floors1 OSM, at NW corner Amesbury/Moulton Ridge per text. identity_held unnamed footprint.
Identity: assumptive identity_held: reassigned by nomination coordinates. Frame u at 35deg from east, explicit dimensions rooted in Overture footprint e01f1554-a6fd-4a9b-945c-3af55590c6f6 v1 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="13000007"; NAME="North School"; GERS="e01f1554-a6fd-4a9b-945c-3af55590c6f6"
ANG=35; EAVE=4.3; TOTAL=6.9
WALL=[0.44, 0.21, 0.15, 1]; ROOF=[0.09, 0.085, 0.08, 1]; ACCENT=[0.035, 0.05, 0.07, 1]; TEXTURE="brick"
ANCHOR=(-70.949392557,42.939581157)
FOOTPRINTS=[{'gersId': 'e01f1554-a6fd-4a9b-945c-3af55590c6f6', 'version': 1, 'outline': [[-70.9492978, 42.9395527], [-70.9493669, 42.9396234], [-70.9494164, 42.9395974], [-70.9494549, 42.9396368], [-70.9495051, 42.9396106], [-70.9493976, 42.9395005], [-70.9493092, 42.9395467], [-70.9492978, 42.9395527]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000008b4a8f4bc1bc51c02baf4b4343784540ead9626dc2bc51c036c75e94457845404f12013dc3bc51c00c3444ba44784540ba217cdec3bc51c01e0fc70446784540a7f809b1c4bc51c0cbfcfe2845784540a8b926eec2bc51c0af09698d41784540aff25f7bc1bc51c049c8f610437845408b4a8f4bc1bc51c02baf4b4343784540",-70.949392557,42.939581157)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: plan re-rooted to footprint outline (main 10x9.6 + ell 4.9x5.4 = ~123 m2, was ~100)
    s.walls(-5.5,4.5,-7.0,2.6,0,4.3)
    s.roof_gable(-5.5,4.5,-7.0,2.6,4.3,6.9,axis='v',over=0.3)
    s.walls(-5.5,-0.6,2.6,8.0,0,3.1,mat='trim')  # lower FRAME rear ell, light (was brick)
    s.roof_gable(-5.5,-0.6,2.6,8.0,3.1,4.6,axis='v',over=0.25,gable='trim')
    F=((-5.5,-7.0),(4.5,-7.0))
    for t in (0.14,0.38,0.62): s.win(F,t,1.05,1.0,3.4)
    s.win(F,0.86,1.15,0.25,2.9,'door')
    s.win(F,0.5,0.8,5.0,6.1)
    for t in (0.12,0.30,0.48,0.66,0.84): s.win(((-5.5,2.6),(-5.5,-7.0)),t,0.9,1.1,3.2)  # 5 west windows
    s.win(((4.5,-7.0),(4.5,2.6)),0.5,0.9,1.2,3.0)
    s.win(((4.5,2.6),(-0.6,2.6)),0.45,1.0,1.1,3.3)  # rear 12/12
    for t in (0.3,0.7): s.win(((-0.6,2.6),(-0.6,8.0)),t,0.75,1.2,2.6)
    s.win(((-0.6,8.0),(-5.5,8.0)),0.5,0.85,1.2,2.7)
    s.band(-5.5,4.5,-7.0,2.6,3.95,4.3,mat='wall',off=0.09)  # corbelled cornice
    s.band(-5.5,4.5,-7.0,2.6,0,0.55,mat='trim',off=0.07)
    s.box(-2.2,0.2,-7.18,-6.95,3.55,4.05,mat='trim')  # plaque (lettering not modelled)
    s.chimney(-3.05,8.18,0,6.2,w=0.85,mat='wall')  # exterior rear brick chimney
    s.steps(F,0.86,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.9m from nomination/web form + photo proportion; Overture height None not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
