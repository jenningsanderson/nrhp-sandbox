#!/usr/bin/env python3
"""Carroll County Court House (07000949), 20 Courthouse Square, Ossipee.
Evidence: text+photos. 1916 Colonial Revival courthouse, I-plan three brick sections same height, intersecting slate hip roofs: front (NE, +u) 2.5-story 3-bay offices, narrower central 1.5-story courtroom with tall semicircular-arch windows 3 per side, rear 2.5-story judge/jury section. Monumental 2-story gable portico center front: 4 coupled Roman Doric columns + pilasters, pediment with circular 6-pane window, name frieze (lettering not modelled), semi-elliptical arched entrance with sidelights, triple window above, limestone quoins/water table/flat arches, dentil/modillion cornice, two wide brick chimneys straddling front ridge symmetric about portico. Photos 1/3/5 viewed.
MATCH confident: b5bd6b4a-d0ee-4df8-88ba-0f0e4b1bca0a v1 score 39.2 dist 0.8m area 483.0m2 name=None evidence=['dist 0.8m']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.11737097299994, 43.68506672700005].
Frame: u at 61deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="07000949"; NAME="Carroll County Court House"; GERS="b5bd6b4a-d0ee-4df8-88ba-0f0e4b1bca0a"
ANG=61; EAVE=9.0; TOTAL=11.6
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.35, 0.37, 0.4, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-71.1172739882353, 43.685055647058824)
FOOTPRINTS=[{'gersId': 'b5bd6b4a-d0ee-4df8-88ba-0f0e4b1bca0a', 'version': 1, 'outline': [[-71.1174435, 43.6850031], [-71.1174895, 43.6849424], [-71.1173009, 43.6848676], [-71.117258, 43.6849243], [-71.1172741, 43.6849307], [-71.1171909, 43.6850406], [-71.1171588, 43.6850279], [-71.1171069, 43.6850963], [-71.1171723, 43.6851222], [-71.1171614, 43.6851365], [-71.1172091, 43.6851555], [-71.1172338, 43.6851652], [-71.1172421, 43.6851542], [-71.1173055, 43.6851793], [-71.1173591, 43.6851086], [-71.1173355, 43.6850992], [-71.1174164, 43.6849924], [-71.1174435, 43.6850031]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000120000002de8bd3184c751c04e147c2eaed74540e607aef284c751c066d24b31acd74540a652a2db81c751c0850bd4bda9d7454071ccb22781c751c02b5e7699abd74540be0a3a6b81c751c0614326cfabd74540e2b8420e80c751c053b70e69afd74540129c9f877fc751c07dac85feaed74540b368f0ad7ec751c0288e4d3cb1d74540d01f3fc07fc751c0bd619115b2d74540a15687927fc751c0e065868db2d74540cad2985a80c751c05796e82cb3d74540173f32c280c751c0bc2d477eb3d74540b84d02e580c751c0c8db0022b3d745400589edee81c751c0b6b28ef4b3d74540d518becf82c751c0ab9a7ba3b1d745403acac16c82c751c00542a154b1d74540e68013c083c751c01801bad4add745402de8bd3184c751c04e147c2eaed74540",-71.1172739882353,43.685055647058824)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(1.8,12.2,-9.2,8.6,0,9.0)  # front section, NE facade u=12.2
    s.roof_hip(1.8,12.2,-9.2,8.6,9.0,11.6,4.2,over=0.4)
    s.walls(-12.0,1.8,-6.6,6.6,0,9.0)  # central courtroom
    s.roof_hip(-12.0,1.8,-6.6,6.6,9.0,11.6,5.0,over=0.4)
    s.walls(-19.2,-12.0,-8.0,8.9,0,9.0)  # rear section
    s.roof_hip(-19.2,-12.0,-8.0,8.9,9.0,11.6,3.2,over=0.4)

    F=((12.2,8.6),(12.2,-9.2))  # front NW->SE
    for t in (0.16,0.84):
        s.win(F,t,1.25,2.2,5.0,'arch'); s.win(F,t,1.25,5.9,8.4)
        s.win(F,t,0.9,0.4,1.7)
    s.win(F,0.5,2.8,1.6,5.4,'arch')  # semi-elliptical entrance arch
    s.win(F,0.5,1.9,1.6,4.3,'door')
    s.win(F,0.5,2.2,6.0,8.5)  # triple window above entrance
    for seg in (((1.8,8.6),(12.2,8.6)),((12.2,-9.2),(1.8,-9.2))):
        for t in (0.3,0.7):
            s.win(seg,t,1.2,2.2,5.0,'arch'); s.win(seg,t,1.2,5.9,8.4); s.win(seg,t,0.9,0.4,1.7)
    for seg in (((-12.0,6.6),(1.8,6.6)),((1.8,-6.6),(-12.0,-6.6))):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.5,2.4,7.6,'arch')  # courtroom tall arch
        for t in (0.3,0.7): s.win(seg,t,0.9,0.4,1.7)
    for seg in (((-19.2,8.9),(-12.0,8.9)),((-12.0,-8.0),(-19.2,-8.0))):
        for t in (0.3,0.7):
            s.win(seg,t,1.2,2.2,5.0,'arch'); s.win(seg,t,1.2,5.9,8.4)
    Bk=((-19.2,-8.0),(-19.2,8.9))
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,1.2,2.2,5.0,'arch'); s.win(Bk,t,1.2,5.9,8.4)

    s.box(12.2,13.7,-4.6,4.2,8.9,9.25,mat='trim')  # portico entablature/pediment base
    s.roof_gable(12.2,13.7,-4.6,4.2,9.25,11.0,axis='u',over=0.25)
    for v in (-4.1,-3.3,2.9,3.7): s.column(13.35,v,1.5,8.9,0.27)
    s.win(((13.7,4.2),(13.7,-4.6)),0.5,1.1,9.5,10.6,'disc')  # pediment circular window
    s.box(12.2,14.2,-5.2,4.8,0,1.5,mat='accent')  # portico base
    s.steps(((14.2,4.8),(14.2,-5.2)),0.5,w=4.5,top=1.5,n=3)
    s.chimney(7.0,-5.2,10.2,12.8,1.15,mat='wall'); s.chimney(7.0,4.8,10.2,12.8,1.15,mat='wall')
    for (a,b,c,dd) in [(1.8,12.2,-9.2,8.6),(-12.0,1.8,-6.6,6.6),(-19.2,-12.0,-8.0,8.9)]:
        s.band(a,b,c,dd,1.75,2.0,mat='accent',off=0.09)  # limestone water table
        s.band(a,b,c,dd,8.55,9.0,mat='trim',off=0.13)  # dentil cornice

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 11.6m from 2.5-story sections + photo proportion; portico pediment 11.0m.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
