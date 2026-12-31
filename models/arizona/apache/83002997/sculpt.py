#!/usr/bin/env python3
"""Isaacson Building (83002997), 37 Commercial St., St. Johns.
Evidence: 1918 two-story 50x50 ft commercial building of locally quarried textured granite, rusticated evenly-coursed facade, stepped parapet with granite coping, carved 1918 inscription stone below parapet, central double-door entry flanked east by two plate-glass display windows and west by window + narrow second-floor entry, leaded-glass transom, four 1/1 second-floor sash, shallow gable roof obscured by parapet, west elevation six upper sash, rear two-story wood porch, east wall contiguous with adjacent one-story building. Photo viewed.
MATCH: Chosen 2nd candidate (merged block) score 35.4, dist 4.6 m, area 1128.5 m2; modelled as documented 15.2x15.2 m block at its NW corner by NRHP point. Nearest candidate (score 35.7, dist 4.3 m, 93.9 m2, 15.3x6.2 m) explicitly rejected: 20 ft frontage cannot carry documented facade and detached east wall contradicts contiguous-east text; merge with east neighbour explains chosen footprint. Identity_held: merged footprint.
Frame: u width 15.2 m at 0 deg, v depth 15.2 m, centre offset (-7.6,15.7) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002997"; NAME="Isaacson Building"; GERS="54bfa077-d3fa-48ca-89a0-36e4cc966e6d"
ANG=0; EAVE=7.4; TOTAL=8.55; W=15.2; D=15.2; OU=-7.6; OV=15.7
WALL=[0.6, 0.56, 0.52, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.27, 0.24, 1]; TEXTURE="stone"  # stage-5: greyer rusticated granite (was smooth tan)
ANCHOR=(-109.36357078,34.50603277)
FOOTPRINTS=[
 {'gersId': '54bfa077-d3fa-48ca-89a0-36e4cc966e6d', 'version': 2, 'outline': [[-109.3636165, 34.5060107], [-109.3636145, 34.5058616], [-109.3633584, 34.5058683], [-109.3633807, 34.5062017], [-109.3637364, 34.5062436], [-109.3637182, 34.5060107], [-109.3636165, 34.5060107]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004ef2237e45575bc089f667f5c44041407d76c07545575bc0b026aa12c0404140852e974341575bc0a44ade4ac0404140d89f1fa141575bc0fd56a137cb4041405897097547575bc097e71c97cc404140707db32847575bc089f667f5c44041404ef2237e45575bc089f667f5c4404140",-109.36357078,34.50603277)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-W2,OU+W2,OV-D2,OV+D2,0,EAVE)
    # stage-5: shallow gable lowered + side parapets so parapet obscures roof from sides
    s.roof_gable(OU-W2,OU+W2,OV-D2,OV+D2,EAVE,7.85,axis='v',over=0.05)
    s.box(OU-W2-0.15,OU-W2+0.2,OV-D2,OV+D2,EAVE,8.0,mat='wall')
    s.box(OU+W2-0.2,OU+W2+0.15,OV-D2,OV+D2,EAVE,8.0,mat='wall')
    s.box(OU-W2-0.15,OU+W2+0.15,OV-D2-0.15,OV-D2+0.2,EAVE,8.0,mat='wall')
    s.box(OU-W2-0.15,OU+W2+0.15,OV+D2-0.35,OV+D2+0.15,EAVE,8.05,mat='wall')
    s.box(OU-3.4,OU+3.4,OV+D2-0.35,OV+D2+0.15,8.05,8.55,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.5,1.9,0.15,3.3,'door')
    s.win(F,0.72,1.9,0.7,3.3); s.win(F,0.9,1.6,0.7,3.3)
    s.win(F,0.24,1.3,0.9,3.3); s.win(F,0.07,1.0,0.15,3.1,'door')
    for t in (0.16,0.39,0.62,0.85): s.win(F,t,1.05,4.5,6.7)
    for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(Lf,t,0.95,4.5,6.7)
    for t in (0.2,0.45,0.75): s.win(Lf,t,0.9,1.2,3.2)
    s.win(Bk,0.5,1.2,0.15,3.0,'door')
    for t in (0.25,0.75):
        s.win(Bk,t,1.0,1.2,3.2); s.win(Bk,t,1.0,4.5,6.7)
    # Stage 3: materials/refinement
    s.band(OU-W2,OU+W2,OV-D2,OV+D2,3.75,4.05,mat='trim',off=0.07)
    s.box(OU-1.15,OU+1.15,OV+D2,OV+D2+0.14,6.95,7.55,mat='trim')
    s.box(OU-4.6,OU+4.6,OV-D2-1.8,OV-D2,3.55,3.72,mat='trim')
    s.box(OU-4.6,OU+4.6,OV-D2-1.8,OV-D2,6.9,7.07,mat='roof')
    for du in (-4.4,-1.5,1.5,4.4): s.column(OU+du,OV-D2-1.65,0,6.9,0.09)
    s.rail(((OU-4.6,OV-D2-1.75),(OU+4.6,OV-D2-1.75)),3.72,4.55,n=13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4 m/total 8.3 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
