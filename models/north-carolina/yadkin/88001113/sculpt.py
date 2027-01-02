#!/usr/bin/env python3
"""Second Yadkin County Jail (88001113), 241 E. Hemlock St., Yadkinville.
Evidence: NPS PDFs not digitized (placeholder); NARA nomination text read:
ca.1892 one-story hip-roofed brick jail 22x36 ft, two bays wide/four deep, original west
front with door+one window, four north windows, two south windows+door, east blank,
2/2 sash in segmental-arched openings, brick water table, asphalt shingle hip roof.
MATCH: score 34.1, dist 5.9m, margin 16.8; 82.7m2 ML footprint vs documented 73.6m2,
long axis east-west fits west front. Anchor=footprint vertex-mean.
Frame: u east along long axis (6deg), v north. No generator."""
import math, sys
from pathlib import Path
REF="88001113"; NAME="Second Yadkin County Jail"; GERS="212a698f-6b74-4b6f-be16-e159869a3e9a"
ANG=6; EAVE=3.6; TOTAL=5.4
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-80.65645903, 36.13596885)
FOOTPRINTS=[{'gersId': '212a698f-6b74-4b6f-be16-e159869a3e9a', 'version': 4, 'outline': [[-80.6565201, 36.1360003], [-80.6565104, 36.1359275], [-80.6563979, 36.1359374], [-80.6564077, 36.1360102], [-80.6565201, 36.1360003]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000aaaae16c042a54c0835f347568114240f85e3244042a54c04390831266114240706a566c022a54c0d2a68f6566114240ed157195022a54c0127640c868114240aaaae16c042a54c0835f347568114240",-80.65645903,36.13596885)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.3,5.3,-3.9,3.9,0,EAVE)
    s.roof_hip(-5.3,5.3,-3.9,3.9,EAVE,TOTAL,inset=2.4,over=0.35)
    # Stage 2: openings/features (documented elevations, segmental arches)
    Wf=((-5.3,3.9),(-5.3,-3.9)); N=((-5.3,3.9),(5.3,3.9)); Sf=((5.3,-3.9),(-5.3,-3.9))
    s.win(Wf,0.32,1.1,0.15,2.65,'door'); s.win(Wf,0.72,0.85,1.05,2.75,'arch')
    for t in (0.14,0.38,0.62,0.86):
        s.win(N,t,0.85,1.05,2.75,'arch')
    s.win(Sf,0.18,0.85,1.05,2.75,'arch'); s.win(Sf,0.82,0.85,1.05,2.75,'arch')
    s.win(Sf,0.50,1.05,0.15,2.65,'door')
    # Stage 3: materials/refinement (water table, eave band, west steps; east left blank)
    s.band(-5.3,5.3,-3.9,3.9,0.02,0.42,mat='trim',off=0.08)
    s.band(-5.3,5.3,-3.9,3.9,3.32,3.58,mat='trim',off=0.07)
    s.steps(Wf,0.32,w=1.7,top=0.28,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m inferred from documented 22x36ft one-story hip-roof form; no NPS photos digitized.",photo_credit="NPS PDFs not digitized; NARA nomination text")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
