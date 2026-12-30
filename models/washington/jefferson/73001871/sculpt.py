#!/usr/bin/env python3
"""Jefferson County Courthouse (73001871) — manual bespoke sculpt, Jefferson County, Washington.
Evidence (S7+photos): Jefferson County Courthouse clock tower 143ft red brick/grey stone Romanesque main 3st.
Footprint: Overture 2026-12-16.0 GERS 0f45f8d1-a932-49ce-be2f-783edd6ef879, 26.5 x 46.5 m in local u/v frame
(u at -57.7 deg from east), area 977.0 m2, rectangularity 0.79; sculpt
origin = footprint ring vertex-mean anchor (-122.7677197, 48.1121156), never NRHP point.
Footprint bounds lock plan/orientation/scale; form/features from nomination.
Clean standalone: `python sculpt.py` writes candidate.gltf beside this script.
No generator, no stage parameter, no photo textures."""
import json, math, struct, sys
from pathlib import Path
REF = "73001871"; NAME = 'Jefferson County Courthouse'; GERS = "0f45f8d1-a932-49ce-be2f-783edd6ef879"
ANGLE = -57.7; EAVE = 11.0; TOTAL = 14.0
WALL = [0.55, 0.34, 0.27, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-122.7677197, 48.1121156)
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0f45f8d1-a932-49ce-be2f-783edd6ef879','version':3,
  'outline':[[-122.7679432,48.1118685],[-122.7679197,48.1118641],[-122.7678978,48.1118722],[-122.7678933,48.1118904],[-122.7677339,48.1119565],[-122.7677091,48.1119527],[-122.7676886,48.1119612],[-122.7676845,48.1119752],[-122.7676962,48.111989],[-122.7677184,48.1119925],[-122.7677242,48.1119901],[-122.7677284,48.1119945],[-122.7676168,48.1120415],[-122.7676114,48.1120359],[-122.7675188,48.1120751],[-122.7674614,48.112101],[-122.7674662,48.1121046],[-122.7674504,48.1121109],[-122.7674458,48.112119],[-122.7674508,48.11213],[-122.7674567,48.1121354],[-122.7674658,48.1121383],[-122.7674752,48.1121388],[-122.767485,48.1121371],[-122.767494,48.1121335],[-122.7675091,48.1121487],[-122.7674947,48.1121556],[-122.7675665,48.1122297],[-122.7675804,48.1122433],[-122.7675771,48.1122491],[-122.7675755,48.1122558],[-122.7675761,48.1122617],[-122.7675816,48.11227],[-122.7675918,48.1122737],[-122.7676016,48.1122745],[-122.7676107,48.1122738],[-122.7676172,48.1122718],[-122.7676226,48.1122683],[-122.767627,48.1122628],[-122.7676296,48.1122574],[-122.7676288,48.112252],[-122.7677705,48.1121924],[-122.7677727,48.1121902],[-122.7677732,48.1121872],[-122.7677719,48.1121842],[-122.7677687,48.1121813],[-122.7677633,48.1121796],[-122.7677584,48.1121794],[-122.7677463,48.1121665],[-122.7678085,48.1121401],[-122.7678328,48.1121656],[-122.7678417,48.1121683],[-122.7678534,48.1121698],[-122.7678626,48.1121681],[-122.7678946,48.1121543],[-122.7678983,48.1121493],[-122.7679005,48.1121445],[-122.7678998,48.1121402],[-122.7680651,48.11207],[-122.7680884,48.1120744],[-122.7681071,48.1120665],[-122.7681155,48.112051],[-122.7681029,48.1120368],[-122.7680771,48.1120352],[-122.7679488,48.1118989],[-122.7679551,48.1118813],[-122.7679432,48.1118685]]},
]
footprints.use(FOOTPRINTS)

def footprint_pts():
    """Outline in metres from the mean of its points."""
    return footprints.metres()

PTS = footprint_pts()
T, _th = uv_transform(ANGLE)
_U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
U0, U1 = -10.81, 15.66; V0, V1 = -28.72, 17.8   # footprint bounds in u/v (m)

