#!/usr/bin/env python3
"""Hazel Glen (W of Port Penn on DE 420, Port Penn).
Evidence: Nomination Sec.7: 'The three-story structure has a five-bay facade. It is basically L-shaped in plan with a brick wing to the rear. There is a frame, enclosed porch attached to the east wall of the wing... The low hipped roof appears to be flat. It was originally surmounted by a cupola which became structurally unsound and was removed in the 1930's. The projecting eaves carry a simple box cornice... fenestration is very symmetrical... stone sills and lintels... two-over-two sash on the main block... front entry porch is three bays wide and one-story... flat roof supported by fluted Ionic columns.' Photos 1-3 viewed (north facade, northeast, south).
MATCH: Top candidate accepted: score 37.7, dist 2.3 m, area 266.0 m2, no name; nearest by far (next 136 m). Rectangular footprint merges main block, rear wing and enclosed porches into one 18.3x14.7 m rectangle; internal split inferred from text/photos.
Form: Three-story five-bay brick main block with low hip roof and box cornice, rear brick wing, three-story frame enclosed porch on east side, one-story three-bay Ionic-column entry porch on north facade, paired chimneys on east/west walls.
Uncertainties: Main/wing/porch split within merged rectangle inferred; rear porch arrangement from Photo 3 only; shutters removed per text, not modelled.
Frame u at 15 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000904"; NAME="Hazel Glen"; GERS="7bdeed32-827d-436a-ba7e-f7bec01c082c"
ANG=15; EAVE=10.5; TOTAL=11.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.14, 0.18, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.61537775, 39.514452)
FOOTPRINTS=[
 {'gersId': '7bdeed32-827d-436a-ba7e-f7bec01c082c', 'version': 2, 'outline': [[-75.615254, 39.514409], [-75.615299, 39.514537], [-75.615501, 39.514495], [-75.615457, 39.514367], [-75.615254, 39.514409]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ec2e505260e752c050e27327d8c14340bc900e0f61e752c07dca3159dcc14340f0694e5e64e752c04e7adff8dac1434009c6c1a563e752c0219221c7d6c14340ec2e505260e752c050e27327d8c14340",-75.61537775,39.514452)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.3,9.3,-7.5,7.5,0,0.4,mat='trim')
    s.walls(-9.1,2.5,-1.5,7.3,0,10.5)  # main block, five-bay north facade at v=7.3
    s.roof_hip(-9.1,2.5,-1.5,7.3,10.5,11.6,3.2,over=0.55)  # low hip, projecting eaves
    s.walls(2.5,9.1,-7.3,1.5,0,9.6)  # rear brick wing (L plan)
    s.roof_hip(2.5,9.1,-7.3,1.5,9.6,10.5,2.6,over=0.45)
    s.walls(2.5,9.1,1.5,7.3,0,9.0,mat='roof')  # frame enclosed east porch, dark siding (Photo 2)
    s.box(2.5,9.1,1.5,7.3,9.0,9.35,mat='roof')
    s.walls(-9.1,2.5,-7.3,-1.5,0,6.2,mat='roof')  # rear enclosed porch, dark siding
    s.box(-9.1,2.5,-7.3,-1.5,6.2,6.5,mat='roof')

def openings(s):
    # Symmetrical five-bay north facade (Photo 1): bays centred on main
    # block centre u=-3.3, spacing 2.32 m; centred door on ground floor.
    bays=(-7.94,-5.62,-3.3,-0.98,1.34)
    for z in (4.4,7.8):
        for u in bays: s.win(((-9.1,7.3),(2.5,7.3)),(u+9.1)/11.6,1.15,z,z+2.0)
    for u in (bays[0],bays[1],bays[3],bays[4]):
        s.win(((-9.1,7.3),(2.5,7.3)),(u+9.1)/11.6,1.15,1.0,3.0)
    s.win(((-9.1,7.3),(2.5,7.3)),0.5,1.7,0.15,3.1,"door")  # centred double door + transom
    for z in (1.0,4.4,7.8):
        for v in (-5.5,-2.5,0.5): s.win(((9.1,-7.3),(9.1,1.5)),(v+7.3)/8.8,1.1,z,z+1.9)
        for u in (3.8,5.8,7.8): s.win(((2.5,7.3),(9.1,7.3)),(u-2.5)/6.6,1.5,z,z+2.0)  # triple porch windows
    for u in (-7,-4,-1,1.5): s.win(((2.5,-7.3),(-9.1,-7.3)),(2.5-u)/11.6,1.3,1.2,3.4)

def refine(s):
    s.band(-9.1,2.5,-1.5,7.3,10.05,10.5,mat='trim',off=0.22)  # box cornice
    s.band(2.5,9.1,1.5,7.3,8.65,9.0,mat='trim',off=0.15)
    # three-bay Ionic entry porch centred on door/facade centre u=-3.3,
    # spanning the middle three bays, four columns (Photo 1)
    s.box(-7.0,0.4,7.3,9.6,3.55,3.95,mat='trim')
    for u in (-6.78,-4.46,-2.14,0.18): s.column(u,9.25,0.4,3.55,0.17)
    s.steps(((-9.1,7.3),(2.5,7.3)),0.5,w=2.4,top=0.4,n=2)
    s.chimney(2.5,4.5,0,12.3,w=1.1)  # partially exterior east chimney
    s.chimney(-9.1,3.0,0,11.9,w=1.0)  # west chimney

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three-story brick main block eave 10.5 m, low hipped roof to 11.6 m (Photos 1-3; cupola removed 1930s, not modelled; Overture height 5.5 m is too low for 3 stories).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
