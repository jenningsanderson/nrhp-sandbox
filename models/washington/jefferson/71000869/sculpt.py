#!/usr/bin/env python3
"""Old German Consulate (71000869) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Old German Consulate Victorian French Renaissance 2 turrets granite foundation/pillars.
Footprint: Overture 2026-12-16.0 GERS 42181d67-63b8-4b86-92d6-06e0b27828db, 21.0 x 17.9 m in local u/v frame
(u at 31.3 deg from east), area 233.7 m2, rectangularity 0.62; sculpt
origin = footprint ring vertex-mean anchor (-122.7678315, 48.1109133), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "71000869"; NAME = 'Old German Consulate'; GERS = "42181d67-63b8-4b86-92d6-06e0b27828db"
ANGLE = 31.3; EAVE = 7.4; TOTAL = 10.6
WALL = [0.84, 0.78, 0.66, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-122.7678315, 48.1109133)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'42181d67-63b8-4b86-92d6-06e0b27828db','version':1,
  'outline':[[-122.7680045,48.1109524],[-122.7680395,48.1109381],[-122.7680289,48.1109266],[-122.7680334,48.1109248],[-122.7680106,48.1109],[-122.7680057,48.110902],[-122.7679642,48.1108568],[-122.7678809,48.1108909],[-122.7678617,48.1108684],[-122.7678638,48.1108631],[-122.767857,48.1108556],[-122.7678416,48.1108532],[-122.767829,48.110859],[-122.767826,48.1108662],[-122.7677844,48.1108845],[-122.7677792,48.110881],[-122.76777,48.1108771],[-122.7677565,48.1108755],[-122.7677424,48.1108746],[-122.7677266,48.1108777],[-122.7677167,48.1108809],[-122.7677066,48.1108896],[-122.7676999,48.1108966],[-122.7676967,48.1109024],[-122.7676964,48.1109119],[-122.7676987,48.1109196],[-122.7677042,48.110926],[-122.7677105,48.110932],[-122.7677198,48.1109368],[-122.7677259,48.110938],[-122.7677429,48.1109557],[-122.7677471,48.110954],[-122.7677854,48.1109958],[-122.7678303,48.1109774],[-122.7678397,48.1109876],[-122.7678684,48.1109759],[-122.7678707,48.1109784],[-122.7679454,48.1109478],[-122.7679546,48.1109578],[-122.7679944,48.1109414],[-122.7680045,48.1109524]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -12.16, 8.81; V0, V1 = -7.5, 10.38   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.9,TOTAL,inset=2.0,over=0.35)  # mansard/gambrel steep-hip approx
    s.band(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE-0.95,EAVE-0.75,mat='trim',off=0.12)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.125,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,0.85,2.45,'rect')
    s.win(((U0,V0),(U1,V0)),0.125,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.375,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.625,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.875,0.95,3.81,5.41,'rect')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,0.85,2.45,'rect')
    s.win(((U1,V1),(U0,V1)),0.167,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.5,0.95,3.81,5.41,'rect')
    s.win(((U1,V1),(U0,V1)),0.833,0.95,3.81,5.41,'rect')
    _tc=(U0+0.9,V0+0.9)  # tower centre (uv)
    s.cyl(_tc[0],_tc[1],1.45,0,9.6,mat='wall',seg=14)  # round tower/turret
    s.cone(_tc[0],_tc[1],1.75,9.6,11.4,mat='roof',seg=14)  # conical tower roof
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 5.2, 6.7, 'rect')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,2.96,3.14,mat='trim',off=0.04)  # story belt
    s.dormer(U0+(U1-U0)*0.25,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.dormer(U0+(U1-U0)*0.75,V0+0.55,'S',EAVE+0.25,w=1.15,h=1.45,depth=1.45)
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.cyl(U1-0.9,V0+0.9,1.35,0,9.8,mat='wall',seg=12)  # second turret
    s.cone(U1-0.9,V0+0.9,1.6,9.8,11.4,mat='roof',seg=12)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.4m/total 10.6m from stories+photo proportion; Overture height None noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
