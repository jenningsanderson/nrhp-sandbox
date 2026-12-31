#!/usr/bin/env python3
"""Chapel of the Holy Cross (05000971), 45 Chapel Ln., Holderness.
Evidence: 1884 Gothic brick chapel, granite foundation, slate roofs: tall 1-story 7-bay main block E-W, east gable large stained-glass window, west gable two tall lancets + buttress + ridge chimney, buttresses N/S, lancet then double trefoil windows, wooden west entrance porch with Celtic cross, brick east entrance wing, 3-story square tower S with paired lancets, narrow 2nd-story lancets, triple louvered belfry, broach spire with cross, hip-roof organ wing N. Photo 1 (S side, tower right) viewed.
MATCH: Confident: a1d8e807 score 80.8, 9.2 m, 350.2 m2, OSM name 'Chapel of the Holy Cross' exact; rejected Webster Dormitory candidate by name. South porch/entrance/tower merged into one south projection in outline; modelled within it.
Anchor = footprint ring vertex-mean (-71.67517293750001, 43.7586361), never NRHP point [-71.67485701799995, 43.758675667000034].
Frame: u at -5 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000971"; NAME="Chapel of the Holy Cross"; GERS="a1d8e807-583d-41c7-bddb-e12e69d1f570"
ANG=-5; EAVE=6.8; TOTAL=17.5
WALL=[0.48, 0.26, 0.2, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.18, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-71.67517293750001, 43.7586361)
FOOTPRINTS=[
 {'gersId': 'a1d8e807-583d-41c7-bddb-e12e69d1f570', 'version': 2, 'outline': [[-71.6749788, 43.7586206], [-71.6749678, 43.7587036], [-71.6753222, 43.7587282], [-71.6753333, 43.7586448], [-71.6752545, 43.7586393], [-71.6752644, 43.7585652], [-71.6751362, 43.7585563], [-71.6751263, 43.7586308], [-71.6749788, 43.7586206]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000093df47da32eb51c03489d57a1ae1454099b624ac32eb51c0c1ad16331de14540d1d09a7a38eb51c0c7c672011ee14540965929a938eb51c0e6a3d6451be14540847ea65e37eb51c0ec7ab3171be14540cc892c8837eb51c01df11aaa18e1454020d6766e35eb51c05f56725f18e14540d9caf04435eb51c081de65d01ae1454093df47da32eb51c03489d57a1ae14540",-71.67517293750001,43.7586361)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-12.9,15.8,-0.2,9.1,0,6.8)  # main block, east +u
    s.roof_gable(-12.9,15.8,-0.2,9.1,6.8,10.8,axis='u',over=0.35)
    s.walls(-6.6,-2.6,-8.4,-0.2,0,3.9,mat='accent')  # wooden west entrance porch (in merged S projection)
    s.roof_gable(-6.6,-2.6,-8.4,-0.2,3.9,5.8,axis='v',over=0.25)
    s.walls(-2.6,3.8,-8.5,-0.2,0,12.0)  # entrance wing + square tower
    s.pyramid(0.6,-4.35,3.4,4.3,12.0,14.2)  # broach transition
    s.cone(0.6,-4.35,2.5,13.6,17.2,seg=8)  # octagonal spire
    s.box(0.5,0.7,-4.45,-4.25,17.2,17.9,mat='accent'); s.box(0.25,0.95,-4.45,-4.25,17.55,17.7,mat='accent')
    s.walls(6.0,11.0,5.5,9.1,0,4.2)  # organ wing, N side inside outline
    s.roof_hip(6.0,11.0,5.5,9.1,4.2,6.0,1.6,over=0.25)
    s.chimney(-12.7,4.45,8.5,11.4,w=0.9)

    S=((-12.9,-0.2),(15.8,-0.2)); N=((15.8,9.1),(-12.9,9.1)); E=((15.8,-0.2),(15.8,9.1)); W=((-12.9,9.1),(-12.9,-0.2))
    for u in (-10.5,-8.0,6.5,10.0,13.5): s.win(S,(u+12.9)/28.7,1.25,2.0,5.6,'gothic')
    for u in (-10.5,-7.0,-3.5,1.5,5.0,13.5): s.win(N,(15.8-u)/28.7,1.25,2.0,5.6,'gothic')
    s.win(E,0.5,3.4,2.8,7.6,'gothic')  # great east window
    for t in (0.28,0.72): s.win(W,t,1.5,1.8,6.0,'gothic')
    s.win(((-6.6,-8.4),(-2.6,-8.4)),0.5,1.7,0.2,3.1,'gothic')  # porch double doors
    for seg in (((-2.6,-8.5),(3.8,-8.5)),((3.8,-8.5),(3.8,-0.2)),((-2.6,-0.2),(-2.6,-8.5))):
        for t in (0.35,0.65): s.win(seg,t,0.95,1.4,4.4,'gothic')  # tower paired lancets
        s.win(seg,0.5,0.55,5.6,8.2,'gothic')  # narrow 2nd-story lancet
        for t in (0.28,0.5,0.72): s.win(seg,t,0.85,9.2,11.4,'gothic')  # belfry louvers

    s.band(-12.9,15.8,-0.2,9.1,0,0.9,mat='trim',off=0.08)  # granite foundation
    s.band(-2.6,3.8,-8.5,-0.2,4.7,5.0,mat='trim',off=0.09); s.band(-2.6,3.8,-8.5,-0.2,8.6,8.9,mat='trim',off=0.09)
    s.band(-2.6,3.8,-8.5,-0.2,11.6,12.0,mat='trim',off=0.12)
    for u in (-12.4,-4.5,5.5,15.2): s.box(u-0.45,u+0.45,-1.05,-0.2,0,5.2)  # S buttresses
    for u in (-12.4,-1.0,8.0,15.2): s.box(u-0.45,u+0.45,9.1,9.95,0,5.2)  # N buttresses
    s.box(-13.75,-12.9,4.0,4.9,0,5.6)  # west gable buttress
    s.box(-4.75,-4.55,-8.55,-8.35,5.8,6.7,mat='accent'); s.box(-4.95,-4.35,-8.55,-8.35,6.35,6.5,mat='accent')  # Celtic cross
    s.steps(((-6.6,-8.4),(-2.6,-8.4)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 17.5m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
