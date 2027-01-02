#!/usr/bin/env python3
"""Gates County Courthouse (76001325), Court St., Gatesville.
Evidence: 1836 two-story T-shaped seven-bay Federal brick courthouse, stuccoed/rusticated masonry (1904), modillion cornice, projecting three-bay central pavilion, no porch, large fanlight with radiating muntins, central double door, 1904 cast-iron balcony to second-story door, 6/6 first and 9/9 second sash in pavilion, rear central ell + 1940 rear addition. NPS PDFs not digitized; NARA nomination text extract read, no photo viewed.
MATCH: Rejected nearest Gatesville Baptist Church (13.5m, score 51.5, wrong building by name). Chosen named 'Gates County Court House' 73.9m, score 39.5, name-sim 0.98, 587.5m2 T-plan (south crosspiece + north ell) fitting nomination; larger 1327m2 named footprint to south rejected as modern complex/oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg; rects/windows/features hand-specified below. No procedural generator."""
import math, sys
from pathlib import Path
REF="76001325"; NAME='Gates County Courthouse'; GERS="8c6b89fc-c975-4c2a-9cc3-7091fa5fd030"
ANG=0; EAVE=7.0; TOTAL=9.9
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.55, 0.42, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-76.75306252,36.40361903)
FOOTPRINTS=[
 {'gersId': '8c6b89fc-c975-4c2a-9cc3-7091fa5fd030', 'version': 2, 'outline': [[-76.7531964, 36.403535], [-76.7531946, 36.4034679], [-76.7528759, 36.4034734], [-76.7528777, 36.4035406], [-76.7529492, 36.4035393], [-76.7529541, 36.4037236], [-76.7529898, 36.4037229], [-76.7529902, 36.4037378], [-76.7531799, 36.4037345], [-76.7531789, 36.4037004], [-76.753178, 36.4036674], [-76.7531258, 36.4036683], [-76.7531222, 36.4035363], [-76.7531964, 36.403535]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000c15dac5e343053c04be5ed08a733424086a11f57343053c02fbe0dd6a4334240951c661e2f3053c029e73004a5334240d0d8f2252f3053c0dacde737a73342402963d751303053c04b13002da7334240e7b86466303053c0cb4f0537ad3342402e4e21fc303053c0b9122631ad33424058cdcefd303053c05a9423aead3342404ba07719343053c02ae27492ad33424062e24515343053c0e9b06774ac33424045847f11343053c00ebb945fab33424087318e36333053c049772167ab33424010b97427333053c0da9fd513a7334240c15dac5e343053c04be5ed08a7334240",-76.75306252,36.40361903)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hand-specified rects from footprint plan)
    s.walls(-12,16.6,-16.5,-8.8,0,7.0)
    s.roof_gable(-12,16.6,-16.5,-8.8,7.0,9.8,axis='u',over=0.35)
    s.walls(-5.3,10,-8.8,12.9,0,7.0)
    s.roof_gable(-5.3,10,-8.8,12.9,7.0,9.8,axis='v',over=0.35)
    # Stage 2: openings / bay rhythm
    s.win(((-12,-16.5),(16.6,-16.5)),0.07,1.05,1.0,3.2,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.21,1.05,1.0,3.2,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.5,1.05,1.0,3.2,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.79,1.05,1.0,3.2,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.93,1.05,1.0,3.2,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.07,1.05,4.1,6.6,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.21,1.05,4.1,6.6,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.35,1.05,4.1,6.6,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.65,1.05,4.1,6.6,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.79,1.05,4.1,6.6,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.93,1.05,4.1,6.6,'rect')
    s.win(((-12,-16.5),(16.6,-16.5)),0.35,1.15,0.2,3.1,'door')
    s.win(((-12,-16.5),(16.6,-16.5)),0.65,1.15,0.2,3.1,'door')
    s.win(((-12,-16.5),(16.6,-16.5)),0.5,1.5,0.2,3.2,'door')
    s.win(((-12,-16.5),(16.6,-16.5)),0.5,1.4,3.9,6.5,'door')
    s.win(((10,-8.8),(10,12.9)),0.2,1.0,1.0,3.0,'rect')
    s.win(((10,-8.8),(10,12.9)),0.45,1.0,1.0,3.0,'rect')
    s.win(((10,-8.8),(10,12.9)),0.7,1.0,1.0,3.0,'rect')
    s.win(((10,-8.8),(10,12.9)),0.9,1.0,1.0,3.0,'rect')
    s.win(((10,-8.8),(10,12.9)),0.2,1.0,4.1,6.6,'rect')
    s.win(((10,-8.8),(10,12.9)),0.45,1.0,4.1,6.6,'rect')
    s.win(((10,-8.8),(10,12.9)),0.7,1.0,4.1,6.6,'rect')
    s.win(((10,-8.8),(10,12.9)),0.9,1.0,4.1,6.6,'rect')
    s.win(((-5.3,-8.8),(-5.3,12.9)),0.3,1.0,1.0,3.0,'rect')
    s.win(((-5.3,-8.8),(-5.3,12.9)),0.6,1.0,1.0,3.0,'rect')
    s.win(((-5.3,-8.8),(-5.3,12.9)),0.88,1.0,1.0,3.0,'rect')
    s.win(((-5.3,12.9),(10,12.9)),0.3,1.0,4.1,6.6,'rect')
    s.win(((-5.3,12.9),(10,12.9)),0.7,1.0,4.1,6.6,'rect')
    # Stage 3: materials / documented features / refinement
    s.box(-2.2,6.8,-17.6,-16.5,6.9,9.9,mat='wall')  # projecting 3-bay central pavilion mass (approx)
    s.win(((-12,-17.65),(16.6,-17.65)),0.58,2.6,7.6,9.6,'disc')  # large fanlight in pavilion gable
    s.box(0.6,4.0,-17.9,-16.6,3.55,3.72,mat='trim')  # 1904 cast-iron balcony deck
    s.rail(((0.6,-17.85),(4.0,-17.85)),3.72,4.55,n=9)
    s.band(-12,16.6,-16.5,-8.8,6.7,7.0,mat='trim',off=0.08)  # modillion cornice band
    s.steps(((-12,-16.5),(16.6,-16.5)),0.58,w=2.6,top=0.4,n=2)  # granite steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from documented stories + footprint/Overture height where present; inference flagged in README.",photo_credit="No NPS photo viewed (not digitized); see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
