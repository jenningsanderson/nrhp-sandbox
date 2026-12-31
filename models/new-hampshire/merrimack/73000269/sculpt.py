#!/usr/bin/env python3
"""Old Post Office (73000269), N. State St., between Capitol and Park St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Old Post Office (now Legislative Office Building): 2 full stories gray Concord granite, steep hipped slate roof, 8 granite dormers false gables/ball finials, partial 3rd story, east recessed porch 3 flattened Gothic arches on polished columns, arched 1st-story windows, large rectangular courtroom windows above, 3 tall chimneys, 2-story flat-roof 80x65ft addition. Photo 1 viewed.
MATCH: Top candidate d548e646 score90 point-in-footprint, name Legislative Office Building = same building renamed; confident. Merged with addition (1880m2).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 22deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000269"; NAME="Old Post Office"; GERS="d548e646-6f5a-4bcb-baf6-9be2781e9e9d"
ANG=22; EAVE=11.0; TOTAL=16.5
WALL=[0.62, 0.6, 0.57, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.45, 0.43, 0.4, 1]; TEXTURE="granite"
ANCHOR=(-71.539359817,43.206634852)
FOOTPRINTS=[{'gersId': 'd548e646-6f5a-4bcb-baf6-9be2781e9e9d', 'version': 2, 'outline': [[-71.5391504, 43.2067815], [-71.5391921, 43.2068563], [-71.5392993, 43.2068245], [-71.5394013, 43.2067943], [-71.5393641, 43.2067276], [-71.53941, 43.206714], [-71.5394479, 43.2067822], [-71.5397955, 43.2066793], [-71.5397376, 43.2065754], [-71.5398169, 43.2065519], [-71.5397727, 43.2064727], [-71.5396793, 43.2065003], [-71.5396188, 43.2063917], [-71.5392938, 43.2064879], [-71.5393261, 43.2065458], [-71.5392723, 43.2065618], [-71.5392336, 43.2064924], [-71.5391417, 43.2065196], [-71.5390268, 43.2065536], [-71.5390701, 43.2066312], [-71.5390324, 43.2066424], [-71.5390775, 43.2067234], [-71.5391156, 43.2067918], [-71.5391504, 43.2067815]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001800000005e8ad7081e251c07bf5f1d0779a4540bdf0941f82e251c05cbc69447a9a45405d1036e183e251c07bc1a739799a4540dfba078d85e251c0e6bf513c789a4540bc8800f184e251c01d97cc0c769a4540aa4885b185e251c00bd0b69a759a454056197c5086e251c08d32d1d6779a4540cac16c028ce251c04d21a177749a4540fa1a930f8be251c03d940d10719a454000d52e5c8ce251c09db6eb4a709a45408371cba28be251c027028bb26d9a454001f50b1b8ae251c09e8e119a6e9a4540a2934a1d89e251c03ad5100b6b9a4540e07b24ca83e251c086c20c326e9a454045589e5184e251c02610c017709a4540e008f76f83e251c02ccdf79d709a4540e139a5cd82e251c0b06fcc576e9a45403b5a304c81e251c0d3fdf73b6f9a4540b96a436a7fe251c07f6f2e59709a45401870e01f80e251c0a72a23e4729a4540005fc0817fe251c0c5fb1642739a45409b20ea3e80e251c0b22891e9759a4540dcb0b7de80e251c05d0a5927789a454005e8ad7081e251c07bf5f1d0779a4540",-71.539359817,43.206634852)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-31.0,3.5,-17.0,17.8
F=((-31.0,17.8),(3.5,17.8))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-31,3.5,-17,17.8,0,11); s.roof_hip(-31,3.5,-17,17.8,11,16.5,7.0,over=0.4)
    s.walls(3.5,24.9,-18.4,8.7,0,8.5); s.box(3.5,24.9,-18.4,8.7,8.5,8.9,mat='roof')
    for t in (0.12,0.28,0.72,0.88): s.win(F,t,1.6,1.4,4.6,'arch'); s.win(F,t,1.8,6.2,9.8)
    s.win(F,0.5,1.9,0.4,4.8,'door'); s.win(F,0.5,1.8,6.2,9.8)  # north front centre door (Gothic porch removed from here)
    # Stage-5: east recessed porch -- 3 flattened Gothic arches on polished
    # columns on exposed east end (u=3.5, v 8.7..17.8 clear of addition)
    for vv in (10.6,13.2,15.8): s.win(((3.5,17.8),(3.5,8.7)),(17.8-vv)/9.1,1.9,0.6,5.0,'gothic')
    for vv in (9.6,11.9,14.5,16.8): s.column(4.55,vv,0.3,5.2,0.17,mat='accent')
    s.box(3.5,4.95,9.2,17.2,5.2,5.65,mat='trim'); s.box(3.5,4.95,9.2,17.2,0,0.3,mat='trim')
    s.steps(((4.95,17.2),(4.95,9.2)),0.5,w=5.0,top=0.45,n=3)
    for t in (0.2,0.4,0.6,0.8): s.win(((-31,-17),(3.5,-17)),t,1.6,1.4,4.6,'arch'); s.win(((-31,-17),(3.5,-17)),t,1.8,6.2,9.8)
    for seg in (((-31,17.8),(-31,-17)),((3.5,-17),(3.5,8.7))):  # main ends fenestrated
        for t in (0.25,0.5,0.75): s.win(seg,t,1.5,1.4,4.6,'arch'); s.win(seg,t,1.7,6.2,9.8)
    for seg in (((24.9,-18.4),(24.9,8.7)),((3.5,-18.4),(24.9,-18.4)),((24.9,8.7),(3.5,8.7))):  # addition all elevations
        for t in (0.16,0.38,0.62,0.84): s.win(seg,t,1.5,1.3,4.0,'arch'); s.win(seg,t,1.5,5.2,7.9)
    for u in (-26,-19,-8,-1): s.dormer(u,15.2,'N',11.8,w=2.0,h=2.4,depth=2.3); s.cone(u,15.6,0.2,14.9,15.6,seg=8)  # false-gable dormer + ball finial
    for u in (-27,-20,-13,-6): s.dormer(u,-14.6,'S',11.8,w=2.0,h=2.4,depth=2.3); s.cone(u,-15.0,0.2,14.9,15.6,seg=8)  # 8 dormers total
    s.chimney(-27,0,14.5,18.0,1.4,mat='wall'); s.chimney(-2,0,14.5,18.0,1.4,mat='wall'); s.chimney(-14,0,15.5,18.4,1.4,mat='wall')
    s.band(-31,3.5,-17,17.8,10.4,11.0,mat='trim',off=0.12); s.band(-31,3.5,-17,17.8,5.4,5.8,mat='trim',off=0.1)
    s.steps(F,0.5,w=7.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 16.5m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
