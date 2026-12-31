#!/usr/bin/env python3
"""Whalley, William, Homestead (88001127), Bristol County, RI.
Evidence: c.1815-1830 five-bay 1.5-story wood-shingle farmhouse, centre chimney, gable roof, faces south, east end close to Burchard Ave.
Evidence: Early 1-room gable ell lower than main at rear NW corner; modern 1-car garage attached to ell, vertical boarding.
Evidence: 6/6 sash, 6-panel centre door with pilasters/flat lintel/cornice, stone steps+foundation, parged brick chimney, bulkhead at west end of south facade.
Evidence: Barn south across yard + outbuilding/well behind: flagged, not modelled (main house only). Photo 3 south+east elevations.
Match: Chosen 628011a0 score28.4 dist11.6m (nearest <=25m, assumptive flagged): plan splits into main house south strip + rear ell/garage NW exactly as described; taller 8b5682bb 48m south is the barn across the yard (photo 1), rejected. Address in NRIS 33 Burchard Ave vs nomination 55 Burchard Ave noted.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="88001127"; NAME='Whalley, William, Homestead'; GERS="628011a0-4087-4f6f-bde3-c418260b6a85"
ANG=5; EAVE=3.3; TOTAL=6.4
WALL=[0.45, 0.38, 0.32, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.16876355555556, 41.54350155555556)
FOOTPRINTS=[
 {'gersId': '628011a0-4087-4f6f-bde3-c418260b6a85', 'version': 2, 'outline': [[-71.168794, 41.543523], [-71.16878, 41.543412], [-71.168633, 41.543422], [-71.168643, 41.5435], [-71.168755, 41.543492], [-71.168764, 41.543565], [-71.168857, 41.543558], [-71.168852, 41.543519], [-71.168794, 41.543523]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b5705985cdca51c0d9cf622992c54440020ea14acdca51c0812040868ec54440b00111e2caca51c0a5f622da8ec54440c26c020ccbca51c021b0726891c544405682c5e1ccca51c09ed1562591c544407f2f8507cdca51c00820b58993c54440d82c978dceca51c055bdfc4e93c544404f779e78ceca51c098e0d40792c54440b5705985cdca51c0d9cf622992c54440",-71.16876355555556,41.54350155555556)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-2.2,10,-9.7,-1,0,3.3); s.roof_gable(-2.2,10,-9.7,-1,3.3,6.4,axis='u',over=0.35)
    s.walls(-2.3,0.6,-1,7,0,2.8); s.roof_gable(-2.3,0.6,-1,7,2.8,5.0,axis='v',over=0.3)
    s.walls(-7.2,0.6,2.6,7,0,2.6); s.roof_gable(-7.2,0.6,2.6,7,2.6,4.6,axis='u',over=0.3)
    # stage-2 identity/openings
    for u in (-0.6,1.6,6.2,8.4): s.win(((-2.2,-9.7),(10,-9.7)),(u+2.2)/12.2,0.95,0.9,2.5)
    s.win(((-2.2,-9.7),(10,-9.7)),(3.9+2.2)/12.2,1.05,0.15,2.45,'door')
    s.steps(((-2.2,-9.7),(10,-9.7)),(3.9+2.2)/12.2,w=1.6,top=0.4,n=2)
    for v in (-7.5,-3.5): s.win(((10,-9.7),(10,-1)),(v+9.7)/8.7,0.95,0.9,2.5)
    s.win(((10,-9.7),(10,-1)),0.5,0.85,3.8,5.2)
    for u in (1,4,7): s.win(((-2.2,-1),(10,-1)),(u+2.2)/12.2,0.95,0.9,2.5)
    s.win(((-2.3,-1),(-2.3,7)),0.35,0.8,0.9,2.3); s.win(((-7.2,7),(0.6,7)),0.5,1.6,0.1,2.2,'door')
    s.box(-2.0,-0.4,-10.6,-9.6,0,0.75,mat='accent')
    # stage-3 materials/refinement
    s.band(-2.2,10,-9.7,-1,0,0.55,mat='accent',off=0.07)
    s.band(-2.2,10,-9.7,-1,3.05,3.3,mat='trim',off=0.09)
    s.box(3.15,4.65,-9.85,-9.55,2.45,2.75,mat='trim')
    s.chimney(3.9,-5.3,5.2,7.6,w=1.15,mat='trim')
    s.box(5.9,7.1,-8.2,-6.8,4.55,4.75,mat='accent')  # roof skylight in photo, no dormer
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3m/ridge 6.4m: 1.5-story farmhouse in photo; Overture height 5.60m is between eave and ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
