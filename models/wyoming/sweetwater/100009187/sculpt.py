#!/usr/bin/env python3
"""Morris House, 6 West 2nd North St., Green River (100009187).
Evidence: NPS Text/Photos NOT digitized. Substitute labelled: Rocket Miner + Alliance for Historic Wyoming: built 1888/late-1880s Edward Morris, best-preserved Victorian in Green River, former Purple House lilac/pink, listed 2023-07-27. No photo viewed; roof/openings/porch INFERRED Victorian from notched 121m2 footprint; Overture height 4.6 understates.
Match: e996d234 v2 point-in, 121m2 at address; identity strong, form provisional. footprintProblem: no digitized nomination; anchor unverified.
u at -37deg from east, metres rel primary ring vertex-mean anchor. No args, writes candidate.gltf. No generator/textures. STAGE5 judge-fix round (HELD stage3, pending-rejudge); see README."""
FOOTPRINTS=[{'gersId': 'e996d234-e022-47c2-b5ed-3ef4ba43e383', 'version': 2, 'outline': [[-109.466568, 41.5303388], [-109.4666645, 41.5303935], [-109.4667339, 41.5303248], [-109.4667106, 41.5303116], [-109.4667394, 41.5302831], [-109.4666806, 41.5302498], [-109.4666517, 41.5302782], [-109.4666375, 41.5302701], [-109.466568, 41.5303388]]}]
import math, sys
from pathlib import Path
REF="100009187"; NAME='Morris House'; GERS="e996d234-e022-47c2-b5ed-3ef4ba43e383"
ANG=-37; EAVE=5.8; TOTAL=8.4
WALL=[0.68, 0.55, 0.80, 1]; ROOF=[0.24, 0.23, 0.30, 1]; ACCENT=[0.85, 0.52, 0.66, 1]; TEXTURE="clapboard"
ANCHOR=(-109.46666157777777, 41.53030985555555); WKB="010300000001000000090000000c570740dc5d5bc063e64c24e2c34440116dc7d4dd5d5bc0684128efe3c34440cf1bddf7de5d5bc0fe20dcaee1c3444094ec2296de5d5bc03f582140e1c344404cb0ee0edf5d5bc08d0f0e51e0c344405fab4e18de5d5bc0f3dab639dfc34440dc87179fdd5d5bc01064f327e0c3444095658863dd5d5bc0f9c500e4dfc344400c570740dc5d5bc063e64c24e2c34440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m total 9.0m; see README.')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # INFERRED/PROVISIONAL form (no nomination/photo viewed): massing follows the
    # notched footprint exactly in uv: main block + narrower rear wing.
    s.walls(-5.8,4.3,-2.3,7.2,0,5.8); s.walls(-3.4,2.8,-6.3,-2.3,0,5.0)
    s.roof_hip(-5.8,4.3,-2.3,7.2,5.8,8.4,inset=3.0,over=0.45)
    s.roof_gable(-3.4,2.8,-6.3,-2.3,5.0,7.0,axis="v",over=0.35)
    # Lilac walls (documented former scheme), pink accent band/door, dark glazing.
    s.band(-5.8,4.3,-2.3,7.2,0,0.55,mat="trim",off=0.1)
    s.band(-5.8,4.3,-2.3,7.2,5.55,5.85,mat="accent",off=0.12)
    # Regular inferred two-story window rhythm; one pink stained-glass light
    # (stained glass documented, its location inferred).
    s.win(((-1.3,7.2),(0.9,7.2)),0.5,1.15,0.55,2.95,"door")
    for u in (-4.0,2.9):
        s.win(((u-0.65,7.2),(u+0.65,7.2)),0.5,1.05,1.15,3.25,"rect","roof")
        s.win(((u-0.65,7.2),(u+0.65,7.2)),0.5,1.05,3.85,5.45,"rect","roof")
    s.win(((-0.85,7.2),(0.45,7.2)),0.5,1.0,3.85,5.45,"rect","accent")
    for side in (-5.8,4.3):
        for v in (0.2,3.2,6.0):
            s.win(((side,v-0.65),(side,v+0.65)),0.5,1.0,1.15,3.25,"rect","roof")
            s.win(((side,v-0.65),(side,v+0.65)),0.5,1.0,3.85,5.45,"rect","roof")
    for u in (-2.0,1.4):
        s.win(((u-0.6,-6.3),(u+0.6,-6.3)),0.5,0.95,1.1,3.0,"rect","roof")
        s.win(((u-0.6,-6.3),(u+0.6,-6.3)),0.5,0.95,3.6,4.9,"rect","roof")
    # Concrete entry steps (documented repaired); no invented porch/dormer/chimney.
    s.steps(((-1.3,7.2),(0.9,7.2)),0.5,w=2.0,top=0.55,n=3)
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3,wall_color=[1,1,1,1],extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":"HELD stage3 mean 1.90; stage5 fix pending independent re-judge; footprintProblem: unsure-match; see README"}))
