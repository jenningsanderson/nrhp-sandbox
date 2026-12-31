#!/usr/bin/env python3
"""Alkabo School (1933-34), N end Main St, Alkabo. Section 7 read (Photos not digitized): story-and-a-half wood-frame wood-siding school on tall cast-concrete foundation (6.5ft above grade south, gymnasium basement), hipped roof weathered cedar shingles, gabled entry projection ~7ft from main massing with paired entry doors + signboard above, tall classroom windows with 6-pane ventilating sash upper portion. Footprint 22.4x13.5m with south entry notch. Match: certain: 3.1m, score 61.9, Overture name Alkabo School. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="10000997"; NAME='Alkabo School'; GERS="21f86a85-db7a-42cd-9fdf-11e7d171d48e"
ANG=0; EAVE=5.2; TOTAL=8.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-103.8869996,48.86614572857143)
FOOTPRINTS=[
 {"gersId": "21f86a85-db7a-42cd-9fdf-11e7d171d48e", "version": 2, "outline": [[-103.8868608, 48.8662067], [-103.8871599, 48.8661991], [-103.887155, 48.8661158], [-103.8870544, 48.8661184], [-103.8870524, 48.8660842], [-103.8868539, 48.8660892], [-103.8868608, 48.8662067]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ae06cd53c2f859c0bd0974dcdf6e4840a634513ac7f859c08e29b39cdf6e4840e8dec325c7f859c042c6ede1dc6e48407771d17fc5f859c05f3bbdf7dc6e4840a7f56d77c5f859c08a4ad9d8db6e48402035dc36c2f859c09bb5ca02dc6e4840ae06cd53c2f859c0bd0974dcdf6e4840",-103.8869996,48.86614572857143)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-11,11,-6,6,0,2.0,mat="trim")        # tall concrete foundation/gym basement
    s.walls(-11,11,-6,6,2.0,5.2)                 # story-and-a-half frame school
    s.roof_hip(-11,11,-6,6,5.2,8.6,5.0,over=0.45)
    s.walls(-2.2,2.2,-8.4,-6,0,4.6)              # south entry projection
    s.roof_gable(-2.2,2.2,-8.4,-6,4.6,6.2,axis="v",over=0.3)
def identity(s):
    s.win(((-2.2,-8.4),(2.2,-8.4)),0.5,1.9,0.4,3.2,"door")     # paired doors
    for u in (-8.5,-5.5,5.5,8.5):
        s.win(((-11,-6),(11,-6)),(u+11)/22,1.7,2.5,5.0)
        s.win(((11,6),(-11,6)),(11-u)/22,1.7,2.5,5.0)
    for v in (-3.5,0,3.5):
        s.win(((11,-6),(11,6)),(v+6)/12,1.5,2.5,5.0)
        s.win(((-11,6),(-11,-6)),(6-v)/12,1.5,2.5,5.0)
    for u in (-8,-4,0,4,8): s.win(((-11,-6),(11,-6)),(u+11)/22,1.2,0.5,1.7)  # basement
def finish(s):
    s.box(-2.3,2.3,-8.55,-8.35,3.35,3.95,mat="trim")            # signboard above doors
    s.band(-11,11,-6,6,1.9,2.15,mat="trim",off=0.08)
    s.chimney(7,0,7.2,9.2,0.8,mat="wall")
    s.steps(((-2.2,-8.4),(2.2,-8.4)),0.5,w=2.6,top=0.4,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/ridge 8.6m incl tall foundation; Overture height 25.6m rejected as outlier.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
