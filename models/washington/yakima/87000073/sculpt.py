#!/usr/bin/env python3
"""Larson--Hellieson House (87000073) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Queen Anne intersecting gables pyramidal stair tower NE front porch Ionic columns. Shared GERS 87000073+87000087.
Footprint: Overture 2026-12-16.0 GERS 8e9948bf-d2b6-4747-a536-7cbde1bd87be, 52.6 x 37.8 m in local u/v frame
(u at -71.2 deg from east), area 1239.2 m2, rectangularity 0.62; sculpt
origin = footprint ring vertex-mean anchor (-120.5028958, 46.6082393), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "87000073"; NAME = 'Larson--Hellieson House'; GERS = "8e9948bf-d2b6-4747-a536-7cbde1bd87be"
ANGLE = -71.2; EAVE = 6.8; TOTAL = 9.8
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-120.5028958, 46.6082393)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'8e9948bf-d2b6-4747-a536-7cbde1bd87be','version':2,
  'outline':[[-120.5028294,46.6082646],[-120.5026816,46.6079632],[-120.5024725,46.6080119],[-120.5026935,46.6084616],[-120.5031342,46.6083591],[-120.5031194,46.6083276],[-120.503146,46.6083215],[-120.5030896,46.6082047],[-120.5028294,46.6082646]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -3.94, 19.75; V0, V1 = -5.8, 13.1   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.125,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.375,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.625,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.875,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.25,5.85,'rect')
    _pr=(U1,U1+1.9,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U1+1.65,_cv,0.42,2.85,r=0.13)
    _tc=(U1-0.9,V0+0.9)  # tower centre (uv)
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,9.1,mat='wall')  # square tower
    s.pyramid(_tc[0],_tc[1],1.55,1.55,9.1,11.0,mat='roof')  # pyramidal tower roof
    s.win(((U1,V0),(U1,V1)), 0.08, 0.7, 4.6, 6.1, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.4,3.58,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 9.8m from stories+photo proportion; Overture height 10.073898315429688 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
