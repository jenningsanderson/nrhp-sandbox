#!/usr/bin/env python3
"""Starrett House (70000641) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Starrett Carpenter Gothic tower dome 8 little gables widow's walk gable ornaments star/sunrise.
Footprint: Overture 2026-12-16.0 GERS 6bf63991-824c-40bd-93b9-a67681cf5a86, 19.0 x 14.5 m in local u/v frame
(u at -57.1 deg from east), area 218.7 m2, rectangularity 0.79; sculpt
origin = footprint ring vertex-mean anchor (-122.7579653, 48.117826), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "70000641"; NAME = 'Starrett House'; GERS = "6bf63991-824c-40bd-93b9-a67681cf5a86"
ANGLE = -57.1; EAVE = 7.2; TOTAL = 10.4
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7579653, 48.117826)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'6bf63991-824c-40bd-93b9-a67681cf5a86','version':1,
  'outline':[[-122.7579472,48.1179034],[-122.75799,48.117948],[-122.7581017,48.1179002],[-122.7580556,48.1178522],[-122.7580798,48.1178419],[-122.7580433,48.1178039],[-122.7580252,48.1178116],[-122.7579996,48.1177831],[-122.7580045,48.1177658],[-122.757974,48.1177619],[-122.7579691,48.1177791],[-122.7579382,48.1177919],[-122.7579336,48.1178031],[-122.757922,48.1177935],[-122.7578892,48.1178078],[-122.7578762,48.1177944],[-122.7578413,48.117809],[-122.7578323,48.1178268],[-122.7579179,48.1179159],[-122.7579472,48.1179034]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -12.39, 6.58; V0, V1 = -6.19, 8.35   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
    s.roof_gable(U0+(U1-U0)*0.28,U0+(U1-U0)*0.72,V0,V1,EAVE,TOTAL-0.25,axis='v',over=0.35)  # cross gable
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.167,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.833,0.95,3.73,5.33,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,3.73,5.33,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.73,5.33,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.73,5.33,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,3.73,5.33,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,3.73,5.33,'rect')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    _tc=(U0+0.9,V0+0.9)  # tower centre (uv)
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,10.6,mat='wall')  # square tower
    s.pyramid(_tc[0],_tc[1],1.55,1.55,10.6,12.5,mat='roof')  # pyramidal tower roof
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 5.0, 6.5, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.88,3.06,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.2m/total 10.4m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
