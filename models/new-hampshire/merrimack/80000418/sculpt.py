#!/usr/bin/env python3
"""Upham--Walker House (80000418), 18 Park St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1831 2.5-storey brick late-Federal dwelling, five-bay facade, gable roof with gables front/rear forming full pediment over principal (south) elevation, blind semicircular arch in tympanum enclosing sash+louvered fan, three chimneys, granite lintels/lug sills, granite portico (two tapered monolithic columns, single granite slab roof, wooden balustrade), arched doorway with sidelights/semi-elliptical fan, stone foundation/granite plinth, projecting cornice returning as pediment, wooden 2.5-storey wing + attached stable behind, shallow brick west bay. Photo 1 (south front) viewed: dark shutters.
MATCH: confident: score 38.7, dist 1.3m, area 335m2; REJECTED near-tied 3934d9ff 1280m2 'New Hampshire State Library' at 2.8m by name/size, and State House/church candidates by name. Outline = main house (south, v -16..-2) + wing/stable (north, narrower); modelled as such. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 16deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000418"; NAME="Upham--Walker House"; GERS="628ba7ca-ffc5-4c5f-b570-2dd2a3da7162"
ANG=16; EAVE=7.4; TOTAL=11.1
WALL=[0.6, 0.34, 0.29, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.45, 0.32, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-71.538300525, 43.207555649999996)
FOOTPRINTS=[
 {'gersId': '628ba7ca-ffc5-4c5f-b570-2dd2a3da7162', 'version': 2, 'outline': [[-71.5383254, 43.207718], [-71.5384097, 43.2077001], [-71.5383394, 43.2075243], [-71.5383648, 43.2075189], [-71.5383458, 43.2074713], [-71.53833, 43.2074747], [-71.5383021, 43.207405], [-71.5381271, 43.2074422], [-71.5381751, 43.2075624], [-71.5382709, 43.207542], [-71.5383153, 43.2076529], [-71.5383007, 43.207656], [-71.5383254, 43.207718]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000cbe660ec73e251c03065e080969a45405956f54d75e251c01e70b8ea959a45407d49192774e251c00ad00028909a45405354a29174e251c0a466b4fa8f9a4540183cf14174e251c0e72d686b8e9a45402a1dacff73e251c0ab9fed878e9a45408fb7a68a73e251c071033e3f8c9a4540d8e5a5ac70e251c0b8674c778d9a45406181f97571e251c08cf09b67919a4540ddf8c90773e251c0f1457bbc909a4540ee1b04c273e251c0b435c75e949a45407d7ac78473e251c0ba68c878949a4540cbe660ec73e251c03065e080969a4540",-71.538300525,43.207555649999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
# stage1 massing
    s.walls(-4.7,10.0,-16.0,-2.2,0,7.4)  # main house, front south -v
    s.roof_gable(-4.7,10.0,-16.0,-2.2,7.4,11.1,axis='v',over=0.45)  # pediment front/rear
    s.walls(-4.0,2.6,-2.2,10.7,0,6.4)  # wooden wing
    s.roof_gable(-4.0,2.6,-2.2,10.7,6.4,8.9,axis='v',over=0.35)
    s.walls(-4.0,2.9,10.7,17.7,0,5.4)  # attached stable
    s.roof_gable(-4.0,2.9,10.7,17.7,5.4,7.8,axis='v',over=0.35)
    s.walls(-6.0,-4.7,-8.0,-2.6,0,6.6)  # shallow west bay
    s.roof_gable(-6.0,-4.7,-8.0,-2.6,6.6,7.6,axis='u',over=0.25)
    # stage2 openings
    F=((10.0,-16.0),(-4.7,-16.0))
    s.win(F,0.5,1.45,0.35,3.25,'door')
    for u in (-3.2,-0.1,2.65,5.75,8.75):
        if abs(u-2.65)>0.1: s.win(F,(10.0-u)/14.7,1.05,1.05,3.45)
        s.win(F,(10.0-u)/14.7,1.05,4.35,6.7)
    s.win(F,0.5,1.15,7.9,10.0,'arch')  # tympanum sash + fan
    for v in (-13.5,-9.5,-5.5):
        s.win(((10.0,-16.0),(10.0,-2.2)),(v+16)/13.8,0.95,1.1,3.4); s.win(((10.0,-16.0),(10.0,-2.2)),(v+16)/13.8,0.95,4.4,6.6)
    s.win(((10.0,-16.0),(10.0,-2.2)),0.72,1.1,0.35,2.9,'door')  # east door
    for v in (1.5,5.5,9.0):
        s.win(((2.6,-2.2),(2.6,10.7)),(v+2.2)/12.9,0.9,1.1,3.2); s.win(((2.6,-2.2),(2.6,10.7)),(v+2.2)/12.9,0.9,4.2,6.0)
    s.win(((2.9,17.7),(-4.0,17.7)),0.5,1.7,0.2,2.9,'door')
    # stage3 refinement
    s.band(-4.7,10.0,-16.0,-2.2,7.0,7.4,mat='trim',off=0.13)  # projecting cornice
    s.band(-4.7,10.0,-16.0,-2.2,0,0.65,mat='trim',off=0.08)  # granite plinth
    s.box(0.9,4.4,-17.15,-16.0,3.55,3.9,mat='trim')  # granite portico slab
    for u in (1.25,4.05): s.column(u,-16.85,0.35,3.55,0.21)
    s.rail(((0.95,-17.1),(4.35,-17.1)),3.9,4.65,n=9)
    s.steps(F,0.5,w=2.6,top=0.35,n=3)
    s.chimney(-3.4,-13.5,9.3,11.9,w=0.95,mat='accent'); s.chimney(8.7,-13.5,9.3,11.9,w=0.95,mat='accent'); s.chimney(8.4,-3.6,8.8,11.2,w=0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 11.1m: 2.5 storeys + tall pediment gable from Photo 1; Overture height 8.92m corroborates.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
