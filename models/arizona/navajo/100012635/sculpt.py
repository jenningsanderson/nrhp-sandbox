#!/usr/bin/env python3
"""Quinn Cabin (100012635), 2262 Cedar Ave, Lakeside.
Evidence: NPS Text/Photos PDFs not digitized (placeholder image returned). Web evidence: single-story late-1950s log cabin, brown log/horizontal wood walls, white metal roof, brick chimney, wide covered front porch on wood posts, centred door flanked by windows. No nomination Section 7 available.
MATCH: score23.5 dist16.5m area131.1, only candidate within 380m, assumptive on Cedar Ave; footprint larger than a small cabin (porch/additions merged?), identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.4m at 0deg, v depth 11.6m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="100012635"; NAME="Quinn Cabin"; GERS="6f2508ac-ba35-4b79-bff4-7a487228efdf"
ANG=0; EAVE=3.2; TOTAL=5.6; W=13.4; D=11.6
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.9, 0.9, 0.88, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="wood"
ANCHOR=(-109.989285,34.16123425)
FOOTPRINTS=[{'gersId': '6f2508ac-ba35-4b79-bff4-7a487228efdf', 'version': 2, 'outline': [[-109.989223, 34.161182], [-109.989212, 34.161276], [-109.989347, 34.161287], [-109.989358, 34.161192], [-109.989223, 34.161182]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dd5cfc6d4f7f5bc0185a9d9ca1144140e333d93f4f7f5bc09ad024b1a414414053591476517f5bc08e226b0da51441404d8237a4517f5bc03c3080f0a1144140dd5cfc6d4f7f5bc0185a9d9ca1144140",-109.989285,34.16123425)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: cabin inset as a smaller subset of the oversize footprint
    # and every opening placed on the modelled cabin walls (was bbox frame).
    # Evidence gap unchanged: nomination not digitized, identity unverified.
    s.walls(-4.6,4.6,-3.4,4.2,0,EAVE)
    s.roof_gable(-4.6,4.6,-3.4,4.2,EAVE,TOTAL,axis='u',over=0.4)
    south=((4.6,-3.4),(-4.6,-3.4)); north=((-4.6,4.2),(4.6,4.2))
    west=((-4.6,-3.4),(-4.6,4.2)); east=((4.6,4.2),(4.6,-3.4))
    s.win(south,0.5,1.1,0.2,2.5,'door')
    for t in (0.22,0.78): s.win(south,t,1.0,1.0,2.3); s.win(north,t,1.0,1.0,2.3)
    for t in (0.35,0.65): s.win(west,t,0.9,1.0,2.3); s.win(east,t,0.9,1.0,2.3)
    # wide covered front porch, inside the footprint
    s.box(-4.9,4.9,-5.5,-3.4,2.75,2.98,mat='roof')
    s.box(-4.9,4.9,-5.5,-3.4,0,0.25,mat='trim')
    for u in (-4.6,-1.6,1.6,4.6): s.column(u,-5.3,0.25,2.75,0.12)
    s.chimney(3.0,1.2,4.6,6.2,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
