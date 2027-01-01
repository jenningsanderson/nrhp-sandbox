#!/usr/bin/env python3
"""Sculpt Bauer Bank Block (03001009), 107 W. Grand Ave., Mancos.
Evidence (text+photos): 1024-0018 Bauer Bank Block Montezuma County, CO DESCRIPTION Located in the commercial heart of Mancos on the southwest corner of Main Street and Grand Avenue, the Bauer Bank Block is a two-story, red brick and sandstone commercial structure with a full basement and a flat roof. The building has a sandstone foundation and a rectangular plan (84 feet long x 35 feet wide) with an oblique corner that faces the intersection and contains the main entrance. The brick upper walls are laid in a running bond and brick pilasters capped with stone divide the facades into bays. All of the windows on these facades are wood frame with stone lintels and lugsills. The upper story windows (double-hung sash with 1/1 lights) have a stone sill course that is interrupted by the pilasters. The pilasters also break up a stringcourse of dogtoothing above these windows and the corbelling at the cornice.
MATCH: REJECT nearest 145m2 slice; nomination plan 84x35ft=25.6x10.7m matches chosen 287m2 10.8x28m footprint; chosen GERS 4ed3a327-90fb-475e-bed1-335a69e3b593 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.9m at 88.9deg, v depth 10.3m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, brick/sandstone; pilaster bays, parapet. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03001009'; NAME='Bauer Bank Block'; GERS='4ed3a327-90fb-475e-bed1-335a69e3b593'
ANG=88.9; EAVE=7.7; TOTAL=8.4; W=27.9; D=10.3
WALL=[0.5, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/sandstone'
ANCHOR=(-108.289236,37.34491225)
FOOTPRINTS=[{"gersId":'4ed3a327-90fb-475e-bed1-335a69e3b593',"version":1,"outline":[[-108.289291, 37.345039], [-108.289297, 37.344787], [-108.289181, 37.344786], [-108.289175, 37.345037], [-108.289291, 37.345039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000bd0166be83125bc01a6cea3c2aac42402e7590d783125bc0008bfcfa21ac4240f96706f181125bc0300f99f221ac424088f4dbd781125bc07974232c2aac4240bd0166be83125bc01a6cea3c2aac4240',-108.289236,37.34491225)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'arch')
    s.win(Bk,0.062,1.0,0.9,2.8,'arch')
    s.win(F,0.188,1.05,0.9,2.8,'arch')
    s.win(Bk,0.188,1.0,0.9,2.8,'arch')
    s.win(F,0.312,1.05,0.9,2.8,'arch')
    s.win(Bk,0.312,1.0,0.9,2.8,'arch')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'arch')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'arch')
    s.win(F,0.688,1.05,0.9,2.8,'arch')
    s.win(Bk,0.688,1.0,0.9,2.8,'arch')
    s.win(F,0.812,1.05,0.9,2.8,'arch')
    s.win(Bk,0.812,1.0,0.9,2.8,'arch')
    s.win(F,0.938,1.05,0.9,2.8,'arch')
    s.win(Bk,0.938,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.5,6.4,'arch')
    s.win(Bk,0.062,1.0,4.5,6.4,'arch')
    s.win(F,0.188,1.05,4.5,6.4,'arch')
    s.win(Bk,0.188,1.0,4.5,6.4,'arch')
    s.win(F,0.312,1.05,4.5,6.4,'arch')
    s.win(Bk,0.312,1.0,4.5,6.4,'arch')
    s.win(F,0.438,1.05,4.5,6.4,'arch')
    s.win(Bk,0.438,1.0,4.5,6.4,'arch')
    s.win(F,0.562,1.05,4.5,6.4,'arch')
    s.win(Bk,0.562,1.0,4.5,6.4,'arch')
    s.win(F,0.688,1.05,4.5,6.4,'arch')
    s.win(Bk,0.688,1.0,4.5,6.4,'arch')
    s.win(F,0.812,1.05,4.5,6.4,'arch')
    s.win(Bk,0.812,1.0,4.5,6.4,'arch')
    s.win(F,0.938,1.05,4.5,6.4,'arch')
    s.win(Bk,0.938,1.0,4.5,6.4,'arch')
    s.win(Lf,0.167,1.0,4.5,6.4,'arch'); s.win(Rt,0.167,1.0,4.5,6.4,'arch')
    s.win(Lf,0.5,1.0,4.5,6.4,'arch'); s.win(Rt,0.5,1.0,4.5,6.4,'arch')
    s.win(Lf,0.833,1.0,4.5,6.4,'arch'); s.win(Rt,0.833,1.0,4.5,6.4,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.chimney(7.8,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
