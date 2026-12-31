#!/usr/bin/env python3
"""Indian Oaks (83000174), Warwick, Kent County, RI.
Evidence: Indian Oaks/Aldrich Estate 1899-1911 Carrere & Hastings: large stone French Renaissance mansion, main block 2 stories + tall slate hip roof with 3rd story/garret, 7 bays broad entrance front west with projecting end pavilions flanking 1-story 5-bay limestone entrance block (paired Ionic pilasters, central arched entrance Ionic columns/segmental pediment, dentil entablature, roof balustrade), 2.5-story hip-roofed 4-bay side wings via 2-story connecting bays, segmental/arched 2nd-story windows breaking eaves, random-coursed rough ashlar, limestone quoins/stringcourses/surrounds; east bay facade 9 bays, 3-bay limestone loggia engaged Tuscan columns/balustrade. Photo ph-1 bay/east facade facing SW: steep slate hip, dormers, chimneys, loggia arches. Estate outbuildings (gate lodge, stable/carriage/tower, boathouse, caretaker) not modelled.
Match: Chosen c655ba91 score 45.7 dist 24.3m area 1494.4m2 named 'Aldrich Mansion' in Overture, polygon-overlap 1.00; name/size/height (h11.27) convergence decisive vs b9fc392d (30.0, 5603m2 merged seminary complex S) and 064aa113 (30.0, 1441m2 school buildings). Complex partial: mansion only, outbuildings flagged not modelled.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000174"; NAME="Indian Oaks"; GERS="c655ba91-2064-48d0-9642-564b84c71b1d"
ANG=-12; EAVE=9.5; TOTAL=14.8
WALL=[0.58, 0.54, 0.48]; ROOF=[0.26, 0.28, 0.33]; ACCENT=[0.86, 0.83, 0.74]; TEXTURE="ashlar"
ANCHOR=(-71.37677856, 41.68138930)
FOOTPRINTS=[
 {'gersId': 'c655ba91-2064-48d0-9642-564b84c71b1d', 'version': 2, 'outline': [[-71.3769071, 41.681323], [-71.3769936, 41.6810199], [-71.3768659, 41.6809996], [-71.3768108, 41.6811928], [-71.3766352, 41.6811649], [-71.3765279, 41.6815412], [-71.3767039, 41.6815692], [-71.3766402, 41.6817926], [-71.3767722, 41.6818136], [-71.3768678, 41.6814784], [-71.376787, 41.6814655], [-71.3768311, 41.6813109], [-71.3769071, 41.681323]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005508f53e1fd851c09d81919735d7444049b3c3a920d851c06d36fba82bd7444091de26921ed851c0674bb1fe2ad74440e5b10bab1dd851c0a5225f5331d744406fa186ca1ad851c07057546930d7444005227a0819d851c03470f6bd3cd74440a4b1acea1bd851c0fefad7a83dd74440f8567fdf1ad851c0d1d3dbfa44d74440b04225091dd851c0e8fb04ab45d7444097fa1e9a1ed851c0187728af3ad74440b5a338471dd851c018edf1423ad7444068a730001ed851c044f4103235d744405508f53e1fd851c09d81919735d74440",-71.37677856,41.68138930)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    win=lambda *a,**k: s.win(*a,mat="roof",**k)  # dark sash; accent = brick/stone/teal
    # stage-1 massing: main block centre, side wings N/S, entrance block W, loggia/terrace E; u east, v north
    s.walls(-10,3,-15,15,0,9.5); s.roof_hip(-10,3,-15,15,9.5,15.2,4.2)  # deepened main, taller hip
    s.walls(-8,1,15,38,0,8.0); s.roof_hip(-8,1,15,38,8.0,12.2,3.4)  # recessed connecting wing N
    s.walls(-8,1,-38,-15,0,8.0); s.roof_hip(-8,1,-38,-15,8.0,12.2,3.4)  # recessed connecting wing S
    s.walls(-9.5,2.5,38,46,0,8.6); s.roof_hip(-9.5,2.5,38,46,8.6,12.8,3.0)  # projecting end pavilion N
    s.walls(-9.5,2.5,-46,-38,0,8.6); s.roof_hip(-9.5,2.5,-46,-38,8.6,12.8,3.0)  # projecting end pavilion S
    s.walls(-13.5,-10,-8,8,0,4.6)  # limestone entrance block west
    s.walls(3,9,-8,8,0,4.6)  # east loggia
    s.box(9,16.8,-20,20,0,0.7,mat="trim")  # east terrace slab in footprint
    for v in (-12,-8,-4,0,4,8,12):  # 7-bay entrance front west
        win(((-10,-15),(-10,15)),(v+15)/30,1.1,1.2,4.0,"arch"); win(((-10,-15),(-10,15)),(v+15)/30,1.1,5.4,8.8,"arch")
    for v in (-34,-28,-22,-17,17,22,28,34):  # 4-bay wings, recessed west face
        win(((-8,-38),(-8,38)),(v+38)/76,1.05,1.2,3.8,"arch"); win(((-8,-38),(-8,38)),(v+38)/76,1.05,5.0,8.2,"arch")
        win(((1,38),(1,-38)),(v+38)/76,1.0,5.0,8.2,"arch")
    for v in (-42,42):  # end pavilion bays
        win(((-9.5,-46),(-9.5,46)),(v+46)/92,1.1,1.2,4.0,"arch"); win(((-9.5,-46),(-9.5,46)),(v+46)/92,1.1,5.2,8.4,"arch")
    for v in (-14,-10.5,-7,-3.5,0,3.5,7,10.5,14):  # 9-bay east facade
        win(((3,15),(3,-15)),(v+15)/30,1.1,5.4,8.8,"arch")
        if abs(v)>5: win(((3,15),(3,-15)),(v+15)/30,1.1,1.2,4.0,"arch")
    for v in (-4.5,0,4.5):
        win(((9,8),(9,-8)),(v+8)/16,1.9,0.7,4.1,"arch")  # loggia arches east
        win(((-13.5,-8),(-13.5,8)),(v+8)/16,1.4,0.7,3.9,"arch" if v==0 else "rect")
    for v in (-12,-8,-4,0,4,8,12): s.dormer(-6.5,v,"W",10.8,w=1.2,h=1.8,depth=1.6)
    for v in (-12,-8,-4,4,8,12): s.dormer(-0.5,v,"E",10.8,w=1.2,h=1.8,depth=1.6)
    for v in (-32,-25,-18,18,25,32): s.dormer(-5.0,v,"W",9.0,w=1.1,h=1.6,depth=1.5)
    for (u,v) in [(-3.5,-9),(-3.5,9),(-3.5,-26),(-3.5,26)]:
        s.chimney(u,v,12.4,16.0,w=1.15,mat="wall")
    for v in (-7,-3.5,3.5,7): s.column(-13.8,v,0,4.6,r=0.2)  # entrance Ionic columns
    for v in (-6,-2,2,6): s.column(9.2,v,0,4.6,r=0.18)  # loggia Tuscan columns
    s.band(-10,3,-15,15,9.15,9.55,mat="accent",off=0.12); s.band(-10,3,-15,15,4.55,4.9,mat="accent",off=0.1)  # limestone stringcourses
    s.band(-8,1,-38,38,4.55,4.85,mat="accent",off=0.08)
    s.band(-10,3,-15,15,0,0.8,mat="accent",off=0.08)
    s.box(-13.8,-9.8,-8.4,8.4,4.6,5.05,mat="accent"); s.rail(((-13.6,-8.2),(-13.6,8.2)),5.05,5.9,n=11)
    s.box(2.8,9.3,-8.4,8.4,4.6,5.05,mat="accent"); s.rail(((9.1,-8.2),(9.1,8.2)),5.05,5.9,n=11)
    for (u,v) in [(-10,-15),(-10,15),(3,-15),(3,15)]:  # limestone quoins, main corners
        for i in range(6):
            s.box(u-0.18,u+0.55,v-0.18,v+0.55,i*1.55,i*1.55+0.8,mat="accent")
    for v in (-6,-3,3,6): s.box(-13.65,-13.45,v-0.25,v+0.25,0,4.6,mat="accent")  # entrance pilasters
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m/hip top 14.8m from 2 stories + tall slate hip with 3rd story/garret + photo; Overture h11.27 ML under-read of ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
