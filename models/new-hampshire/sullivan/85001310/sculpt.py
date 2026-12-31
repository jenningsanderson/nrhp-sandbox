#!/usr/bin/env python3
"""Cote House (85001310), Goshen Center Rd., Goshen. Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF p.1. c.1846 1.5-story former Goshen Center schoolhouse, plank/clapboard, 24x22ft 2x3 bays, fieldstone/granite foundation, asphalt gable, off-centre entry 4-light transom, shed outhouse NW (not modelled). Photo: dark clapboard, white corner boards/trim, steep light shingle roof, 2 large south sash, east gable door+window.
MATCH: REJECTED top 1e05f1ed 36.1m2 dist10.4 score29.6: 9.9x3.7m sliver cannot be 24x22ft schoolhouse (fragment/outbuilding). Reassigned 8d7462aa 98.5m2 10.6x9.3m dist15.9 score24.1 OSM house, nearest defensible <=25m assumptive identity_held; footprint ~2x nomination area (enlargement/merge), stage-5 model at nominated size inside footprint. Anchor=footprint ring vertex-mean, never NRHP point [-72.11716666999996, 43.29566530300008].
Frame: u at 14.4deg, explicit blocks in build(); front/openings per evidence. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001310"; NAME="Cote House"; GERS="8d7462aa-a9bd-4732-94ca-045fce756a7a"
ANG=14.4; EAVE=3.0; TOTAL=6.0
WALL=[0.36, 0.24, 0.19, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1172866, 43.29547865)
FOOTPRINTS=[{"gersId": "8d7462aa-a9bd-4732-94ca-045fce756a7a", "version": 2, "outline": [[-72.1172375, 43.2955314], [-72.1173647, 43.2955075], [-72.1173357, 43.2954259], [-72.1172085, 43.2954498], [-72.1172375, 43.2955314]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005917b7d1800752c076f810f9d3a545401c0d3be7820752c0821c9430d3a54540cf89986d820752c018721184d0a545400c941458800752c00c4e8e4cd1a545405917b7d1800752c076f810f9d3a54540",-72.1172866,43.29547865)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage6: nominated 24x22ft (7.3x6.7m) schoolhouse CENTRED in the oversized
    # footprint (placement flagged: footprint ~2x nomination area, identity held);
    # documented shed outhouse NW modelled in the leftover NW space.
    s.walls(-3.65,3.65,-3.35,3.35,0,3.0)
    s.roof_gable(-3.65,3.65,-3.35,3.35,3.0,5.6,axis="u",over=0.32)
    s.win(((3.65,-3.35),(-3.65,-3.35)),0.3,0.95,1.0,2.65)
    s.win(((3.65,-3.35),(-3.65,-3.35)),0.7,0.95,1.0,2.65)  # two large south sash
    s.win(((3.65,-3.35),(3.65,3.35)),0.3,1.0,0.2,2.5,'door')  # off-centre east entry
    s.win(((3.65,-3.35),(3.65,3.35)),0.3,1.0,2.55,2.9)  # 4-light transom
    s.win(((3.65,-3.35),(3.65,3.35)),0.72,0.8,1.0,2.6)
    s.win(((3.65,-3.35),(3.65,3.35)),0.5,0.6,3.7,4.7)
    s.win(((-3.65,3.35),(3.65,3.35)),0.35,0.9,1.0,2.6)
    s.win(((-3.65,3.35),(3.65,3.35)),0.7,0.9,1.0,2.6)
    s.win(((-3.65,3.35),(-3.65,-3.35)),0.5,0.8,1.0,2.6)
    s.win(((-3.65,3.35),(-3.65,-3.35)),0.5,0.6,3.7,4.7)
    s.chimney(-2.7,0,3.4,6.0,w=0.45,mat='wall')  # small rear chimney per photo
    s.band(-3.65,3.65,-3.35,3.35,0,0.5,mat='roof',off=0.07)  # fieldstone/granite foundation
    s.band(-3.65,3.65,-3.35,3.35,2.75,3.0,mat='trim',off=0.08)
    for cu in (-3.65,3.65):
     for cv in (-3.35,3.35): s.box(cu-0.13,cu+0.13,cv-0.13,cv+0.13,0.5,3.0,mat='trim')  # white corner boards
    s.box(3.65,3.83,-1.9,-0.5,2.5,2.95,mat='trim')  # entry transom surround
    s.steps(((3.65,-3.35),(3.65,3.35)),0.3,w=1.6,top=0.2,n=2)
    # documented shed outhouse NW (small, inferred size)
    s.walls(-5.0,-3.9,2.7,4.1,0,2.1)
    s.roof_shed_v(-5.0,-3.9,2.7,4.1,2.1,2.5,over=0.15)
    s.win(((-3.9,2.7),(-3.9,4.1)),0.5,0.7,0.15,1.85,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/ridge 5.6m, chimney total 6.0m; plan rescaled to nominated 24x22ft inside enlarged footprint.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
