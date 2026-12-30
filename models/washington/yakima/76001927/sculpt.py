#!/usr/bin/env python3
"""Carbonneau Mansion (76001927) — manual bespoke sculpt, Yakima County, Washington.
Evidence (S7+photos): Cast-stone 2.5st gabled core, 3st turrets both front corners flat crenellated parapets, shingle gables/dormer.
Footprint: Overture 2026-12-16.0 GERS 331f3bae-f19d-438d-abe6-7122ca5d096a, 17.3 x 13.0 m in local u/v frame
(u at -89.2 deg from east), area 202.8 m2, rectangularity 0.9; sculpt
origin = footprint ring vertex-mean anchor (-120.5728036, 46.5914212), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "76001927"; NAME = 'Carbonneau Mansion'; GERS = "331f3bae-f19d-438d-abe6-7122ca5d096a"
ANGLE = -89.2; EAVE = 7.2; TOTAL = 10.0
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.36, 0.34, 0.32, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-120.5728036, 46.5914212)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'331f3bae-f19d-438d-abe6-7122ca5d096a','version':2,
  'outline':[[-120.5728693,46.5914285],[-120.5728423,46.5914285],[-120.5728403,46.5913385],[-120.5726983,46.5913405],[-120.5727013,46.5914965],[-120.5728703,46.5914945],[-120.5728693,46.5914285]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -8.22, 9.1; V0, V1 = -5.01, 7.94   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,axis='u',over=0.35)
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
    _tc=(U0+0.9,V0+0.9)  # tower centre (uv)
    s.cyl(_tc[0],_tc[1],1.45,0,9.399999999999999,mat='wall',seg=14)  # round tower/turret
    s.cyl(_tc[0],_tc[1],1.55,9.399999999999999,10.1,mat='trim',seg=14)  # battlement
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 5.0, 6.5, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.88,3.06,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.5,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.3,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.chimney(U0+(U1-U0)*0.57,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.cyl(U1-0.9,V0+0.9,1.35,0,9.6,mat='wall',seg=8)  # second polygonal front turret
    s.cyl(U1-0.9,V0+0.9,1.5,9.6,10.4,mat='trim',seg=8)  # crenellated cap
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.2m/total 10.0m from stories+photo proportion; Overture height 6.968984127044678 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
