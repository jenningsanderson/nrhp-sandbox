#!/usr/bin/env python3
"""U.S. Immigration Office (73000664). Evidence: 1934 Dickey/Clayton immigration complex: low cream-stucco masses, high double-pitched green/russet tile hip (Dickey) roofs, administration building facing Ala Moana with long shallow court and lofty Chinese-detail entrance portico with aluminum grille; receiving building 2-story with porches/overhanging eaves. Photos 1-4 viewed (NW-SE general, main entrance, grounds/admin+holding, grille detail).
Local frame u at 0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "73000664"; NAME = 'U.S. Immigration Office'
GERS = "308234cb-4f2a-4d63-823f-095621a40776"
FOOTPRINTS=[
 {'gersId': '308234cb-4f2a-4d63-823f-095621a40776', 'version': 1, 'outline': [[-157.8639989, 21.2995634], [-157.8639869, 21.2994479], [-157.8635841, 21.299484], [-157.8636004, 21.2996417], [-157.8637408, 21.2996291], [-157.8637461, 21.2996797], [-157.863728, 21.2996813], [-157.8637485, 21.2998791], [-157.8637622, 21.2998779], [-157.8637668, 21.2999221], [-157.8636257, 21.2999348], [-157.863642, 21.3000914], [-157.8640751, 21.3000523], [-157.8640623, 21.299929], [-157.8639542, 21.2999387], [-157.8639161, 21.2995708], [-157.8639989, 21.2995634]]},
]
ANG = 0; EAVE = 5.2; TOTAL = 11.4
WALL = [0.93, 0.89, 0.78, 1]; ROOF = [0.24, 0.42, 0.3, 1]
ACCENT = [0.5, 0.3, 0.19, 1]; TEXTURE = "stucco"
ANCHOR = (-157.86380863125, 21.2997702)
WKB = "01030000000100000011000000f66805e1a5bb63c01d14de2fb04c354084f5dac7a5bb63c01b5b199ea84c35400f5b1f7ba2bb63c0deacc1fbaa4c3540005a4e9da2bb63c091048651b54c35401107bfc3a3bb63c00f6e217eb44c35408571dccea3bb63c06cc60ecfb74c35407714e7a8a3bb63c007b9e6e9b74c354003efe4d3a3bb63c000416fe0c44c3540ac10a0f0a3bb63c00c4b4dccc44c3540dcab45faa3bb63c0ffd8dab1c74c3540862f5dd2a2bb63c0abeeec86c84c3540772e8cf4a2bb63c094cf3ccad24c354037f9d280a6bb63c0ef963f3ad04c35409c06fb65a6bb63c03a1f9e25c84c3540bd474783a5bb63c0044e5bc8c84c35409d7f6033a5bb63c029d604acb04c3540f66805e1a5bb63c01d14de2fb04c3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    # Stage 5 fix: true Dickey double-pitched hips (shallow flared lower
    # pitch, steeper upper pitch, wide eaves) replacing flat green slabs.
    s.walls(-26,18,18,35,0,5.2); s.walls(5,22,-34,18,0,5.2)
    def dickey(u0,u1,v0,v1):
        s.roof_hip(u0,u1,v0,v1,5.2,6.7,4,over=1.3)            # flared lower pitch
        s.band(u0+2.6,u1-2.6,v0+2.6,v1-2.6,6.55,6.85,"accent",0.10)  # russet pitch-break tile row
        s.roof_hip(u0+2.6,u1-2.6,v0+2.6,v1-2.6,6.7,9.6,6,over=0.15)  # steep upper pitch
    dickey(-26,18,18,35); dickey(5,22,-34,18)
    s.box(-11,5,35,41,0,1.0,"trim")  # shallow front court / terrace
    front=((-26,35),(18,35)); east=((22,-34),(22,18)); south=((22,-34),(5,-34))
    west=((-26,35),(-26,18)); inner=((5,18),(5,-34))
    for t in [i/9 for i in range(1,9)]: s.win(front,t,1.5,1.3,4.5,"arch")
    s.win(front,0.5,3.4,0,5.0,"door")
    for t in [i/10 for i in range(1,10)]: s.win(east,t,1.5,1.3,4.5,"arch")
    for seg in (south,west):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.5,1.3,4.5,"arch")
    for t in [i/8 for i in range(1,8)]: s.win(inner,t,1.4,1.3,4.4,"arch")
    # porch/eave shading: columned lanai strips under the flared eaves
    for u in range(-24,18,6): s.column(u,36.6,0,4.6,0.16,"trim")
    s.box(-26,18,35.2,37.2,4.6,4.9,"trim")
    for v in range(-32,18,6): s.column(23.6,v,0,4.6,0.16,"trim")
    s.box(22.2,24.2,-34,18,4.6,4.9,"trim")
    # lofty Chinese-detail portico: tall columns, aluminium grille panel
    # (dark panel + pale vertical bars), terra-cotta cap, double-pitch top
    for u in (-9,-5,-1,3): s.column(u,40.2,1.0,8.8,0.34,"trim")
    s.box(-10,4,35.4,36.0,1.0,8.8,"accent")                    # grille panel
    for u in [x*0.8-9.6 for x in range(18)]: s.box(u,u+0.18,35.9,36.15,1.2,8.6,"trim")
    s.box(-10.5,4.5,34.8,40.8,8.8,9.4,"accent")                # terra-cotta entablature
    s.roof_hip(-10.5,4.5,34.8,40.8,9.4,10.6,2.5,over=0.9)
    s.roof_hip(-8.5,2.5,36.4,39.2,10.6,11.4,1.5,over=0.1)
    s.band(-26,18,18,35,4.7,5.2,"trim",0.08); s.band(5,22,-34,18,4.7,5.2,"trim",0.08)
    s.band(-26,18,18,35,0,0.7,"accent",0.07); s.band(5,22,-34,18,0,0.7,"accent",0.07)
    s.steps(((-11,41),(5,41)),0.5,w=5,top=1.0,n=3)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.8 m / total 10.2 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
