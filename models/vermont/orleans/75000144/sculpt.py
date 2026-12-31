#!/usr/bin/env python3
"""Greensboro Depot (75000144), Greensboro Bend, Orleans County, VT.
Evidence: Rectangular wood depot 22x44ft on fieldstone foundation, flush siding, gable roof with substantial eaves on carved timber outriggers, standing-seam metal south slope.
Evidence: Paneled waiting-room doors in end bays north/south, three-sided agent bay centred north (trackside), trefoil frieze band under eaves, vertical-board gable infill with ornament.
Evidence: One-story freighthouse in line c.30ft west, clapboard, slate gable roof, large loading doors, connected by gabled canopy on timber posts. Photo 1 shows depot right, freighthouse left, canopy between.
Match: Chosen 12dbcd27 score115 point-in-footprint name-sim 1.00; neighbours >39m rejected.
Footprint problem: merged/oversize: 48.7m footprint merges depot (22x44ft), freighthouse, connecting canopy and platform; modelled at documented building scale inside footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 165 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix
(after independent stage-3 judge, HELD): depot at documented 22x44 ft,
smaller freighthouse, c.30 ft canopy gap, three-sided agent bay, loading
platform, two windows per gable end."""
import sys
from pathlib import Path
REF="75000144"; NAME='Greensboro Depot'; GERS="12dbcd27-0854-4ffc-ae76-a297d5140f9c"
ANG=165; EAVE=3.9; TOTAL=6.5
WALL=[0.88, 0.84, 0.74]; ROOF=[0.4, 0.42, 0.44]; ACCENT=[0.24, 0.2, 0.16]; TEXTURE="clapboard"
ANCHOR=(-72.26439241666667, 44.546564775)
FOOTPRINTS=[
 {'gersId': '12dbcd27-0854-4ffc-ae76-a297d5140f9c', 'version': 1, 'outline': [[-72.2641542, 44.5464612], [-72.2641157, 44.5465611], [-72.2643068, 44.5465984], [-72.2643102, 44.5465894], [-72.2644113, 44.5466092], [-72.2644078, 44.5466183], [-72.2647068, 44.5466764], [-72.2647431, 44.5465818], [-72.2644098, 44.546517], [-72.2644033, 44.5465338], [-72.2643657, 44.5465265], [-72.2643743, 44.5465042], [-72.2641542, 44.5464612]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000778604e7e71052c03744cb70f24546400d778945e71052c005e2d0b6f545464011871167ea1052c0e105b6eff6454640f33f5475ea1052c08eab36a4f6454640588c5f1dec1052c0abd84e4af7454640ab73b10eec1052c093f2a496f7454640d841caf4f01052c05dbf057ef9454640de150b8df11052c05ecb7564f64546407bef1417ec1052c0a1dae044f4454640169dd1fbeb1052c04d94ced1f4454640c9eb1c5eeb1052c0dcf29194f4454640c9192f82eb1052c0361081d9f3454640778604e7e71052c03744cb70f2454640",-72.26439241666667,44.546564775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # documented scale inside the merged footprint, centred on the anchor:
    # depot 13.4 x 6.7 m (44 x 22 ft), freighthouse smaller 10.0 x 6.5 m,
    # connecting canopy spans the c.30 ft (9.1 m) gap between them
    s.walls(-16.25,-2.85,-3.35,3.35,0,3.9); s.roof_gable(-16.25,-2.85,-3.35,3.35,3.9,6.5,axis="u",over=0.9)
    s.walls(6.25,16.25,-3.25,3.25,0,3.7); s.roof_gable(6.25,16.25,-3.25,3.25,3.7,6.1,axis="u",over=0.7)
    s.roof_gable(-2.85,6.25,-2.6,2.6,3.5,4.7,axis="u",over=0.3)  # connecting canopy
    for u in (-2.2,1.7,5.6):
        s.column(u,-2.4,0,3.5,r=0.13); s.column(u,2.4,0,3.5,r=0.13)
    # three-sided agent bay centred on the north (trackside) elevation
    s.prism([(-11.3,3.3),(-10.5,4.35),(-8.6,4.35),(-7.8,3.3)],0,3.25,mat="wall",cap="roof")
    W(((-10.5,4.35),(-8.6,4.35)),(0.5,),1.25,1.1,2.85)
    W(((-11.3,3.3),(-10.5,4.35)),(0.5,),0.7,1.1,2.85)
    W(((-8.6,4.35),(-7.8,3.3)),(0.5,),0.7,1.1,2.85)
    for seg in (((-16.25,3.35),(-2.85,3.35)),((-16.25,-3.35),(-2.85,-3.35))):
        s.win(seg,0.1,1.15,0.25,2.8,"door"); s.win(seg,0.9,1.15,0.25,2.8,"door")
        W(seg,(0.3,0.7),1.05,1.15,2.85)
    for u in (-16.25,-2.85):  # two windows in each gable end (east documented)
        W(((u,-3.35),(u,3.35)),(0.32,0.68),0.95,1.15,2.85)
        for v in (-1.7,0,1.7):  # half-timber verticals in gable infill
            s.box(u-0.07,u+0.07,v-0.09,v+0.09,3.9,5.6-abs(v)*0.55,mat="accent")
    # freighthouse: two large loading doors north, windows south, platform
    for uc in (8.9,13.6):
        s.box(uc-1.15,uc+1.15,3.18,3.4,0.2,3.1,mat="accent")
        W(((6.25,-3.25),(16.25,-3.25)),((uc-6.25)/10,),1.0,1.2,2.8)
    s.box(6.1,16.4,3.3,4.7,0,0.85,mat="trim")  # loading platform, north
    s.box(-16.4,-2.7,3.4,4.6,0,0.6,mat="trim")  # depot platform, trackside
    s.brackets(((-16.25,3.35),(-2.85,3.35)),3.9,n=9); s.brackets(((-16.25,-3.35),(-2.85,-3.35)),3.9,n=9)
    s.band(-16.25,-2.85,-3.35,3.35,3.35,3.75,mat="accent",off=0.09)  # trefoil frieze band
    s.chimney(-9.55,0,5.4,7.2,w=0.7,mat="accent"); s.chimney(11.25,0,5.0,6.8,w=0.65,mat="accent")
    for u,v in ((-16.25,-3.35),(-16.25,3.35),(-2.85,-3.35),(-2.85,3.35),
                (6.25,-3.25),(6.25,3.25),(16.25,-3.25),(16.25,3.25)):  # corner boards
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,3.9,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m/ridge 6.5m from 1-story depot photos; Overture height 7.2m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
