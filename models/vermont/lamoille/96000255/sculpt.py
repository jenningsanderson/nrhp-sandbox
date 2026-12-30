#!/usr/bin/env python3
"""Peoples Academy--Copley Building, Grout Observatory and Community Bandshell (96000255), Morristown, Lamoille County, VT.
Evidence: 1927-28 Copley Building, 60x145ft, 2-story+raised basement Classical Revival, tapestry brick Flemish bond, limestone trim, granite base, flat built-up roof, parapet with stone coping/balustrade (Sec.7, photo 1 viewed) 19-bay symmetrical facade: 3-bay end panels + central entrance pavilion + 5-bay flanking sections; ends 12 bays; narrow 3-sash 8/8 windows, basement 8/8 Six giant limestone Corinthian columns, entablature, Palladian-motif clock pediment with urns, carved frieze, recessed 3-bay porch, oak French doors, iron balustrade/lanterns Auditorium protrudes ~12ft at rear with giant round-arch windows; Grout Observatory (15ft dia brick cylinder, rotating dome) and half-octagonal bandshell are separate contributing buildings
Match: Chosen c79d2b6d score67.7 dist1.1m name 'Peoples Academy' polygon-overlap 0.96, but merged campus — see footprintProblem. Small in-polygon candidates ba23fef7/cbe3a9fd/c1aa01e7 are campus outbuildings/wings, not the Copley Building.
Footprint: merged campus footprint (6125m2: Copley + 1951 north wing + gym + 1958 east/south wings in one polygon); Copley Building identified as westernmost 44m lobe and modelled only. Stage 5: Grout Observatory (15ft-dia cylinder) and half-octagonal bandshell NOT placed -- the merged polygon has no separable circular/half-octagonal lobe and the small in-polygon candidates (33.7/150.5/52.8 m2, unidentified in the index) do not match the observatory's ~16 m2 plan, so any placement would invent identity; flagged for a separable footprint/survey instead
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
refinement, stage-5 fix (12-bay end elevations; observatory/bandshell
flagged, not placed -- see below). Pending re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF="96000255"; NAME="Peoples Academy--Copley Building, Grout Observatory and Community Bandshell"; GERS="c79d2b6d-3068-4066-97d0-093d3da68be0"
ANG=0; EAVE=11.0; TOTAL=13.2
WALL=[0.58, 0.3, 0.22]; ROOF=[0.35, 0.33, 0.32]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.59004833513514, 44.56277487027027)
FOOTPRINTS=[
 {'gersId': 'c79d2b6d-3068-4066-97d0-093d3da68be0', 'version': 1, 'outline': [[-72.5899896, 44.5634976], [-72.5902446, 44.5634786], [-72.5901798, 44.5630361], [-72.5902127, 44.5630337], [-72.5902028, 44.5629666], [-72.5904039, 44.5629515], [-72.5904002, 44.5629264], [-72.590485, 44.5629201], [-72.5904605, 44.5627542], [-72.5904245, 44.5627569], [-72.590421, 44.5627329], [-72.5904013, 44.5627344], [-72.5904484, 44.5626864], [-72.5902988, 44.5626118], [-72.5905736, 44.5625952], [-72.5905273, 44.5622076], [-72.5903029, 44.5622213], [-72.5903143, 44.562316], [-72.5902853, 44.5623178], [-72.5903113, 44.5625238], [-72.5899682, 44.5625459], [-72.5899531, 44.5624276], [-72.5896704, 44.562446], [-72.5896891, 44.5625921], [-72.589593, 44.5625985], [-72.5895909, 44.5625826], [-72.5895154, 44.562588], [-72.5895415, 44.562774], [-72.5898199, 44.5627541], [-72.5898389, 44.5628888], [-72.5891627, 44.5629374], [-72.589188, 44.5631163], [-72.5898403, 44.5630692], [-72.5898298, 44.5629955], [-72.5898839, 44.5629915], [-72.589892, 44.5630481], [-72.5899235, 44.5630457], [-72.5899896, 44.5634976]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000026000000ba3ebd63c22552c0efaf79b02048464000694991c62552c0797f171120484640a1f07e81c52552c0d3fb219111484640c40b7d0bc62552c0df05007d114846407d00f7e1c52552c0c3de1f4a0f484640937b702dc92552c0f8dd74cb0e48464052a3eb1dc92552c00b07e7f80d484640d4f19881ca2552c06ae10dc40d4846401c45d61aca2552c0e4576254084846407590d783c92552c0968c086b08484640c9772975c92552c00ef1b4a10748464004c18822c92552c0c62a4aae074846406ffe15e8c92552c0b5f3a21b064846408e379e74c72552c0feabd8a903484640627836f5cb2552c07b71981e034846404b390433cb2552c005c82b6bf6474640f98ed085c72552c0ab4e18def64746401d37a1b5c72552c03f027ff8f9474640d0b3fe3bc72552c0b67a9807fa47464064fd0ba9c72552c05f1ca6c700484640852bfb09c22552c0dc7f09810148464020aba5cac12552c0132faaa0fd474640d5daea28bd2552c00de2033bfe474640b1d35977bd2552c0763e970403484640d53c47e4bb2552c0ab23473a034846403b6178dbbb2552c03a26e6b40248464041dfcc9eba2552c09f8f32e202484640a088450cbb2552c001857afa08484640eb41f79bbf2552c04f988b5308484640275aa8ebbf2552c071a47dbd0c4846407a2178d7b42552c0ff582d550e48464085cc9541b52552c0192ce63114484640399787f1bf2552c044b1cba612484640334d7dc5bf2552c0c8258e3c10484640f7bb66a8c02552c08736001b10484640030b60cac02552c098c9cbf51148464014e97e4ec12552c0a4d3a9e111484640ba3ebd63c22552c0efaf79b020484640",-72.59004833513514,44.56277487027027)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-41,-22.7,-62,-17.8,0,11.0)  # Copley Building, front west x=-41
    s.box(-41.3,-22.4,-62.3,-17.5,11.0,11.55,mat="roof")
    s.walls(-22.7,-19.0,-52,-28,0,10.0)  # rear auditorium protrusion
    s.box(-22.9,-18.8,-52.2,-27.8,10.0,10.45,mat="roof")
    # Observatory/bandshell: intentionally absent (flagged in docstring/README);
    # no footprint evidence identifies their lobes in the merged polygon.
    F=((-41,-62),(-41,-17.8))
    for i in range(19):
        t=(i+0.5)/19
        if i in (8,9,10): continue
        s.win(F,t,1.15,1.6,4.6); s.win(F,t,1.15,6.0,9.6); s.win(F,t,1.0,0.35,1.35)
    # End elevations: documented 12 bays (stage 5; was 6), narrow units for
    # the 3-sash 8/8 windows, basement 8/8 row included, regular rhythm.
    for y in (-62,-17.8):
        for i in range(12):
            t=(i+0.5)/12
            s.win(((-41,y),(-22.7,y)),t,0.85,1.6,4.6)
            s.win(((-41,y),(-22.7,y)),t,0.85,6.0,9.6)
            s.win(((-41,y),(-22.7,y)),t,0.8,0.35,1.35)
    for v in (-47,-40,-33):
        s.win(((-19,-52),(-19,-28)),(v+52)/24,2.6,2.0,9.0,"arch")
    s.win(F,0.5,2.4,1.2,5.2,"door"); s.win(F,0.5,2.0,6.0,9.6)
    # monumental portico (west)
    s.box(-43.4,-41,-44.5,-35.3,0,1.2,mat="trim")
    for i in range(6): s.column(-42.9,-43.6+i*1.75,1.2,10.2,r=0.34)
    s.box(-43.5,-40.9,-44.7,-35.1,10.2,11.1,mat="trim")
    s.steps(((-43.4,-62),(-43.4,-17.8)),0.5,w=4.0,top=1.2,n=5)
    s.band(-41,-22.7,-62,-17.8,0,1.2,mat="trim",off=0.07)
    s.band(-41,-22.7,-62,-17.8,5.25,5.65,mat="trim",off=0.08)
    s.band(-41,-22.7,-62,-17.8,10.35,11.0,mat="trim",off=0.1)
    s.box(-43.2,-41.1,-42.2,-37.6,11.1,12.5,mat="trim")  # clock pediment block
    s.win(((-43.2,-42.2),(-43.2,-37.6)),0.5,1.5,11.35,12.35,"disc")
    for y in (-44.2,-35.6): s.cyl(-42.2,y,0.32,11.1,12.3,mat="trim",seg=8)  # urns
    s.rail(((-41.2,-61),(-41.2,-46)),11.55,12.35,n=15)
    s.rail(((-41.2,-34),(-41.2,-19)),11.55,12.35,n=15)
    for y in (-61.6,-18.2):
        for x in (-40.6,-23.1): s.box(x-0.35,x+0.35,y-0.35,y+0.35,0,11.0,mat="trim")  # quoins
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 11.0m, pediment 13.2m from 2 stories+raised basement+photo; Overture height 11.8m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
