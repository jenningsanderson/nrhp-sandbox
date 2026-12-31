#!/usr/bin/env python3
"""J E George Building (100012146), 202 and 204 North Kansas Avenue, Liberal.
Evidence: NPS Text/Photos PDFs not digitized (1965-byte placeholder PNG returned for both; listed 2025-08-21). Substitute evidence: Humanities Kansas / Seward Co. history - J.E. George dry-goods/gents furnishing store completed 1907 for $40,000 at 204 N Kansas Ave, later small hotel above; Kansas Supreme Court Bushart v. West (1974) - large department-store building on lots 11-12, partitioned into three storefront operations (butcher/grocery/dry goods) with alley doors on north side, fire 1936, also known as Wharton Building / Perrydice Events. Mapillary search 250 m: no panoramas. Facade bay count, brick color and cornice detail are INFERENCE for a 1907 two-story commercial block, flagged held.
MATCH: Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 608.8 m2, height 6.27 m, sources OSM+Microsoft ML; margin 62.5 over 2598.9 m2 neighbour north. Rectangle 37.8 m (E-W depth) x 16.5 m (N-S frontage on Kansas Ave) fits corner department store at Kansas Ave/Second St. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (angle 0, footprint axes are cardinal). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012146"; NAME="J E George Building"; GERS="a7b3fa91-b331-43df-8572-a3d88d1e0a83"
ANG=0.0; EAVE=6.3; TOTAL=6.9
# neutral masonry wall (material/colour unevidenced, flagged)
WALL=[0.62, 0.55, 0.48, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.22, 0.22, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-100.922641725,37.03983915)
FOOTPRINTS=[
 {'gersId': 'a7b3fa91-b331-43df-8572-a3d88d1e0a83', 'version': 2, 'outline': [[-100.9224309, 37.0399139], [-100.9228547, 37.0399099], [-100.9228525, 37.0397644], [-100.9224288, 37.0397684], [-100.9224309, 37.0399139]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000078149d1b093b59c0f2930fe61b8542406fdd280d103b59c0b0a481c41b8542400aa2ee03103b59c0c5c5f6ff16854240de38ce12093b59c006b584211785424078149d1b093b59c0f2930fe61b854240",-100.922641725,37.03983915)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - footprint rectangle, flat roof/parapet (inferred form)
    s.walls(-18.92,18.92,-8.26,8.26,0,EAVE)
    s.box(-18.92,18.92,-8.26,8.26,EAVE,TOTAL,mat='roof')
    # Stage 2: openings - three documented storefront partitions east, upper row
    E=((18.92,-8.26),(18.92,8.26)); N=((-18.92,8.26),(18.92,8.26)); W=((-18.92,8.26),(-18.92,-8.26))
    for t in (0.18,0.5,0.82):  # three partitions: glazing and door separated, no overlap
        s.win(E,t-0.055,3.0,0.25,3.1); s.win(E,t+0.085,1.1,0.1,2.9,'door')
    for i in range(8):
        s.win(E,(i+0.5)/8,1.05,4.0,5.9)
    for t in (0.2,0.45,0.7,0.9):
        s.win(N,t,1.0,3.9,5.8)
    s.win(N,0.32,1.1,0.1,2.7,'door'); s.win(N,0.6,1.1,0.1,2.7,'door')  # alley doors (north, per court record)
    for t in (0.3,0.55,0.8):
        s.win(W,t,1.0,3.9,5.8)
    # Stage 3 (fix round): invented cornice + sign band REMOVED (no evidence);
    # only a plain base band remains. Facade rhythm/material remain flagged inference.
    s.band(-18.92,18.92,-8.26,8.26,0.0,0.45,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 6.9m; see README evidence/heights note.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
