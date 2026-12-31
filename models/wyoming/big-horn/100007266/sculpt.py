#!/usr/bin/env python3
"""Evidence: NPS Text+Photos PDFs NOT digitized (1965-byte placeholders).
Substitute: Living New Deal / Alliance for Historic Wyoming - 1933 Civil
Works Administration log 'community house' with dance floor, still in use,
two additions. Mapillary: no panoramas within 400 m (searched 2026-12-30).
Match: point-in-footprint bb23ada1, score 90.0. Footprint: long E-W hall
~33x12 m + north addition ~11x10 m + south entry projection; modelled as
log hall, gable ridge E-W, lower north addition, entry porch south.
Openings are generic hall rhythm, NOT evidenced - flagged. u east, v north.
Stage 5 (judge fix): two documented additions reconciled as north addition +
south entry projection (footprint projections); log courses on ALL log
elevations incl. ends/additions; wall/roof colours separated; assumed chimney
REMOVED (unevidenced, exceeded total height); eave = Overture 4.28 m, ridge
7.0 m estimated, total height consistent. Still HELD pending digitized
nomination/photos - form above footprint remains type-based inference.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'bb23ada1-3c36-4583-b5ef-11344a74c150', 'version': 2, 'outline': [[-107.7783235, 44.5355076], [-107.7782014, 44.5355092], [-107.7782039, 44.5356063], [-107.7783152, 44.5356048], [-107.7783178, 44.5357011], [-107.7784563, 44.5356993], [-107.7784541, 44.5356142], [-107.7786179, 44.535612], [-107.7786151, 44.5355065], [-107.7784061, 44.5355092], [-107.7784054, 44.5354792], [-107.7783227, 44.5354803], [-107.7783235, 44.5355076]]},
]
import math, sys
from pathlib import Path

REF = "100007266"; NAME = "Shell Community Hall"
GERS = "bb23ada1-3c36-4583-b5ef-11344a74c150"
ANG = 0; EAVE = 4.28; TOTAL = 7.0
WALL = [0.45, 0.32, 0.2, 1]; ROOF = [0.22, 0.2, 0.19, 1]  # log walls vs dark shingle roof, separated
ACCENT = [0.14, 0.16, 0.18, 1]; TEXTURE = "wood"
ANCHOR = (-107.77838662, 44.53556914)
WKB = "0103000000010000000d000000548d5e0dd0f15ac0366156838b444640e4ac3e0dcef15ac0835ac2908b444640a807bb17cef15ac00a044bbf8e444640b37e8eeacff15ac052cab5b28e444640423976f5cff15ac0327788da914446405f775f3ad2f15ac0bbfe6ecb91444640fa3b2531d2f15ac0f82290018f44464022252ce0d4f15ac02eac1bef8e444640feaa6dd4d4f15ac0d0251c7a8b44464071a0d167d1f15ac0835ac2908b444640e801e264d1f15ac018d819958a444640018f030ad0f15ac07e13549e8a444640548d5e0dd0f15ac0366156838b444640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    # log hall E-W (footprint long block), gable ridge E-W
    s.walls(-18.1, 14.6, -6.9, 4.8, 0, EAVE)
    s.roof_gable(-18.1, 14.6, -6.9, 4.8, EAVE, TOTAL, axis="u", over=0.45)
    # documented addition 1: north addition (footprint north projection, lower)
    s.walls(-5.5, 5.6, 4.8, 14.6, 0, 3.6)
    s.roof_gable(-5.5, 5.6, 4.8, 14.6, 3.6, 5.4, axis="v", over=0.35)
    # documented addition 2: south entry projection (footprint south projection)
    s.walls(-1.5, 5.1, -9.9, -6.9, 0, 3.4)
    s.roof_shed_v(-1.5, 5.1, -9.9, -6.9, 3.1, 3.9, over=0.3)

    south=((14.6,-6.9),(-18.1,-6.9))
    for t in (0.08,0.20,0.32,0.72,0.84,0.94):   # hall windows (unevidenced rhythm)
        s.win(south,t,1.2,1.4,3.2)
    s.win(((5.1,-9.9),(-1.5,-9.9)),0.5,1.8,0,2.7,"door")  # entry doors
    s.win(((14.6,-6.9),(14.6,4.8)),0.5,1.2,1.4,3.2)       # east gable window
    s.win(((-18.1,4.8),(-18.1,-6.9)),0.5,1.2,1.4,3.2)     # west gable window
    for t in (0.3,0.7):
        s.win(((-5.5,14.6),(5.6,14.6)),t,1.1,1.3,2.9)     # addition north windows
    for seg in (((5.6,14.6),(5.6,4.8)),((-5.5,4.8),(-5.5,14.6))):
        s.win(seg,0.5,1.1,1.3,2.9)                        # addition side windows
    s.win(((5.1,-9.9),(5.1,-6.9)),0.5,1.0,1.3,2.8)       # entry side window
    s.steps(((5.1,-9.9),(-1.5,-9.9)),0.5,w=2.6,top=0.45,n=3)

    # horizontal log courses on ALL log elevations: hall long walls + gable
    # ends, north addition (N/E/W), south entry (S/E/W). Dark chink lines.
    log_segs=[((14.6,-6.9),(-18.1,-6.9),EAVE),((-18.1,4.8),(14.6,4.8),EAVE),
              ((14.6,-6.9),(14.6,4.8),EAVE),((-18.1,4.8),(-18.1,-6.9),EAVE),
              ((-5.5,14.6),(5.6,14.6),3.6),((5.6,14.6),(5.6,4.8),3.6),
              ((-5.5,4.8),(-5.5,14.6),3.6),
              ((5.1,-9.9),(-1.5,-9.9),3.4),((5.1,-9.9),(5.1,-6.9),3.4),
              ((-1.5,-6.9),(-1.5,-9.9),3.4)]
    for a,b,top in log_segs:
        h=0.45
        while h<top-0.2:
            s.seg(a,b,h,h+0.08,"roof",0.035); h+=0.45
    # log corner notching ticks at hall corners
    for cu,cv in ((-18.1,-6.9),(14.6,-6.9),(-18.1,4.8),(14.6,4.8)):
        for i in range(8):
            s.box(cu-0.16,cu+0.16,cv-0.16,cv+0.16,0.3+i*0.5,0.52+i*0.5,"roof")
    s.band(-18.1,14.6,-6.9,4.8,0,0.4,"trim",0.06)   # foundation plinth
    s.band(-5.5,5.6,4.8,14.6,0,0.35,"trim",0.06)
    s.band(-1.5,5.1,-9.9,-6.9,0,0.35,"trim",0.06)
    # NO chimney: unevidenced in substitute sources (stage-3 chimney removed)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.28 m (Overture height); gable ridge/total 7.0 m estimated for log hall volume, unverified - no digitized nomination/photos.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage 3 HELD (mean 2.7, no digitized nomination/photos); stage 5 fix pending re-judge, still HELD pending evidence; anchor unverified"}))
