#!/usr/bin/env python3
"""Laundry Building (85000887), Rear of 309 W. 8th, Casa Grande.
Evidence: Inventory form in Photos PDF (Text not digitized), photo looking north viewed: two-story adobe/stucco laundry on alley, low-pitched corrugated-metal gable, extended west after 1922; south facade door offset west, four double-hung windows (two per floor), second-floor east door to removed veranda/stair, west addition small square first-floor + large second-floor window, rear wood stair to west second-floor entry, one-story wing intersecting west addition with low gable, entry with sidelights, small square windows; exposed adobe in disrepair.
MATCH: Nearest footprint 21.4m, score 18.6, 144.1m2, 13.2x11.0m; rear-of-309-W-8th alley address explains point offset, but no road/name convergence in match data, so assumptive identity_held. Next candidates 27.9m/258m2 and 28.9m/48m2 rejected on distance/size.
Frame: u at -88.0deg from east, v 90deg CCW; modelled walls/openings are explicit
segments inside the Overture footprint (never bbox openings). Anchor = footprint
ring vertex-mean, never NRHP point. No procedural generator; dimensions/features
above are hand-specified for this building."""
import math, sys
from pathlib import Path
REF="85000887"; NAME="Laundry Building"; GERS="3edc9cf2-32ba-4345-b040-5dca9bbfc424"
ANG=-88.0; EAVE=6.4; TOTAL=7.15
WALL=[0.82, 0.66, 0.48, 1]; ROOF=[0.6, 0.62, 0.64, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.75708142,32.880283); CENTER=(0, 0)
FOOTPRINTS=[
 {'gersId': '3edc9cf2-32ba-4345-b040-5dca9bbfc424', 'version': 2, 'outline': [[-111.7570253, 32.8803441], [-111.7571424, 32.8803408], [-111.7571376, 32.8802219], [-111.7570204, 32.8802252], [-111.7570253, 32.8803441]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, Builder
install_panelization(Builder,[True,1.5])  # panelize walls/openings (painter legibility + bay rhythm)
PTS=footprint_from_wkb("01030000000100000005000000a76f3e1a73f05bc0005d8f1daf7040408f9a650575f05bc0d0aae001af7040409aa443f174f05bc08bdc781cab704040e919b10573f05bc0ba8e2738ab704040a76f3e1a73f05bc0005d8f1daf704040",-111.75708142,32.880283)
T,_th=uv_transform(ANG)
F=((6.6,-5.5),(6.6,5.5)); Bk=((-6.6,5.5),(-6.6,-5.5)); Lf=((-6.6,-5.5),(6.6,-5.5)); Rt=((6.6,5.5),(-6.6,5.5))
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.5,shed_v_step=1.5); s.B.c=T(*CENTER)
    # Stage 1: footprint lock + massing (u=south, v=east; front south at u+)
    s.walls(-6.6,6.6,-5.5,5.5,0,6.4)
    for i in range(8):  # documented LOW-pitched corrugated gable, panelled slices, no hip/pyramid, no gaps
        s.roof_gable(-6.6,6.6,-5.5+11.0*i/8,-5.5+11.0*(i+1)/8,6.4,7.15,axis='v',over=0.04)
    s.walls(6.6,8.1,-5.5,-3.2,0,3.1)  # one-story west wing, shrunk to documented segment
    s.roof_gable(6.6,8.1,-5.5,-3.2,3.1,3.65,axis='v',over=0.12)
    # Stage 2: openings on modelled walls
    s.win(F,0.30,1.05,0.15,2.45,'door')
    for t in (0.52,0.74):
        s.win(F,t,0.95,1.05,2.65); s.win(F,t,0.95,4.05,5.75)
    s.win(F,0.93,0.85,3.55,5.75,'door')  # east second-floor door, clear of windows
    s.win(F,0.14,0.65,1.35,2.15); s.win(F,0.14,1.15,4.0,5.8)  # west addition windows, aligned
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,0.9,1.1,2.7); s.win(Lf,t,0.9,4.1,5.7)
        s.win(Rt,t,0.9,1.1,2.7); s.win(Rt,t,0.9,4.1,5.7)
    s.win(Bk,0.15,1.0,3.55,5.75,'door'); s.win(Bk,0.55,0.9,1.1,2.7); s.win(Bk,0.80,0.9,4.1,5.7)
    # Stage 3: materials/refinement
    s.band(-6.6,6.6,-5.5,5.5,3.35,3.52,mat='trim',off=0.05)
    for i in range(6):  # rear wood stair to west second-floor entry
        s.box(-6.6-i*0.32,-6.28-i*0.32,-5.2,-4.1,0,3.55-i*0.58,mat='trim')
    s.steps(F,0.30,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.6m from nomination form stories + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
