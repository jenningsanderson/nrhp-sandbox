#!/usr/bin/env python3
"""Prescott, C. J., House (93000687), 12 Hickey St., Virginia City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1864 1.5-story wood-frame vernacular Victorian, L-shaped, faces north set back, redwood shiplap, wood-shingle gable roof raked moldings, three-bay main elevation entrance west two windows east label moldings door transom+sidelights, first floor several feet above ground, balustraded stairs to porch cut-out balustrade paired posts capitals, window above porch, asymmetrical side windows some shuttered, oxblood walls gold/green trim original colors, three chimneys, rear 1860s/70s additions. Shed/gazebo not modelled. Photo 1 viewed.
MATCH: Stage-5 rematch check: alternatives 6c7e1026 87.6m2 10.3x8.4m dist28.5m score11.5 and f8db2d00 58.0m2 dist25.6m score14.4 have no name/address evidence to displace nearest 680c8237 66.9m2 12.2x5.4m dist19.1m score20.9; kept GERS, assumptive flagged, plan rooted closer: main 11.0x4.8m, porch 1.5m, rear L 1.8m (total envelope 11.0x8.1m vs stage-3 ~10x14.6m), footprint still a fragment vs L house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.0m at -20.6deg, v main depth 4.8m + porch/rear, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000687"; NAME="Prescott, C. J., House"; GERS="680c8237-3937-422d-81cb-fd9594784960"
ANG=-20.6; EAVE=4.2; TOTAL=7.2; W=11.0; D=4.8
WALL=[0.36, 0.13, 0.13, 1]; ROOF=[0.4, 0.34, 0.28, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"  # accent=dark glass, gold/green trim via trim mat
ANCHOR=(-119.651446575,39.30320745)
FOOTPRINTS=[
 {'gersId': '680c8237-3937-422d-81cb-fd9594784960', 'version': 1, 'outline': [[-119.651369, 39.303211], [-119.6515016, 39.3032499], [-119.6515242, 39.3032039], [-119.6513915, 39.303165], [-119.651369, 39.303211]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000035289a07b0e95dc0cb64389ecfa64340ab52c433b2e95dc0f48189e4d0a643405de38e92b2e95dc08442a962cfa643401d59f965b0e95dc05b25581ccea6434035289a07b0e95dc0cb64389ecfa64340",-119.651446575,39.30320745)
T,_th=uv_transform(ANG)
W2=W/2; V0,V1=-2.2,2.6  # main; porch to v=4.1, rear L to v=-4.0
F=((-W2,V1),(W2,V1)); Bk=((W2,-4.0),(0.5,-4.0)); Lf=((-W2,V0),(-W2,V1)); Rt=((W2,V1),(W2,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 (largest first): plan shrunk/rooted toward 66.9m2 footprint,
    # dark glass, shutters + label moldings, asymmetrical side windows.
    s.walls(-W2,W2,V0,V1,0.9,EAVE)
    s.roof_gable(-W2,W2,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(0.5,W2,-4.0,V0,0.9,3.7)  # rear L addition, reduced
    s.roof_gable(0.5,W2,-4.0,V0,3.7,5.0,axis='v',over=0.25)
    s.box(-W2,W2,V1,4.1,0.85,1.05,mat='trim')  # porch deck
    s.band(-W2,W2,V0,V1,0.45,0.92,mat='trim',off=0.06)  # raised foundation
    # Three-bay front: entrance west (-u), two windows east, label moldings
    s.win(F,0.18,1.15,1.05,3.55,'door')
    for t in (0.52,0.84):
        s.win(F,t,0.9,1.5,3.7)
        u=-W2+W*t
        s.box(u-0.62,u+0.62,V1,V1+0.14,3.78,3.95,mat='trim')  # label molding
        for du in (-0.72,0.72): s.box(u+du-0.22,u+du+0.22,V1,V1+0.07,1.5,3.7,mat='trim')  # shutters
    s.box(-W2+W*0.18-0.75,-W2+W*0.18+0.75,V1,V1+0.14,3.62,3.8,mat='trim')
    s.win(F,0.5,0.8,4.9,6.3)  # window above porch
    # Asymmetrical side windows (documented), some shuttered
    s.win(Lf,0.38,0.85,1.5,3.6); s.win(Rt,0.3,0.85,1.5,3.6); s.win(Rt,0.72,0.8,1.6,3.5)
    s.box(-W2-0.07,-W2,-0.75,-0.31,1.5,3.6,mat='trim')
    s.win(Bk,0.5,0.85,1.5,3.3)
    # Porch: paired posts, balustrade, shed roof
    s.roof_shed_v(-W2,W2,V1,4.2,4.3,3.85,over=0.18)
    for u in (-5.0,-2.5,0,2.5,5.0):
        s.column(u-0.11,3.95,1.05,3.9,0.07); s.column(u+0.11,3.95,1.05,3.9,0.07)
        s.box(u-0.28,u+0.28,3.82,4.08,3.72,3.92,mat='trim')  # post capitals
    s.rail(((-W2,4.05),(W2,4.05)),1.05,1.95,n=18)
    s.chimney(-2.8,0.8,6.0,7.8,0.6); s.chimney(2.8,-0.8,5.8,7.6,0.6); s.chimney(3.2,-3.1,4.4,5.8,0.55)
    s.steps(((-W2,4.1),(W2,4.1)),0.18,w=1.9,top=0.95,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
