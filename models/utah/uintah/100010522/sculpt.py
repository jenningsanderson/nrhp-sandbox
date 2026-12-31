#!/usr/bin/env python3
"""Wong Sing Warehouse (7267 E. US-40/191, Fort Duchesne).
Evidence: Wong Sing Warehouse, Fort Duchesne (listed 2024): nomination Text and Photos PDFs not digitized at NPS (placeholder PDFs), so form is inferred only from warehouse type and the 8.1x15.9 m footprint: single-story rectangular warehouse, gable roof, large loading door, sparse small windows. Materials/heights are labelled inference, to be revised when nomination is posted.
MATCH: Score 38.4 with margin, 1.6 m, 122 m2; match strong, form evidence weak (no nomination).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="100010522"; NAME='Wong Sing Warehouse'; GERS="680d9bad-ced0-499c-a010-1310392f0b36"
ANG=0; EAVE=4.6; TOTAL=6.8
WALL=[0.66, 0.64, 0.6, 1]; ROOF=[0.48, 0.47, 0.45, 1]; ACCENT=[0.4, 0.39, 0.37, 1]; TEXTURE="stucco"  # neutral palette: materials undocumented, inference labelled
ANCHOR=(-109.8637835, 40.302557275)
FOOTPRINTS=[
 {'gersId': '680d9bad-ced0-499c-a010-1310392f0b36', 'version': 1, 'outline': [[-109.8637373, 40.3026278], [-109.8638328, 40.3026278], [-109.8638266, 40.3024891], [-109.8637373, 40.3024844], [-109.8637373, 40.3026278]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000076f5cf7847775bc023eefb81bc264440934d5e0949775bc023eefb81bc2644408d1a5def48775bc0c0f27bf6b726444076f5cf7847775bc06cc60ecfb726444076f5cf7847775bc023eefb81bc264440",-109.8637835,40.302557275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-4.1854,3.9222,-8.0556,7.7958,0,0.4,mat='trim')
    s.walls(-3.9854,3.7222,-7.8556,7.5958,0.4,4.6)
    s.roof_gable(-3.9854,3.7222,-7.8556,7.5958,4.6,6.8,axis='v',over=0.4)  # ridge N-S
    W((3.7222,-7.8556),(-3.9854,-7.8556),[0.5],2.6,0.4,3.6,'door')  # loading door south gable
    # stage 5: undocumented side windows, north door and trim band removed;
    # only footprint-rooted volume + single labelled-inference loading door remain
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 6.8 m inferred warehouse proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