def build():
    s = UVSculptor(PTS, T, _th)
    # --- massing: footprint-locked main block + roof form (S7/photo) ---
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0+0*(U1-U0),U0+1*(U1-U0),V0+0*(V1-V0),V0+1*(V1-V0),EAVE,TOTAL,inset=2.6,over=0.35)
    # --- identity: openings / porch / tower from nomination + photo ---
    s.win(((U0,V0),(U1,V0)),0.071,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,0.85,2.45,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,4.52,6.12,'arch')
    s.win(((U0,V0),(U1,V0)),0.071,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.214,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.357,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.643,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.786,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.929,0.95,8.18,9.78,'arch')
    s.win(((U0,V0),(U1,V0)),0.5,1.15,0.12,2.45,'door')
    s.steps(((U0,V0),(U1,V0)),0.5,w=2.0,top=0.45,n=3)
    s.win(((U0,V1),(U0,V0)),0.056,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.278,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.389,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.611,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.722,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.944,0.95,0.85,2.45,'arch')
    s.win(((U0,V1),(U0,V0)),0.056,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.278,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.389,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.611,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.722,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.944,0.95,4.52,6.12,'arch')
    s.win(((U0,V1),(U0,V0)),0.056,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.167,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.278,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.389,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.5,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.611,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.722,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.833,0.95,8.18,9.78,'arch')
    s.win(((U0,V1),(U0,V0)),0.944,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.056,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.278,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.389,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.611,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.722,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.944,0.95,0.85,2.45,'arch')
    s.win(((U1,V0),(U1,V1)),0.056,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.278,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.389,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.611,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.722,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.944,0.95,4.52,6.12,'arch')
    s.win(((U1,V0),(U1,V1)),0.056,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.167,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.278,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.389,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.5,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.611,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.722,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.833,0.95,8.18,9.78,'arch')
    s.win(((U1,V0),(U1,V1)),0.944,0.95,8.18,9.78,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,0.85,2.45,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,4.52,6.12,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,4.52,6.12,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,4.52,6.12,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,4.52,6.12,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,4.52,6.12,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,4.52,6.12,'arch')
    s.win(((U1,V1),(U0,V1)),0.083,0.95,8.18,9.78,'arch')
    s.win(((U1,V1),(U0,V1)),0.25,0.95,8.18,9.78,'arch')
    s.win(((U1,V1),(U0,V1)),0.417,0.95,8.18,9.78,'arch')
    s.win(((U1,V1),(U0,V1)),0.583,0.95,8.18,9.78,'arch')
    s.win(((U1,V1),(U0,V1)),0.75,0.95,8.18,9.78,'arch')
    s.win(((U1,V1),(U0,V1)),0.917,0.95,8.18,9.78,'arch')
    _tc=((U0+U1)/2,(V0+V1)/2)  # tower centre (uv)
    s.box(_tc[0]-1.25,_tc[0]+1.25,_tc[1]-1.25,_tc[1]+1.25,0,41.1,mat='wall')  # square tower
    s.pyramid(_tc[0],_tc[1],1.55,1.55,41.1,43.0,mat='roof')  # pyramidal tower roof
    s.win(((U0,V0),(U1,V0)), 0.08, 0.7, 8.8, 10.3, 'arch')  # tower window
    # --- materials / refinement: foundation, cornice, dormers, chimneys ---
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.05)  # foundation/water table
    s.band(U0,U1,V0,V1,EAVE-0.32,EAVE,mat='trim',off=0.10)  # cornice/eave band
    s.band(U0,U1,V0,V1,3.67,3.85,mat='trim',off=0.04)  # story belt
    s.chimney(U0+(U1-U0)*0.72,(V0+V1)/2,TOTAL-1.6,TOTAL+0.85,w=0.78)
    s.box((U0+U1)/2-1.5,(U0+U1)/2+1.5,V0-0.2,V0+0.6,32.0,35.5,mat='trim')  # clock stage
    s.box((U0+U1)/2-3.0,(U0+U1)/2+3.0,(V0+V1)/2-3.0,(V0+V1)/2+3.0,11.0,36.0,mat='wall')  # wider clock tower stage  # judge fix (round 5)
    s.pyramid((U0+U1)/2,(V0+V1)/2,3.4,3.4,36.0,43.0,mat='roof')  # tower spire  # judge fix (round 5)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 11.0m/total 14.0m from stories+photo proportion; Overture height 12.448948860168457 noted.', photo_credit="NRHP nomination Photos PDF")
if __name__ == "__main__":
    res = write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"nrhpRef": REF, "overtureBuildingId": GERS,
                               "anchorLonLat": [ANCHOR[0], ANCHOR[1]],
                               "anchorMethod": "footprint vertex-mean (Overture 2026-12-16.0 WA cache)",
                               "overtureRelease": "2026-12-16.0"})
    print(REF, res)
