#!/usr/bin/env python3
"""Watson House (77000242), 300 N. Cherry, Hamburg, Ashley County, Arkansas.
Evidence: 1918 Neo-Classical Revival two-storey tan/buff brick house, essentially square plan, one-storey rear kitchen projection; two-storey verandah sheltering south and west street elevations, eight large Ionic columns rising full height to verandah roof, upper verandah railing with capped newel posts; symmetrical west entry facade, cast-stone lintels, double-hung windows (large lower sash, multi-pane/diamond upper), entry and upper verandah doors with sidelights/transoms; hipped main roof with two stuccoed gabled projections with semicircular fanlights over flat verandah roof; denticulated entablature/cornice. Now Ashley County Museum (candidate name matches). Section 7 read; photo pages viewed.
MATCH: score 90.0 point-in-footprint, area 371.4 m2, candidate name 'Ashley County Museum' = Watson House museum use; 19.6x20.1 m square incl. verandah fits. Identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77000242"; NAME="Watson House"; GERS="d1f2862c-d262-449d-8292-27eb9397f52c"
ANG=0; EAVE=7.4; TOTAL=10.4
WALL=[0.76, 0.62, 0.45, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-91.79459383,33.22717788)
FOOTPRINTS=[
 {'gersId': 'd1f2862c-d262-449d-8292-27eb9397f52c', 'version': 2, 'outline': [[-91.7944884, 33.2272634], [-91.7946925, 33.2272689], [-91.7946993, 33.2270923], [-91.7944951, 33.2270869], [-91.7944884, 33.2272634]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004ac3dfe5d8f256c0f44993f7169d40401878ee3ddcf256c0ee72b625179d4040dde9735adcf256c033d6485c119d404044d5f901d9f256c0ce6cfc2e119d40404ac3dfe5d8f256c0f44993f7169d4040",-91.79459383,33.22717788)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: square two-storey block inset from verandah edges, hipped roof
    s.walls(-6.8,9.4,-6.8,9.8,0,7.4)
    s.roof_hip(-6.8,9.4,-6.8,9.8,7.4,10.4,4.6,over=0.35)
    s.walls(9.4,12.2,-2.0,4.0,0,3.4); s.box(9.2,12.4,-2.2,4.2,3.4,3.7,mat='roof')  # rear kitchen projection (approx.)
    # STAGE2 openings/features
    W=((-6.8,9.8),(-6.8,-6.8)); Sf=((9.4,-6.8),(-6.8,-6.8)); E=((9.4,-6.8),(9.4,9.8)); N=((-6.8,9.8),(9.4,9.8))
    s.win(W,0.5,1.8,0.25,3.2,'door'); s.win(W,0.5,1.8,4.0,6.8,'door')
    for t in (0.16,0.84):
        s.win(W,t,1.25,0.9,3.3); s.win(W,t,1.25,4.3,6.9)
    for seg in (Sf,E,N):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.25,0.9,3.3); s.win(seg,t,1.25,4.3,6.9)
    # STAGE3 materials/refinement
    s.box(-9.7,9.4,-9.9,-6.8,3.55,3.85,mat='trim')  # verandah upper deck S
    s.box(-9.7,-6.8,-6.8,9.8,3.55,3.85,mat='trim')  # verandah upper deck W
    s.box(-9.9,9.5,-10.1,-6.6,6.95,7.35,mat='roof')  # flat verandah roof S
    s.box(-9.9,-6.6,-6.6,9.9,6.95,7.35,mat='roof')  # flat verandah roof W
    for v in (-8.6,-3.0,2.6,8.2): s.column(-9.3,v,0.2,6.95,0.24,mat='trim')  # Ionic columns W
    for u in (-5.0,0.2,5.4,8.8): s.column(u,-9.5,0.2,6.95,0.24,mat='trim')  # Ionic columns S
    s.rail(((-9.55,-9.75),(9.3,-9.75)),3.85,4.75,n=16)
    s.rail(((-9.55,9.6),(-9.55,-9.75)),3.85,4.75,n=16)
    s.band(-6.8,9.4,-6.8,9.8,6.9,7.4,mat='trim',off=0.1)  # entablature/cornice
    s.dormer(1.3,-7.6,'S',7.3,w=2.6,h=1.7,depth=1.8)  # gabled projection S w/ fanlight read
    s.dormer(-7.6,1.5,'W',7.3,w=2.6,h=1.7,depth=1.8)  # gabled projection W
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.4m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
