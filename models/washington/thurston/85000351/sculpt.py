#!/usr/bin/env python3
"""Meyer House (85000351) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Meyer 2st concrete block imitating stone hip monumental entry columns balcony at eave belt/quoins darker block verandah S rounded portico/stairs.
Footprint: Overture 2026-12-16.0 GERS bbac7a19-f266-4d70-8b2a-f3b48a3db5d4, 14.5 x 15.1 m in local u/v frame
(u at -86.7 deg from east), area 181.8 m2, rectangularity 0.83; sculpt
origin = footprint ring vertex-mean anchor (-122.893083, 47.0545396), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "85000351"; NAME = 'Meyer House'; GERS = "bbac7a19-f266-4d70-8b2a-f3b48a3db5d4"
ANGLE = -86.7; EAVE = 6.8; TOTAL = 9.4
WALL = [0.78, 0.74, 0.66, 1]; ROOF = [0.4, 0.36, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-122.893083, 47.0545396)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'bbac7a19-f266-4d70-8b2a-f3b48a3db5d4','version':2,
  'outline':[[-122.8930977,47.054461],[-122.8930021,47.0544648],[-122.8930085,47.0545411],[-122.8929882,47.0545418],[-122.8929919,47.0545858],[-122.8930684,47.0545829],[-122.8930693,47.0545936],[-122.8931489,47.0545905],[-122.8931479,47.054579],[-122.8931911,47.0545773],[-122.8931827,47.0544773],[-122.8930994,47.0544806],[-122.8930977,47.054461]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -5.9, 8.61; V0, V1 = -7.94, 7.19   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.25,5.85,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.25,5.85,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.25,5.85,'rect')
    _pr=(U0-1.9,U0,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U0-1.65,_cv,0.42,2.85,r=0.13)
    _pw=(U1,U1+1.9,V0-1.9,V1-0.4); s.box(_pw[0],_pw[1],_pw[2],_pw[3],0,0.42,mat='trim')  # wrap return
    s.box(_pw[0]-0.15,_pw[1]+0.15,_pw[2]-0.15,_pw[3]+0.15,2.85,3.0700000000000003,mat='roof')
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.4,3.58,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.8m/total 9.4m from stories+photo proportion; Overture height 5.776001453399658 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
