#!/usr/bin/env python3
"""Wilmington Trust Company Bank (82 E. Main St., Newark).
Evidence: Text Sec.7: one-story rectangular brick, cast cement/concrete Neo-Classical facade imitative of granite, yellow brick stretcher side/rear, south facade three bays with colossal Corinthian pilasters supporting dentiled entablature, two double-tier 24/24 windows with circular fanlights, side round-arched fanlight windows with keystones, central glass double door with architrave/bracketed cornice. Photo p.1 viewed: tall arched windows, parapet, pilasters.
MATCH: REASSIGNED: top candidates ddca5fa7 'Green Mansion' (94-96 E. Main, separate NRHP 83001395) and its merged Hyatt footprint are rejected. Chosen footprint 4f6878a0 v1 named 'M&T Bank' (M&T acquired Wilmington Trust; bank still operates there), north side of E. Main west of Green Mansion at 82 E. Main, 12.5 m south frontage with long rear extension. Not in matcher top-5 because NRHP point sits ~45 m east. Identity confident on name succession+address order+form.
Frame u at 0 deg from east; anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002351"; NAME="Wilmington Trust Company Bank"; GERS="4f6878a0-b00d-4e33-ba2a-4263de2bfb55"
ANG=0; EAVE=7.6; TOTAL=8.4
WALL=[0.72, 0.58, 0.34, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"  # stage-5: yellow-brick wall; stone facade is trim
ANCHOR=(-75.750164, 39.68357211818182)
FOOTPRINTS=[
 {'gersId': '4f6878a0-b00d-4e33-ba2a-4263de2bfb55', 'version': 1, 'outline': [[-75.7502208, 39.6835786], [-75.7501952, 39.6833892], [-75.7501918, 39.6833722], [-75.7500455, 39.6833831], [-75.7500485, 39.683403], [-75.7500852, 39.6836751], [-75.7501745, 39.6836673], [-75.7501812, 39.6837178], [-75.7502134, 39.6837158], [-75.7502121, 39.6836972], [-75.7502358, 39.683694], [-75.7502208, 39.6835786]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000c000000da311a9e03f052c06b9fe9807fd743406f67ba3203f052c045381c4c79d743408dae772403f052c06fff80bd78d74340c440d7be00f052c0ce91f01879d743407d7a6ccb00f052c0807edfbf79d74340accd5a6501f052c076cb69aa82d74340c3f2e7db02f052c01d6cfb6882d74340bd0402f802f052c0b6589b1084d743405881107f03f052c01661d4ff83d7434010a49c7903f052c0f22ecd6383d74340755204dd03f052c0583cf54883d74340da311a9e03f052c06b9fe9807fd74340",-75.750164,39.68357211818182)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5: cast-cement stone (trim) on the south facade only; side/rear
    # walls of the front block and the rear extension are yellow brick (wall).
    s.walls(-2,10,-21,-7,0,7.6,sides="NEW")
    s.seg((10,-21),(-2,-21),0,7.6,mat='trim')  # stone south facade
    s.box(-2.3,10.3,-21.3,-6.7,7.6,8.15,mat='trim')  # parapet/entablature cap
    s.walls(-3.5,6,-7,15,0,6.2)  # yellow-brick rear extension in footprint
    s.box(-3.7,6.2,-7,15.2,6.2,6.55,mat='roof')
def openings(s):
    for u in (0.2,7.8): s.win(((u-0.9,-21),(u+0.9,-21)),0.5,1.9,1.1,6.3,"arch")
    s.win(((-2,-21),(10,-21)),0.5,2.0,0.1,3.6,"door")
    s.win(((3.1,-21),(4.9,-21)),0.5,1.7,4.0,6.3,"arch")
    for v in (-18,-14.5,-11):
        s.win(((-2,v-0.6),(-2,v+0.6)),0.5,1.25,1.4,5.6,"arch")
        s.win(((10,v+0.6),(10,v-0.6)),0.5,1.25,1.4,5.6,"arch")
    for v in (-2,3,8,13): s.win(((6,v+0.5),(6,v-0.5)),0.5,1.0,1.6,4.6,"arch")
def refine(s):
    for u in (-1.6,2.2,5.8,9.6): s.box(u-0.42,u+0.42,-21.35,-20.95,0.4,7.0,mat='trim')  # colossal pilasters
    s.band(-2,10,-21,-7,6.9,7.6,mat='trim',off=0.14)  # dentiled entablature
    s.band(-2,10,-21,-7,0,0.7,mat='trim',off=0.1)
    s.steps(((-2,-21),(10,-21)),0.5,w=2.6,top=0.4,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories + photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
