#!/usr/bin/env python3
"""Giffin House (85001314), NH 10, Goshen. Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF p.1. 1835 Mill Village schoolhouse, 1-story plank/clapboard 18x27ft, granite foundation, asphalt gable, door eastern extreme of south elevation in enclosed 1-bay gable entry porch, irregular 2/2 sash plain surrounds, 3x1-bay ell west on concrete piers gable/clapboard; garage N separate. Photo: white walls, dark shingle steep roof, 5-window band south, entry porch right/east, ell left/west, brick chimney.
MATCH: Chosen 72f4043f 94.8m2 dist21.3 score18.7 nearest <=25m assumptive identity_held: complex outline main+west ell+entry porch, main block modelled 8.5x5.9m vs nomination 27x18ft; area ~2x main (ell/porch/merge). Rejected farther Route-10 cluster candidates 90m+ (Burford/Pike houses). Anchor=footprint ring vertex-mean, never NRHP point [-72.14745639499995, 43.299036181000076].
Frame: u at 24.8deg, explicit blocks in build(); front/openings per evidence. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001314"; NAME="Giffin House"; GERS="72f4043f-d22b-4f09-9851-9f9e0e4122c3"
ANG=24.8; EAVE=3.0; TOTAL=6.1
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.28, 0.27, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-72.14710781666666, 43.29907476666667)
FOOTPRINTS=[{"gersId": "72f4043f-d22b-4f09-9851-9f9e0e4122c3", "version": 2, "outline": [[-72.1471051, 43.2990429], [-72.1470086, 43.2990741], [-72.1470461, 43.2991405], [-72.1472017, 43.2990878], [-72.1471668, 43.2990448], [-72.1471186, 43.2990585], [-72.1471051, 43.2990429]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ca64822b6a0952c0eecca90947a64540c54ec296680952c0524a630f48a6454047a00b34690952c05d34643c4aa6454099daadc06b0952c0f9d04f8248a64540a5434c2e6b0952c0f9049a1947a6454088e821646a0952c0a08b868c47a64540ca64822b6a0952c0eecca90947a64540",-72.14710781666666,43.29907476666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing: footprint-rooted blocks, gable roofs per nomination/photo
    s.walls(-2.6,5.9,-4.4,1.5,0,3.0)
    s.roof_gable(-2.6,5.9,-4.4,1.5,3.0,6.1,axis="u",over=0.32)
    s.walls(-7.4,-2.6,-3.2,1.2,0,2.7)
    s.roof_gable(-7.4,-2.6,-3.2,1.2,2.7,5.2,axis="u",over=0.32)
    s.walls(4.6,6.2,-5.6,-4.4,0,2.5)
    s.roof_gable(4.6,6.2,-5.6,-4.4,2.5,3.7,axis="v",over=0.32)
    # Stage 2 openings/features per Section 7/photo bay rhythm
    s.win(((5.9,-4.4),(-2.6,-4.4)),0.38,0.8,1.05,2.6)
    s.win(((5.9,-4.4),(-2.6,-4.4)),0.52,0.8,1.05,2.6)
    s.win(((5.9,-4.4),(-2.6,-4.4)),0.66,0.8,1.05,2.6)
    s.win(((5.9,-4.4),(-2.6,-4.4)),0.8,0.8,1.05,2.6)
    s.win(((5.9,-4.4),(-2.6,-4.4)),0.93,0.8,1.05,2.6)
    s.win(((6.2,-5.6),(4.6,-5.6)),0.5,1.0,0.2,2.45,'door')
    s.win(((-2.6,-3.2),(-7.4,-3.2)),0.5,0.85,1.0,2.45)
    s.win(((5.9,-4.4),(5.9,1.5)),0.5,0.85,1.05,2.6)
    s.win(((5.9,-4.4),(5.9,1.5)),0.5,0.65,3.7,4.8)
    s.win(((-7.4,1.2),(-7.4,-3.2)),0.5,0.8,1.0,2.45)
    s.win(((-7.4,1.5),(5.9,1.5)),0.3,0.85,1.05,2.6)
    s.win(((-7.4,1.5),(5.9,1.5)),0.6,0.85,1.05,2.6)
    s.win(((-7.4,1.5),(5.9,1.5)),0.85,0.85,1.05,2.6)
    # Stage 3 materials/refinement: chimneys, foundation/eave bands, porch/steps
    s.chimney(-1.9,-1.45,3.0,6.9,w=0.8,mat='accent')
    s.band(-2.6,5.9,-4.4,1.5,0,0.5,mat='trim',off=0.07)
    s.band(-7.4,-2.6,-3.2,1.2,0,0.4,mat='trim',off=0.07)
    s.steps(((6.2,-5.6),(4.6,-5.6)),0.5,w=1.6,top=0.2,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 6.1m from 1.5-story (Giffin 1-story) form, nomination dimensions and photo roof pitch; Overture height not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
