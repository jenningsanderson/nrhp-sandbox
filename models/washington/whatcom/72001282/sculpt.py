#!/usr/bin/env python3
"""Gamwell House (72001282) — manual bespoke sculpt, Whatcom County, Washington.
Evidence (S7+photos): Gamwell 3st wood Victorian (S7 exterior sparse; photo-judged).
Footprint: Overture 2026-12-16.0 GERS db6c3243-b568-4672-a517-c0004039c4d7, 22.0 x 14.5 m in local u/v frame
(u at 1.5 deg from east), area 216.8 m2, rectangularity 0.68; sculpt
origin = footprint ring vertex-mean anchor (-122.4968095, 48.7237881), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "72001282"; NAME = 'Gamwell House'; GERS = "db6c3243-b568-4672-a517-c0004039c4d7"
ANGLE = 1.5; EAVE = 7.6; TOTAL = 10.8
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.4968095, 48.7237881)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'db6c3243-b568-4672-a517-c0004039c4d7','version':2,
  'outline':[[-122.4966184,48.7237797],[-122.4966206,48.723829],[-122.4967039,48.7238274],[-122.4967043,48.7238372],[-122.4968317,48.7238347],[-122.4968325,48.7238513],[-122.4968454,48.7238533],[-122.4968679,48.7238508],[-122.496872,48.7238436],[-122.496871,48.723813],[-122.4968817,48.7238129],[-122.4968812,48.7237965],[-122.4969015,48.7237927],[-122.4969078,48.7237876],[-122.4969085,48.7237762],[-122.4969029,48.7237692],[-122.4968909,48.7237651],[-122.4968781,48.7237667],[-122.4968652,48.7237597],[-122.4968796,48.7237482],[-122.4969171,48.7237475],[-122.496916,48.7237208],[-122.4967584,48.7237236],[-122.4967591,48.7237407],[-122.4966981,48.7237418],[-122.4966988,48.723759],[-122.4966261,48.7237603],[-122.4966269,48.7237796],[-122.4966184,48.7237797]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.02, 14.0; V0, V1 = -7.23, 7.27   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='u',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.89,5.49,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.89,5.49,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.89,5.49,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.89,5.49,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,3.89,5.49,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.89,5.49,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,3.89,5.49,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.89,5.49,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.89,5.49,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.89,5.49,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,3.89,5.49,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,3.89,5.49,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,3.89,5.49,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    _pw=(U1,U1+1.9,V0-1.9,V1-0.4); s.box(_pw[0],_pw[1],_pw[2],_pw[3],0,0.42,mat='trim')  # wrap return
    s.box(_pw[0]-0.15,_pw[1]+0.15,_pw[2]-0.15,_pw[3]+0.15,2.85,3.0700000000000003,mat='roof')
    _tc=(U0+0.9,V0+0.9)  # tower centre (uv)
    s.cyl(_tc[0],_tc[1],1.45,0,9.6,mat='wall',seg=14)  # round tower/turret
    s.cone(_tc[0],_tc[1],1.75,9.6,11.4,mat='roof',seg=14)  # conical tower roof
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 5.3999999999999995, 6.8999999999999995, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.04,3.22,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6m/total 10.8m from stories+photo proportion; Overture height 8.313192367553711 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
