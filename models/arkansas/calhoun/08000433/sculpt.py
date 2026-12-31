#!/usr/bin/env python3
"""Hampton Masonic Lodge Building (08000433), 115 S. 2nd St., Hampton.
Evidence: c.1920 two-story red-brick commercial/Masonic building, yellow/buff brick trim, stepped parapet, rear-sloping roof, one-story corrugated-metal rear addition; west front: north stair door, five-pane window, central glass entrance with transom/sidelights, plate glass, full-width flat awning on six wood posts, boarded transom band, soldier-brick row, second floor single+pair+pair+single 6/6 windows with silver corrugated awnings, diagonal buff-brick serrated bands below parapet; south/north second floors 2/2 windows + attic vents; east rear addition garage doors. Section 7 read, photos in Text PDF viewed (Photos PDF placeholder).
MATCH: score 20.0, dist 20.0m, area 384.2m2, margin 10.3; nearest footprint but MERGED row (17.8x32.4m, ML height 3.79m) including 1-story neighbours/rear addition; NRHP point 20m north of footprint. Modelled only the west-front two-story sub-block (u -9..5, v -11..2) + rear metal addition inside the merged outline. identity_held: sub-rectangle inferred from west facade segment/photo proportions.
Frame: u at 0deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="08000433"; NAME="Hampton Masonic Lodge Building"; GERS="0b186a9f-6ca3-4b27-a37b-7d8e740680f4"
ANG=0; EAVE=7.6; TOTAL=8.3
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.78, 0.66, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-92.4718545, 33.53941258333334)
FOOTPRINTS=[{'gersId': '0b186a9f-6ca3-4b27-a37b-7d8e740680f4', 'version': 4, 'outline': [[-92.4719022, 33.5394585], [-92.4719032, 33.5394317], [-92.4719472, 33.5394329], [-92.4719517, 33.5393145], [-92.4718702, 33.5393124], [-92.4718709, 33.5392923], [-92.4717637, 33.5392895], [-92.4717596, 33.5393989], [-92.4717837, 33.5393996], [-92.4717769, 33.5395805], [-92.47186, 33.5395826], [-92.4718647, 33.5394576], [-92.4719022, 33.5394585]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000045fa48a5331e57c04d86e3f90cc540402db87aa9331e57c07df612190cc54040155c0762341e57c077f123230cc54040aa32e774341e57c01ae1ed4108c540403f3d111f331e57c0e429503008c54040c8db0022331e57c008beb38707c5404028bc5f60311e57c0c1c9367007c54040bd642d4f311e57c0cb7fed050bc540404c9242b4311e57c0ddbccc0b0bc540408720bd97311e57c098874cf910c54040991249f4321e57c0ce3eea0a11c54040c2a8ff07331e57c011ca56f20cc5404045fa48a5331e57c04d86e3f90cc54040",-92.4718545,33.53941258333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9,5,-11,2,0,7.6); s.box(-9.15,5.15,-11.15,2.15,7.6,8.3,mat='wall')
    s.roof_shed_u(-9,5,-11,2,8.0,7.4)
    s.walls(5,8.8,-11,0,0,3.6,mat='trim'); s.roof_shed_u(5,8.8,-11,0,3.9,3.5)
    # Stage 2: openings/features
    F=((-9,2),(-9,-11)); s.win(F,0.08,1.0,0.1,2.6,'door'); s.win(F,0.28,1.8,0.9,2.7)
    s.win(F,0.52,1.6,0.1,3.0,'door'); s.win(F,0.80,2.6,0.7,2.9)
    for t in (0.10,0.32,0.44,0.62,0.74,0.92): s.win(F,t,0.95,4.6,6.7)
    for seg,ts in [(((-9,-11),(5,-11)),(0.55,0.75,0.92)),(((-9,2),(5,2)),(0.5,0.68,0.85,0.96)),(((5,2),(5,-11)),(0.12,0.88))]:
        for t in ts: s.win(seg,t,0.9,4.6,6.6)
    s.win(((5,-11),(8.8,-11)),0.4,1.0,1.2,2.4); s.win(((8.8,0),(8.8,-11)),0.3,2.2,0.1,2.7,'door'); s.win(((8.8,0),(8.8,-11)),0.72,2.2,0.1,2.7,'door')
    # Stage 3: materials/refinement
    s.box(-10.9,-9,-11,2,3.35,3.5,mat='trim')
    for v in (-10.6,-8,-5.4,-2.8,-0.2,1.6): s.column(-10.7,v,0,3.35,0.09)
    for t in (0.10,0.32,0.44,0.62,0.74,0.92): s.box(-9.75,-9.05,-11+13*t-0.65,-11+13*t+0.65,6.75,6.9,mat='trim')
    s.band(-9,5,-11,2,3.85,4.05,mat='accent',off=0.08); s.band(-9,5,-11,2,7.85,8.15,mat='accent',off=0.08)
    s.box(-9.08,-8.98,-9.5,0.5,3.55,3.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.3m from nomination form, photo proportion and footprint scale; Overture height 3.7913451194763184 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
