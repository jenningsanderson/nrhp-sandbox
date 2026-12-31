#!/usr/bin/env python3
"""Ensign-Smith House (96 N. Main St., Paragonah).
Evidence: Ensign-Smith House c.1862/1872 addition, 96 N Main, Paragonah: long 1.5-story red-clay adobe vernacular double-pen + north square-cabin addition (5 bays, 3 rooms wide), front section c.50x17 ft, asymmetrical facade 3 openings original, half-windows second level, large gable-end fireplaces (north replaced by stove chimney), 12/8 facade windows original section, 6/6 addition, beaded/plain surrounds, battened door, rear lean-tos, frame post-office rooms SE, full-facade porch with chamfered posts, siding over deteriorated adobe north. Text Section 7 + Photo p.1 (south/west facades) viewed.
MATCH: Nearest candidate aaa5dae2 (6.6 m, score 33.4, 72 m2, 6.8x10.5 m) aligned with NRHP point/address; long southern candidate rejected as neighbouring house. Footprint smaller than documented 50x17 ft front section, identity held.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='83004400'; NAME='Ensign-Smith House'; GERS='aaa5dae2-2fc0-4e20-b9f0-001c4f899616'
ANG=0; EAVE=4.4; TOTAL=6.8
WALL=[0.68, 0.46, 0.35, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='stucco'
ANCHOR=(-112.77465419999999, 37.88658925)
FOOTPRINTS=[
 {'gersId': 'aaa5dae2-2fc0-4e20-b9f0-001c4f899616', 'version': 5, 'outline': [[-112.7746153, 37.8866369], [-112.7746931, 37.8866369], [-112.7746931, 37.8865416], [-112.7746153, 37.8865416], [-112.7746153, 37.8866369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000005000000cc1e0d4c93315cc0a27664517df14240f53b5e9294315cc0a27664517df14240f53b5e9294315cc09245f5317af14240cc1e0d4c93315cc09245f5317af14240cc1e0d4c93315cc0a27664517df14240',-112.77465419999999,37.88658925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-3.7,3.7,-5.6,5.6,0,0.45,mat='trim')
    s.walls(-3.4,3.4,-5.3,5.3,0.45,4.4)
    s.roof_gable(-3.4,3.4,-5.3,5.3,4.4,6.8,axis='v',over=0.45)
 
    W((-3.4,-5.3),(-3.4,5.3),[0.2,0.55,0.85],1.05,1.0,3.2)
    W((-3.4,-5.3),(-3.4,5.3),[0.38],1.1,0.45,3.1,'door')
    W((-3.4,-5.3),(-3.4,5.3),[0.2,0.55,0.85],0.9,3.65,4.3)
    W((-3.4,-5.3),(3.4,-5.3),[0.5],1.05,1.0,3.2)
    W((-3.4,-5.3),(3.4,-5.3),[0.5],0.9,3.9,5.2)
    W((3.4,-5.3),(3.4,5.3),[0.35,0.7],0.95,1.0,3.1)
    s.roof_shed_u(-5.3,-3.4,-5.3,5.3,3.15,3.65,over=0.2)
    for v in (-4.8,-2.4,0,2.4,4.8): s.column(-5.05,v,0.45,3.15,0.12)
    s.box(-5.3,-3.4,-5.3,5.3,0.25,0.47,mat='trim')
 
    s.chimney(0,-5.1,5.8,7.5,0.85,mat='wall'); s.chimney(0,5.0,5.8,7.2,0.6,mat='roof')
    s.band(-3.4,3.4,-5.3,5.3,4.12,4.42,mat='trim',off=0.08)
    s.steps(((-3.4,-5.3),(-3.4,5.3)),0.38,w=1.6,top=0.45,n=3)

    # stage-5: 5-bay long facade rhythm + half-windows; siding strips only on north addition
    W((-3.4,-5.3),(-3.4,5.3),[0.08,0.7,0.94],1.0,1.0,3.2)
    W((-3.4,-5.3),(-3.4,5.3),[0.08,0.38,0.7,0.94],0.85,3.65,4.3)
    for h in (1.0,1.7,2.4,3.1,3.8): s.seg((-3.4,1.2),(-3.4,5.3),h,h+0.09,'trim',0.045)
    s.box(-3.58,-3.32,1.05,1.35,0.45,4.4,mat='trim')
    W((-3.4,5.3),(3.4,5.3),[0.3,0.7],0.95,1.0,3.1); W((3.4,-5.3),(3.4,5.3),[0.08,0.52,0.9],0.95,1.0,3.1)
    # full-facade porch: entablature, chamfered square posts, rails
    s.box(-5.42,-5.12,-5.3,5.3,2.88,3.18,mat='trim')
    for v in (-4.8,-2.4,0,2.4,4.8): s.box(-5.2,-4.9,v-0.15,v+0.15,0.47,3.15,mat='trim')
    s.rail(((-5.08,-5.1),(-5.08,-1.2)),0.47,1.35,n=14); s.rail(((-5.08,0.4),(-5.08,5.1)),0.47,1.35,n=16)
    # rear lean-tos + frame post-office rooms SE, differentiated from adobe
    s.box(3.4,5.1,-1.5,5.3,0.45,2.7,mat='wall'); s.roof_shed_u(3.4,5.1,-1.5,5.3,3.15,2.75,over=0.2)
    W((5.1,-1.5),(5.1,5.3),[0.3,0.7],0.9,0.9,2.4)
    s.box(3.4,5.3,-5.3,-2.2,0.45,2.9,mat='trim'); s.roof_gable(3.4,5.3,-5.3,-2.2,2.9,3.8,axis='v',over=0.2)
    W((5.3,-5.3),(5.3,-2.2),[0.5],0.95,0.45,2.6,'door'); W((3.4,-5.3),(5.3,-5.3),[0.5],0.9,1.0,2.5)
    s.band(-3.4,3.4,-5.3,5.3,0.45,0.8,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 6.8 m from photo (1.5 story, half-windows upper); Overture height 3.0 m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
