#!/usr/bin/env python3
"""Reuben Lamprey Homestead (82000624), 416 Winnacunnet Rd., Hampton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Center-chimney five-bay 2.5-story clapboard colonial house, south facade 6/6 sash, centre eight-panel door sidelights/transom/entablature, east/west gable ends two windows/floor + attic pair, west one-story columned porch (1920s), 1925 two-story north ell connecting shingled one-story wood shed/garage, asphalt roofs; barn 50x90ft rear/east is separate. Photo 1 + caption viewed (south facade, barn right/rear).
MATCH: assumptive (nearest; barn rejected). Chosen 7ab00116 v4 score33.2 dist6.8m area248.6: south main block + north ell/shed strip matches description - assumptive flagged. REJECTED c2660932 226.6m2 dist16.3 east rectangle = barn (rear/east, NE-SW axis), wrong building for house model. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -7.3deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000624"; NAME="Reuben Lamprey Homestead"; GERS="7ab00116-983c-4dbc-a584-ae79517f42f2"
ANG=-7.3; EAVE=6.1; TOTAL=9.2
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.45, 0.32, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-70.81230647,42.93099532)
FOOTPRINTS=[
 {'gersId': '7ab00116-983c-4dbc-a584-ae79517f42f2', 'version': 4, 'outline': [[-70.8123702, 42.9309471], [-70.8124019, 42.9309501], [-70.8124105, 42.9309009], [-70.8122338, 42.9308842], [-70.8122176, 42.9309759], [-70.8122941, 42.9309832], [-70.8122873, 42.9310218], [-70.8122662, 42.9310198], [-70.8122467, 42.9311309], [-70.8123364, 42.9311393], [-70.8123702, 42.9309471]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000ae4f94dffdb351c02c674a462977454054ed8964feb351c09dda745f29774540541b9c88feb351c092a8bcc2277745402ced79a3fbb351c07baea53627774540144f875ffbb351c09deee1372a774540f68e64a0fcb351c00e901e752a774540311ddf83fcb351c0796eebb82b7745405b295f2bfcb351c0d87624a82b7745402c3295d9fbb351c0c4e51d4c2f7745406dd6cf51fdb351c09ac294922f774540ae4f94dffdb351c02c674a4629774540",-70.81230647,42.93099532)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.1,7.5,-11.4,-1.2,0,6.1)  # main house, south facade -v
    s.roof_gable(-7.1,7.5,-11.4,-1.2,6.1,9.2,axis='u',over=0.35)
    s.walls(-4.4,1.2,-1.2,6.0,0,5.8)  # 1925 two-story north ell
    s.roof_gable(-4.4,1.2,-1.2,6.0,5.8,8.2,axis='v',over=0.3)
    s.walls(-4.4,2.9,6.0,15.5,0,3.4)  # wood shed / garage
    s.roof_gable(-4.4,2.9,6.0,15.5,3.4,5.6,axis='v',over=0.3)

    F=((-7.1,-11.4),(7.5,-11.4))
    for u in (-5.4,-2.9,3.2,5.7):
        s.win(F,(u+7.1)/14.6,0.95,1.05,3.25); s.win(F,(u+7.1)/14.6,0.95,3.95,5.95)
    s.win(F,(0.2+7.1)/14.6,1.5,0.15,3.15,'door'); s.win(F,(0.2+7.1)/14.6,0.95,3.95,5.95)
    for v in (-8.8,-4.2):
        s.win(((7.5,-11.4),(7.5,-1.2)),(v+11.4)/10.2,0.9,1.1,3.3); s.win(((7.5,-11.4),(7.5,-1.2)),(v+11.4)/10.2,0.9,4.0,5.9)
        s.win(((-7.1,-1.2),(-7.1,-11.4)),(-1.2-v)/10.2,0.9,1.1,3.3); s.win(((-7.1,-1.2),(-7.1,-11.4)),(-1.2-v)/10.2,0.9,4.0,5.9)
    s.win(((7.5,-11.4),(7.5,-1.2)),0.42,0.75,6.7,8.1); s.win(((7.5,-11.4),(7.5,-1.2)),0.62,0.75,6.7,8.1)  # attic pair east
    for v in (1.2,4.2): s.win(((1.2,-1.2),(1.2,6.0)),(v+1.2)/7.2,0.9,1.1,3.2); s.win(((1.2,-1.2),(1.2,6.0)),(v+1.2)/7.2,0.9,3.9,5.6)
    s.win(((2.9,6.0),(2.9,15.5)),0.5,3.4,0.1,2.7,'door')  # garage door in shed

    s.chimney(0.2,-6.3,7.6,10.6,w=1.25,mat='accent')  # centre chimney
    s.box(-8.35,-7.1,-10.2,-3.2,0.25,0.5,mat='trim')  # west porch deck
    for v in (-9.9,-6.7,-3.5): s.column(-8.15,v,0.5,3.25,r=0.1)
    s.roof_shed_u(-8.35,-7.1,-10.2,-3.2,3.15,3.6,over=0.15)
    s.band(-7.1,7.5,-11.4,-1.2,5.75,6.1,mat='trim',off=0.09)
    s.box(-0.85,1.25,-11.72,-11.38,3.2,3.62,mat='trim')  # door entablature
    s.steps(F,(0.2+7.1)/14.6,w=1.9,top=0.35,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 9.2m 2.5 stories from photo; Overture height 5.41m below eave, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
