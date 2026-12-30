#!/usr/bin/env python3
"""Tumwater Methodist Church (84003636) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7+photos): Tumwater Methodist church original exterior detailing annex imitates scale/materials east view (S7 continuation partial; photo-judged).
Footprint: Overture 2026-12-16.0 GERS 695adf3d-c3ac-4569-b1f2-efd8382d3ad0, 14.2 x 23.2 m in local u/v frame
(u at -89.0 deg from east), area 271.3 m2, rectangularity 0.82; sculpt
origin = footprint ring vertex-mean anchor (-122.9070639, 47.0141623), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "84003636"; NAME = 'Tumwater Methodist Church'; GERS = "695adf3d-c3ac-4569-b1f2-efd8382d3ad0"
ANGLE = -89.0; EAVE = 4.4; TOTAL = 8.2
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.9070639, 47.0141623)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'695adf3d-c3ac-4569-b1f2-efd8382d3ad0','version':2,
  'outline':[[-122.9068974,47.0141206],[-122.9068997,47.0142101],[-122.9070752,47.0142079],[-122.9070756,47.0142252],[-122.9072061,47.0142236],[-122.9072028,47.0140954],[-122.9070769,47.0140969],[-122.9070775,47.0141185],[-122.9068974,47.0141206]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -6.97, 7.21; V0, V1 = -10.67, 12.55   # footprint bounds in u/v (m)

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
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,8.1,mat='wall')  # square tower
    s.pyramid(_tc[0],_tc[1],1.55,1.55,8.1,11.6,mat='roof')  # spire
    s.box(_tc[0]-0.05,_tc[0]+0.05,_tc[1]-0.05,_tc[1]+0.05,11.6,12.5,mat='trim')  # cross stem
    s.box(_tc[0]-0.42,_tc[0]+0.42,_tc[1]-0.05,_tc[1]+0.05,12.05,12.2,mat='trim')  # cross arm
    s.win(((U1,V0),(U1,V1)), 0.08, 0.7, 2.2, 3.7, 'gothic')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.4m/total 8.2m from stories+photo proportion; Overture height 5.111007213592529 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
