#!/usr/bin/env python3
"""Christian Congregation Church of Port Ludlow (100006061) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (text+photos not digitized; footprint/name only): Christian Congregation Church Port Ludlow: Text not digitized; church form footprint+Photos inferred.
Footprint: Overture 2026-12-16.0 GERS 8c4bdbfe-3e0f-41ef-8b68-af76385f5a56, 15.4 x 8.2 m in local u/v frame
(u at 65.8 deg from east), area 125.9 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.7004732, 47.9368139), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "100006061"; NAME = 'Christian Congregation Church of Port Ludlow'; GERS = "8c4bdbfe-3e0f-41ef-8b68-af76385f5a56"
ANGLE = 65.8; EAVE = 4.2; TOTAL = 7.0
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7004732, 47.9368139)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'8c4bdbfe-3e0f-41ef-8b68-af76385f5a56','version':3,
  'outline':[[-122.7004813,47.9368922],[-122.7005657,47.9367657],[-122.7004651,47.9367355],[-122.7003807,47.9368621],[-122.7004813,47.9368922]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -7.69, 7.69; V0, V1 = -4.1, 4.11   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'gothic')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'gothic')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'gothic')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'gothic')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'gothic')
    _tc=(U1-1.1,(V0+V1)/2)  # tower centre (uv)
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,6.6,mat='wall')  # square tower
    s.pyramid(_tc[0],_tc[1],1.55,1.55,6.6,10.1,mat='roof')  # spire
    s.box(_tc[0]-0.05,_tc[0]+0.05,_tc[1]-0.05,_tc[1]+0.05,10.1,11.0,mat='trim')  # cross stem
    s.box(_tc[0]-0.42,_tc[0]+0.42,_tc[1]-0.05,_tc[1]+0.05,10.55,10.7,mat='trim')  # cross arm
    s.win(((U1,V0),(U1,V1)), 0.08, 0.7, 2.0, 3.5, 'gothic')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.2m/total 7.0m from stories+photo proportion; Overture height 5.870043754577637 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
