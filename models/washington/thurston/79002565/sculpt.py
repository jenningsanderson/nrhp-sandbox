#!/usr/bin/env python3
"""Women's Club (79002565) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Women's Club square 53x56ft 3st frame hip composition large hip dormers N/S/W bracketed cornice shingle 2nd/clapboard 1st west porch flat Tuscan columns.
Footprint: Overture 2026-12-16.0 GERS a196fe96-3af1-47b9-b88f-2391f8684a90, 19.2 x 17.9 m in local u/v frame
(u at -84.1 deg from east), area 343.2 m2, rectangularity 1.0; sculpt
origin = footprint ring vertex-mean anchor (-122.899417, 47.0397721), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "79002565"; NAME = "Women's Club"; GERS = "a196fe96-3af1-47b9-b88f-2391f8684a90"
ANGLE = -84.1; EAVE = 9.4; TOTAL = 12.2
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.899417, 47.0397721)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a196fe96-3af1-47b9-b88f-2391f8684a90','version':2,
  'outline':[[-122.8993129,47.0398667],[-122.8995473,47.0398502],[-122.8995211,47.0396774],[-122.8992867,47.039694],[-122.8993129,47.0398667]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -9.61, 9.61; V0, V1 = -8.94, 8.94   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V1),(U0,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,3.98,5.58,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,3.98,5.58,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,3.98,5.58,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,3.98,5.58,'rect')
    s.win(((U0,V1),(U0,V0)),0.125,0.95,7.12,8.72,'rect')
    s.win(((U0,V1),(U0,V0)),0.375,0.95,7.12,8.72,'rect')
    s.win(((U0,V1),(U0,V0)),0.625,0.95,7.12,8.72,'rect')
    s.win(((U0,V1),(U0,V0)),0.875,0.95,7.12,8.72,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U1,V1),(U0,V1)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,3.98,5.58,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,3.98,5.58,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,3.98,5.58,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,3.98,5.58,'rect')
    s.win(((U1,V1),(U0,V1)),0.125,0.95,7.12,8.72,'rect')
    s.win(((U1,V1),(U0,V1)),0.375,0.95,7.12,8.72,'rect')
    s.win(((U1,V1),(U0,V1)),0.625,0.95,7.12,8.72,'rect')
    s.win(((U1,V1),(U0,V1)),0.875,0.95,7.12,8.72,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.98,5.58,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.98,5.58,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.98,5.58,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.98,5.58,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,7.12,8.72,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,7.12,8.72,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,7.12,8.72,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,7.12,8.72,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.98,5.58,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.98,5.58,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.98,5.58,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,7.12,8.72,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,7.12,8.72,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,7.12,8.72,'rect')
    _pr=(U0-1.9,U0,V0+0.4,V1-0.4); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cv in [V0+0.7,(V0+V1)/2,V1-0.7]: s.column(U0-1.65,_cv,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.13,3.31,mat='trim',off=0.04)  # story belt
    s.dormer(U0+0.55,V0+(V1-V0)*0.5,'W',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 9.4m/total 12.2m from stories+photo proportion; Overture height 8.514925003051758 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
