#!/usr/bin/env python3
"""Union Railroad Station and Freight Shed (100007349), 1 Chapel St., Wakefield.
Evidence: not-digitized (NPS Text+Photos placeholders); Mapillary 0 panoramas in 400m; substitute web photo descriptions + footprint. NPS nomination NOT digitized (both PDFs are placeholder images). Substitute evidence: Wakefield Heritage Commission / NH Preservation: restored 1911/12 Boston & Maine Union passenger station + 1875 freight house at 1 Chapel St, Heritage Park Railroad Museum; image-search photo descriptions viewed: long single-story station, gray shingled gabled roof, green trim, covered platform on dark posts trackside (NE, v+), UNION sign under eaves (lettering not modelled), semaphore/train-order boards. Freight shed: long single-story gable-roof freight house with large loading doors (inferred, flagged). Footprints: station main 19x8m + platform strip; freight 19x7.5m offset NE. Openings/bay rhythm are inference from type + photos, not nomination text.
MATCH confident: 956578ee-54d5-467b-a7a2-fbfd9d6c13b1 v2 score 39.7 dist 0.3m area 292.1m2 name=Heritage Park Railroad Museum evidence=['dist 0.3m']; eb4dc9b5-f394-4314-971b-270dd96d7d00 v2 score 20.2 dist 19.8m area 127.8m2 name=Heritage Park Railroad Museum evidence=['dist 19.8m']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.02350357699999, 43.49170458300006].
Frame: u at -59deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="100007349"; NAME="Union Railroad Station and Freight Shed"; GERS="956578ee-54d5-467b-a7a2-fbfd9d6c13b1"
ANG=-59; EAVE=3.6; TOTAL=5.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.16, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.02357620000001, 43.4916944625)
FOOTPRINTS=[{'gersId': '956578ee-54d5-467b-a7a2-fbfd9d6c13b1', 'version': 2, 'outline': [[-71.0234169, 43.4915936], [-71.0236236, 43.4918451], [-71.023672, 43.4918242], [-71.0236283, 43.491771], [-71.0237109, 43.4917354], [-71.0235899, 43.491588], [-71.023505, 43.4916247], [-71.023463, 43.4915737], [-71.0234169, 43.4915936]]}, {'gersId': 'eb4dc9b5-f394-4314-971b-270dd96d7d00', 'version': 2, 'outline': [[-71.0230836, 43.4915193], [-71.0232104, 43.4916615], [-71.0232816, 43.491628], [-71.0231548, 43.4914859], [-71.0230836, 43.4915193]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000001eeb98a97fc151c02276018aecbe45407b5a8f0c83c151c05399bdc7f4be45402e7590d783c151c0d1306b18f4be4540a5f0452083c151c0840f255af2be4540c203b97a84c151c08ba4822ff1be45400541367f82c151c0938d075becbe4540b8921d1b81c151c0f233e48eedbe4540a16af46a80c151c06f8912e3ebbe45401eeb98a97fc151c02276018aecbe4540",-71.02357620000001,43.4916944625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-9.5,9.6,-7.0,1.0,0,3.6)  # station main, trackside v=1.0
    s.roof_gable(-9.5,9.6,-7.0,1.0,3.6,5.8,axis='u',over=0.65)
    s.walls(18.3,37.3,16.6,24.1,0,3.8)  # freight shed
    s.roof_gable(18.3,37.3,16.6,24.1,3.8,6.0,axis='u',over=0.5)

    TS=((-9.5,1.0),(9.6,1.0))  # station trackside
    for t in (0.12,0.28,0.72,0.88): s.win(TS,t,0.95,1.2,3.0)
    s.win(TS,0.5,1.3,0.5,3.1,'door')
    Bk=((9.6,-7.0),(-9.5,-7.0))
    for t in (0.15,0.35,0.65,0.85): s.win(Bk,t,0.95,1.2,3.0)
    s.win(Bk,0.5,1.2,0.5,3.0,'door')
    for seg in (((-9.5,-7.0),(-9.5,1.0)),((9.6,1.0),(9.6,-7.0))):
        s.win(seg,0.5,0.9,1.3,2.9); s.win(seg,0.5,0.7,4.1,5.1)
    FT=((18.3,16.6),(37.3,16.6)); FB=((37.3,24.1),(18.3,24.1))
    for t in (0.2,0.5,0.8):  # stage6 braced sliding freight doors (no transom/glazing)
        u=18.3+19.0*t
        s.box(u-1.3,u+1.3,16.42,16.62,0.5,3.3,mat='accent')
        for h in (0.7,1.85,3.0): s.box(u-1.3,u+1.3,16.34,16.44,h,h+0.16,mat='trim')
        s.box(u-0.08,u+0.08,16.34,16.44,0.5,3.3,mat='trim')
    s.box(18.6,37.0,16.38,16.56,3.4,3.54,mat='trim')  # sliding-door rail
    for t in (0.15,0.38,0.62,0.85): s.win(FB,t,0.9,1.4,3.1)
    for seg in (((18.3,24.1),(18.3,16.6)),((37.3,16.6),(37.3,24.1))):
        s.win(seg,0.5,1.6,0.5,3.0,'door'); s.win(seg,0.5,0.7,4.3,5.3)

    # stage5: canopy/deck shrunk to the 19m station footprint strip (was ~32m)
    s.box(-9.8,9.9,1.0,5.2,3.15,3.35,mat='roof')  # covered platform canopy
    for u in (-9.0,-6.0,-3.0,0.0,3.0,6.0,9.0): s.column(u,4.8,0.4,3.15,0.1,mat='accent')
    s.box(-9.9,10.0,0.8,5.4,0,0.4,mat='accent')  # platform deck
    s.cyl(11.3,4.6,0.09,0,5.4,mat='accent',seg=8)  # semaphore mast stage5
    s.box(11.3,12.7,4.52,4.68,4.75,5.05,mat='trim')  # semaphore blade
    s.box(1.9,2.7,1.12,1.3,2.2,2.95,mat='trim')  # train-order board by station door
    s.box(-2.2,2.2,1.15,1.35,2.65,3.15,mat='accent')  # UNION sign board (no lettering)
    s.box(18.0,37.6,14.9,16.6,0,0.7,mat='accent')  # freight loading dock
    s.chimney(-6.0,-3.0,4.6,6.5,0.65,mat='accent')
    s.band(-9.5,9.6,-7.0,1.0,3.3,3.6,mat='accent',off=0.1)
    s.band(18.3,37.3,16.6,24.1,3.5,3.8,mat='accent',off=0.1)
    # stage6: canopy brackets, cornerboards, platform edge (type/photo trim;
    # opening counts remain inferred - nomination not digitized)
    for u in (-9.0,-6.0,-3.0,0.0,3.0,6.0,9.0): s.box(u-0.07,u+0.07,4.3,4.85,2.5,3.15,mat='accent')
    for u,v in ((-9.5,1.0),(9.6,1.0),(-9.5,-7.0),(9.6,-7.0)): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,3.6,mat='trim')
    for u,v in ((18.3,16.6),(37.3,16.6),(18.3,24.1),(37.3,24.1)): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,3.8,mat='trim')
    s.box(-9.9,10.0,5.12,5.4,0.4,0.5,mat='trim')  # platform edge line

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m station (freight 6.0m) inferred 1-story depot form; no nomination heights digitized.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
