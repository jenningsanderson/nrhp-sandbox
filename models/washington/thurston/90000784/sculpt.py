#!/usr/bin/env python3
"""Rochester Elementary School (90000784) — manual bespoke sculpt, Thurston County, Washington.
Evidence (S7 only; photos not digitized): Rochester Elementary 1st Georgian Revival brick U-plan hip dentillated cornice pilasters 12/12 awning sash pavilions pedimented entry gym adjoining.
Footprint: Overture 2026-12-16.0 GERS c75e2bd3-45c4-4861-a97f-41a678014ee4, 70.8 x 50.5 m in local u/v frame
(u at 89.7 deg from east), area 2419.2 m2, rectangularity 0.68; sculpt
origin = footprint ring vertex-mean anchor (-123.0963831, 46.8224003), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "90000784"; NAME = 'Rochester Elementary School'; GERS = "c75e2bd3-45c4-4861-a97f-41a678014ee4"
ANGLE = 89.7; EAVE = 4.8; TOTAL = 7.4
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-123.0963831, 46.8224003)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'c75e2bd3-45c4-4861-a97f-41a678014ee4','version':2,
  'outline':[[-123.0966611,46.8226211],[-123.0967017,46.8226218],[-123.0967111,46.8223671],[-123.0966716,46.8223664],[-123.0966816,46.8220935],[-123.0963954,46.8220886],[-123.096059,46.8220828],[-123.0960482,46.8223776],[-123.0961563,46.8223782],[-123.0961567,46.8223136],[-123.0961967,46.8223125],[-123.0961984,46.8222639],[-123.0963603,46.8222648],[-123.0963581,46.8226039],[-123.0962518,46.8226058],[-123.0962477,46.8227182],[-123.0966573,46.8227252],[-123.0966611,46.8226211]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -27.91, 28.74; V0, V1 = -19.21, 18.66   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.045,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.136,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.227,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.318,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.409,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.591,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.682,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.773,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.864,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.955,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.7,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.071,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.214,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.357,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.643,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.786,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.929,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.071,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.214,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.357,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.643,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.786,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.929,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.05,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.15,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.35,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.45,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.55,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.65,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.85,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.95,0.95,0.85,2.45,'rect')
    s.box((U0+U1)/2-2.6,(U0+U1)/2+2.6,V0-2.2,V0,0,0.45,mat='trim')  # portico deck
    for _cu in ((U0+U1)/2-2.3,(U0+U1)/2-0.8,(U0+U1)/2+0.8,(U0+U1)/2+2.3): s.column(_cu,V0-1.95,0.45,4.8,r=0.17)
    s.roof_gable((U0+U1)/2-2.8,(U0+U1)/2+2.8,V0-2.2,V0,4.8,6.3,axis='v',over=0.25)  # pediment
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.8m/total 7.4m from stories+photo proportion; Overture height 4.127414703369141 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
