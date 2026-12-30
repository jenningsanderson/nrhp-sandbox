#!/usr/bin/env python3
"""Morgan, O. L. and Josephine, House (85001110) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Morgan 2st hip central gabled dormer half-round window rectangular bays hip entry porch drop siding shop wing.
Footprint: Overture 2026-12-16.0 GERS b947e98f-d8c2-4784-921c-3c9f4266ad30, 19.6 x 8.3 m in local u/v frame
(u at 30.0 deg from east), area 148.7 m2, rectangularity 0.91; sculpt
origin = footprint ring vertex-mean anchor (-122.7682039, 48.1173776), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "85001110"; NAME = 'Morgan, O. L. and Josephine, House'; GERS = "b947e98f-d8c2-4784-921c-3c9f4266ad30"
ANGLE = 30.0; EAVE = 6.4; TOTAL = 9.2
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7682039, 48.1173776)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'b947e98f-d8c2-4784-921c-3c9f4266ad30','version':1,
  'outline':[[-122.7680467,48.1173848],[-122.7681034,48.1174499],[-122.7681645,48.1174258],[-122.7682724,48.1173843],[-122.7682534,48.1173624],[-122.7683123,48.1173396],[-122.7682745,48.1172963],[-122.7680467,48.1173848]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -9.08, 10.51; V0, V1 = -5.15, 3.19   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,4.05,5.65,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.25,0.95,4.05,5.65,'rect')
    s.win(((U0,V1),(U0,V0)),0.75,0.95,4.05,5.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.25,0.95,4.05,5.65,'rect')
    s.win(((U1,V0),(U1,V1)),0.75,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,4.05,5.65,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,4.05,5.65,'rect')
    s.box((U0+U1)/2+1.6,(U0+U1)/2+4.0,V0-0.85,V0,0.45,EAVE-0.5,mat='wall')  # projecting bay
    s.box((U0+U1)/2+1.5,(U0+U1)/2+4.1,V0-0.95,V0,EAVE-0.5,EAVE-0.28,mat='roof')
    _pr=(U0+0.4,U1-0.4,V0-1.9,V0); s.box(_pr[0],_pr[1],_pr[2],_pr[3],0,0.42,mat='trim')  # porch deck
    s.box(_pr[0]-0.15,_pr[1]+0.15,_pr[2]-0.15,_pr[3]+0.15,2.85,3.0700000000000003,mat='roof')  # porch roof
    for _cu in [U0+0.7,(U0+U1)/2,U1-0.7]: s.column(_cu,V0-1.65,0.42,2.85,r=0.13)
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.2,3.38,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.5,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.4m/total 9.2m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
