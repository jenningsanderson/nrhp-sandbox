#!/usr/bin/env python3
"""Hawthorne USO Building (1941, opened Jan 1942), 950 E St.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. 90x160 ft standard USO
Type D Federal Recreation Building, modified I plan: central rectangular
gable-roofed social hall/stage, shallow back-stage wings at rear (east, no
windows), front (west) entry/lobby with half-hipped roof, bilaterally
symmetrical hipped-roof front wings (N restrooms, S offices/kitchen), row of
metal windows each side of double doors on front, two windows in each front
wing, three small windows S hall wall + two S front wing, two brick chimneys
(one at hall gable peak, one rear of N front wing), composition shingle roof,
green synthetic masonry veneer (1950s/60s) over originally white clapboard
(remains in gables), no ornament.
MATCH FLAG (reassigned): top candidates near NRHP point are 46-162 m2
fragments/houses, far too small for a 90x160 ft hall; chosen e86cae06
(782.4 m2, extent 35.7x28.0 m, 85.0 m SW of NRHP point) by size/address
convergence (950 E St; footprint width 28 m = 90 ft, length short of 160 ft
so footprint fit provisional). Anchor = footprint ring vertex-mean.
Frame u=east (hall axis), v=north; front bar at -u, hall extends +u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000703"; NAME="Hawthorne USO Building"; GERS="e86cae06-1e50-457d-aa2d-cdeb9324e3a5"
ANG=0; EAVE=3.8; TOTAL=8.2
WALL=[0.45, 0.55, 0.42, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.15, 0.15, 0.14, 1]; TEXTURE="stucco"
ANCHOR=(-118.6241762125, 38.531324825)
FOOTPRINTS=[
 {'gersId': 'e86cae06-1e50-457d-aa2d-cdeb9324e3a5', 'version': 2, 'outline': [[-118.6241939, 38.5314465], [-118.6243664, 38.531447], [-118.6243676, 38.5311942], [-118.624186, 38.5311937], [-118.6241858, 38.531252], [-118.6239583, 38.5312513], [-118.6239576, 38.5314066], [-118.6241941, 38.5314073], [-118.6241939, 38.5314465]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000036b7f8caf2a75dc06e895c7006444340292e7d9ef5a75dc056478e7406444340a6ab85a3f5a75dc09669ea2bfe434340bf27d6a9f2a75dc0aeabb827fe4343402b68ffa8f2a75dc0a1f7c610004443405624cbeeeea75dc08fbae70a00444340cd85dbebeea75dc074f0a72105444340cb76cfcbf2a75dc0862d87270544434036b7f8caf2a75dc06e895c7006444340",-118.6241762125,38.531324825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: hall lengthened/narrowed within the trace (27x13.6 m vs former
    # 28x17 m) for Type D proportions; NOT stretched to documented 48.8 m --
    # footprint remains too-small/truncated, flagged in README.
    s.walls(-11,16,-6.8,6.8,0,5.0)  # central hall
    s.roof_gable(-11,16,-6.8,6.8,5.0,8.2,axis='u',over=0.4,gable='trim')  # white clapboard gable ends
    s.walls(-16.5,-11,3,14,0,3.8); s.walls(-16.5,-11,-14,-3,0,3.8)  # front wings
    s.roof_hip(-16.5,-11,3,14,3.8,5.4,2.2,over=0.4); s.roof_hip(-16.5,-11,-14,-3,3.8,5.4,2.2,over=0.4)
    s.walls(-17,-11,-3,3,0,3.6)  # entry/lobby
    s.roof_hip(-17,-11,-3,3,3.6,5.2,2.0,over=0.4)  # half-hipped entry roof
    s.walls(16,19,-11,11,0,4.2)  # shallow rear back-stage wings (within footprint east end)
    s.roof_shed_u(16,19,-11,11,4.2,4.2,over=0.3)
    W((-17,3),(-17,-3),[0.5],1.8,0.1,2.6,'door')
    W((-16.5,14),(-16.5,3),[0.25,0.5,0.75],1.4,1.2,2.7); W((-16.5,-3),(-16.5,-14),[0.25,0.5,0.75],1.4,1.2,2.7)  # front window rows
    W((-16.5,14),(-11,14),[0.3,0.72],1.2,1.2,2.7); W((-11,-14),(-16.5,-14),[0.28,0.7],1.2,1.2,2.7)  # two in each front wing end
    W((-4,-6.8),(13,-6.8),[0.18,0.5,0.82],0.9,2.2,3.4)  # three small S hall windows
    W((-14,-14),(-10,-14),[0.3,0.7],1.0,1.2,2.6)  # two S front-wing windows
    W((-11,6.8),(16,6.8),[0.12,0.88],1.0,0.1,2.4,'door')  # covered side doors to hall (N shown; S mirrored below)
    W((16,-6.8),(-11,-6.8),[0.12,0.88],1.0,0.1,2.4,'door')
    W((16,-1),(16,1),[0.5],0.6,6.5,7.25)  # small rear gable vent (Photo 3)
    W((19,11),(19,-11),[0.3,0.7],1.1,0.1,2.5,'door')  # rear stage doors; back-stage wings otherwise windowless as documented
    s.chimney(8,0,7.4,9.1,0.85,mat='roof')  # hall gable-peak brick chimney, clear of ridge
    s.chimney(-11.5,12,4.5,6.4,0.85,mat='roof')  # rear of N front wing, brick
    s.box(-17.4,-16.9,-2.6,2.6,2.9,3.3,mat='trim')  # entry sign band (lettering not modelled)
    s.steps(((-17,3),(-17,-3)),0.5,w=2.4,top=0.35,n=2)
    s.band(-16.5,-11,3,14,3.55,3.8,mat='trim',off=0.05); s.band(-16.5,-11,-14,-3,3.55,3.8,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8 m front wings / hall ridge 8.2 m from Photos 1-3 proportion (door/person scale, tall hall gable); no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
