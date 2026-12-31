#!/usr/bin/env python3
"""Goodsprings Schoolhouse (San Pedro Ave. E of jct. with Esmeralda St., Goodsprings).
Evidence: Goodsprings Schoolhouse (1913, Colonial Revival, San Pedro Ave). NPS Text/Photos PDFs not digitized ('not yet been digitized' placeholder); substitute sources: NPS asset record (Colonial Revival, Price, 1913/1916/1934) + published photo description (single-story red-brick, gabled shingled roof, white-trimmed windows, two covered entrances, distinctive bell tower/spire) - URLs in README; Mapillary panorama search no coverage within 300 m. Bay rhythm inferred from footprint 19.7x23.3 m, labelled inference. NOT NPS-photo-reviewed.
MATCH: ACCEPT top: score 38.7 (>=34), 1.3 m, 314.9 m2, margin 20.3 over next.
Frame u at -1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000121"; NAME='Goodsprings Schoolhouse'; GERS="83383be0-c194-4ea7-bf68-cca3cdc44411"
ANG=-1; EAVE=4.0; TOTAL=8.6
WALL=[0.66, 0.36, 0.28, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-115.43560244, 35.83154612)
FOOTPRINTS=[
 {'gersId': '83383be0-c194-4ea7-bf68-cca3cdc44411', 'version': 2, 'outline': [[-115.4354759, 35.8315177], [-115.4355387, 35.8315187], [-115.4355354, 35.8316539], [-115.4356723, 35.8316561], [-115.4356738, 35.8315959], [-115.4356293, 35.8315952], [-115.4356312, 35.8315172], [-115.4356941, 35.8315182], [-115.4356959, 35.8314459], [-115.4354778, 35.8314424], [-115.4354759, 35.8315177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008e2c4fd6dedb5cc0c7c5072c6fea41401c29b6dddfdb5cc097416b346fea414005d0decfdfdb5cc0a10b8fa273ea41407a11120ee2db5cc06b8203b573ea414057ae5c14e2db5cc06dfe04bc71ea41407b2bb759e1db5cc05bc125b671ea41408147af61e1db5cc0df07d6276fea4140daa38169e2db5cc0af8339306fea414015600e71e2db5cc05772bad16cea4140944847dededb5cc0fe405eb46cea41408e2c4fd6dedb5cc0c7c5072c6fea4140",-115.43560244,35.83154612)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-8.4,11.7,-11.4,12.2,0,0.5,mat='trim')
    s.walls(-8.0,11.3,-9.5,9.5,0.5,4.0)
    s.roof_gable(-8.0,11.3,-9.5,9.5,4.0,6.2,axis='v',over=0.5)
    s.walls(-1.45,1.45,-11.2,-9.5,0.5,7.0,sides='NESW')  # bell tower, front
    s.pyramid(0,-10.35,1.8,1.12,7.0,8.6)  # spire (stage-5: taller, narrower)
    s.walls(8.6,11.3,-11.0,-9.5,0.5,3.1,sides='NESW')  # second covered entrance
    s.roof_hip(8.6,11.3,-11.0,-9.5,3.1,3.8,0.9,over=0.3)
    W((-8.0,-9.5),(11.3,-9.5),[0.12,0.3,0.68,0.86],1.15,1.25,3.3)
    W((-1.6,-11.2),(1.6,-11.2),[0.5],1.4,0.5,3.1,'door')
    W((-1.6,-11.2),(1.6,-11.2),[0.5],1.1,4.5,5.9,'arch')  # belfry opening
    W((8.6,-11.0),(11.3,-11.0),[0.5],1.2,0.5,2.9,'door')
    W((11.3,-9.5),(11.3,9.5),[0.2,0.42,0.64,0.86],1.15,1.25,3.3)
    W((-8.0,9.5),(-8.0,-9.5),[0.2,0.42,0.64,0.86],1.15,1.25,3.3)
    W((-8.0,9.5),(11.3,9.5),[0.2,0.45,0.7,0.9],1.15,1.25,3.3)
    s.band(-8.0,11.3,-9.5,9.5,3.65,4.0,mat='trim',off=0.07)  # white cornice trim
    s.chimney(7.5,4.0,5.2,6.8,0.8)
    s.steps(((-1.6,-11.2),(1.6,-11.2)),0.5,w=2.0,top=0.5,n=3)

    # Stage-5 fix: distinctive bell tower/spire, gabled shingled roof, two
    # covered entrances, white-trimmed regular windows. Substitute-source /
    # inferred bay rhythm retained; NOT NPS-photo-reviewed.
    W((-1.45,-11.2),(1.45,-11.2),[0.5],1.05,5.15,6.65,'arch')  # belfry opening, front
    W((1.45,-11.2),(1.45,-9.5),[0.5],0.8,5.15,6.65,'arch')  # belfry opening, side
    s.band(-1.45,1.45,-11.2,-9.5,4.85,5.1,mat='trim',off=0.08)  # tower string course
    s.band(-1.45,1.45,-11.2,-9.5,6.72,7.0,mat='trim',off=0.1)  # belfry cornice
    for u in (-1.45,1.45):
        s.box(u-0.14,u+0.14,-11.34,-11.06,0.5,7.0,mat='trim')  # white tower corners
    for u in (-1.25,1.25): s.column(u,-11.75,0.5,3.15,0.11)  # covered entry 1 posts
    s.roof_gable(-1.7,1.7,-12.0,-11.0,3.15,3.85,axis='v',over=0.22)
    for u in (8.85,11.05): s.column(u,-11.45,0.5,3.1,0.11)  # covered entry 2 posts
    s.box(8.45,11.45,-11.7,-10.9,3.02,3.28,mat='trim')
    W((-8.0,-9.5),(11.3,-9.5),[0.12,0.3,0.68,0.86],1.15,1.25,3.3,mat='accent')
    for u in (-5.68,-2.21,4.82,8.3):
        s.box(u-0.68,u+0.68,-9.68,-9.42,3.28,3.5,mat='trim')  # white window heads
        s.box(u-0.68,u+0.68,-9.68,-9.42,1.02,1.24,mat='trim')  # white sills
    W((-8.0,-9.5),(11.3,-9.5),[0.5],0.9,4.55,5.65,'arch')  # gable window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0 m, gable ridge 6.2 m, bell tower/spire 8.6 m (stage-5, taller/narrower spire; substitute photo); Overture height 3.44 m consistent with eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
