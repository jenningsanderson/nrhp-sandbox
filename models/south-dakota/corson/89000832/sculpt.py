#!/usr/bin/env python3
"""Harding Schoolhouse, Trail City (89000832). One-story rectangular pen-plan school 1931, 16x30 ft main classroom + smaller west cloakroom, white lap siding, gable asphalt roof, brick chimney on east gable end, only door on south cloakroom wall, five south classroom windows, one small west window; coal shed/outhouse east (contributing, separate). No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': 'f7390e64-ec3c-4305-a8e7-458056f562fa', 'version': 4, 'outline': [[-100.833177, 45.552706], [-100.833335, 45.552706], [-100.833335, 45.552655], [-100.833177, 45.552655], [-100.833177, 45.552706]]},
]
import math, sys
from pathlib import Path
REF="89000832"; NAME="Harding Schoolhouse"
GERS="f7390e64-ec3c-4305-a8e7-458056f562fa"
ANG=0; EAVE=3.2; TOTAL=5.25
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-100.833256, 45.5526805)
WKB="01030000000100000005000000e2b19fc5523559c0c826f911bfc646402ee7525c553559c0c826f911bfc646402ee7525c553559c0467c2766bdc64640e2b19fc5523559c0467c2766bdc64640e2b19fc5523559c0c826f911bfc64640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Documented OVERALL 16x30 ft = 4.88 x 9.14 m, centred in the oversize
    # 12.3x5.6 m footprint (anchor/footprint unchanged). Cloakroom west,
    # south wall FLUSH with classroom south wall, inset on north only.
    s.prism([(-2.0,-2.44),(4.57,-2.44),(4.57,2.44),(-2.0,2.44)],0,EAVE,mat="wall")
    s.roof_gable(-2.0,4.57,-2.44,2.44,EAVE,4.9,axis="u",over=0.35)
    s.prism([(-4.57,-2.44),(-2.0,-2.44),(-2.0,1.55),(-4.57,1.55)],0,2.7,mat="wall")
    s.roof_gable(-4.57,-2.0,-2.44,1.55,2.7,4.05,axis="u",over=0.3)
    S=((4.57,-2.44),(-2.0,-2.44))
    for t in (0.12,0.31,0.50,0.69,0.88):
        s.win(S,t,0.95,1.05,2.75,"rect")        # five south classroom windows
    s.win(((-2.0,-2.44),(-4.57,-2.44)),0.45,1.0,0.1,2.35,"door")  # only door, cloakroom south (flush)
    s.win(((-4.57,1.55),(-4.57,-2.44)),0.5,0.85,1.25,2.35,"rect") # small west window
    # Small brick chimney at east ridge end only (no external breast)
    s.chimney(4.05,0,4.35,5.25,w=0.45,mat="roof")
    # HARDING SCHOOL sign board on west gable
    s.box(-4.72,-4.60,-1.05,0.15,3.05,3.42,"trim")
    for i in range(7):
        y=-0.92+i*0.15; s.box(-4.78,-4.72,y,y+0.09,3.14,3.33,"accent")
    s.band(-2.0,4.57,-2.44,2.44,0,0.4,mat="trim",off=0.04)
    s.band(-4.57,-2.0,-2.44,1.55,0,0.4,mat="trim",off=0.04)  # concrete foundation
    for z in (0.9,1.8,2.7):
        s.band(-2.0,4.57,-2.44,2.44,z,z+0.07,mat="trim",off=0.03)  # lap-siding lines (light)
    s.box(-4.72,-1.85,-2.62,-2.42,2.55,2.72,"trim")  # cloakroom eave trim
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'wrong-shape',
                "heldReason":'held pending re-judge after stage-5 rescale/chimney/cloakroom fix; stage-3 mean 2.90; footprint oversize vs documented 16x30 ft'}))
