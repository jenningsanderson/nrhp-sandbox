#!/usr/bin/env python3
"""Kent County Courthouse (70000013), East Greenwich, Kent County, RI.
Evidence: 1804-06 timber-framed clapboard courthouse, two principal storeys above stone basement ground storey, decked hipped roof with dormers, seven-bay front, pediment over three central bays, principal entrance first-storey centre (Section 7).
Evidence: Corner quoins + quoins marking central pavilion, belt course between floors, 12/12 sash keystoned lintels, Tuscan entrance porch, modillioned cornices.
Evidence: Oblong one-storey clock tower on balustraded roof deck, cupola concave pyramidal roof, tall weathervane, quoins, rusticated clock surround; one-storey rear addition. Photo: white walls, dark basement, dormers flanking pediment.
Match: SPLIT FOOTPRINT same building: af6a2b18 score 39.0 dist 1.0m (south part, floors 3) + 2d441745 score 38.7 dist 1.3m (north part incl rear addition west) together give 23.3m seven-bay east front x 17.5m depth matching photo; neither alone fits. Rejected eb48b647 north neighbour and East Greenwich Meeting House 73529457 east across Main St. Flagged split/merged, anchor vertex-mean of both rings.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="70000013"; NAME="Kent County Courthouse"; GERS="af6a2b18-597a-4959-9dd1-d35b70d58e7f"
ANG=0; EAVE=11.2; TOTAL=19.5
WALL=[0.93, 0.91, 0.86]; ROOF=[0.34, 0.32, 0.3]; ACCENT=[0.3, 0.27, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.45021924, 41.66083043)
FOOTPRINTS=[
 {'gersId': 'af6a2b18-597a-4959-9dd1-d35b70d58e7f', 'version': 2, 'outline': [[-71.4500899, 41.6608492], [-71.4502978, 41.6608437], [-71.4502926, 41.660734], [-71.4502144, 41.6607361], [-71.4502155, 41.6607604], [-71.4500859, 41.6607639], [-71.4500899, 41.6608492]]},
 {'gersId': '2d441745-ee26-4f9d-98fa-a525130ccf72', 'version': 1, 'outline': [[-71.4500846, 41.6609441], [-71.4504159, 41.6609382], [-71.4504135, 41.6608644], [-71.4500823, 41.6608703], [-71.4500846, 41.6609441]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a230de45cedc51c03ccbe2b496d444407d1dddadd1dc51c042a2bf8696d444405fa80d98d1dc51c079ad84ee92d444400c0c0f50d0dc51c0af64220093d44440bf29ac54d0dc51c0f63efacb93d4444002391735cedc51c04f7056e993d44440a230de45cedc51c03ccbe2b496d44440",-71.45021924,41.66083043)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u east, east front u=11.2, 7 bays along v; rear addition NW)
    s.walls(-6.3,11.2,-10.6,12.5,0,11.2); s.roof_hip(-6.3,11.2,-10.6,12.5,11.2,13.6,4.2)
    s.walls(-16.3,-6.3,3.9,12.1,0,4.2); s.roof_hip(-16.3,-6.3,3.9,12.1,4.2,5.8,2.2)
    s.box(-2.5,7.5,-5.5,7.5,13.35,13.65,mat="roof")
    # stage-2 identity/openings: 7-bay east front
    for v in (-9.0,-5.9,-2.8,3.4,6.5,9.6):
        s.win(((11.2,-10.6),(11.2,12.5)),(v+10.6)/23.1,1.35,4.3,7.3); s.win(((11.2,-10.6),(11.2,12.5)),(v+10.6)/23.1,1.35,8.1,10.7)
    s.win(((11.2,-10.6),(11.2,12.5)),(0.3+10.6)/23.1,1.35,8.1,10.7)
    s.win(((11.2,-10.6),(11.2,12.5)),(0.3+10.6)/23.1,1.8,3.6,6.9,"door")
    for v in (-7.5,0.3,8.0): s.win(((11.2,-10.6),(11.2,12.5)),(v+10.6)/23.1,1.1,0.8,2.9)
    for u in (-3.5,1.5,6.5):
        s.win(((-6.3,-10.6),(11.2,-10.6)),(u+6.3)/17.5,1.25,4.3,7.3); s.win(((-6.3,-10.6),(11.2,-10.6)),(u+6.3)/17.5,1.25,8.1,10.7)
        s.win(((-6.3,12.5),(11.2,12.5)),(u+6.3)/17.5,1.25,4.3,7.3); s.win(((-6.3,12.5),(11.2,12.5)),(u+6.3)/17.5,1.25,8.1,10.7)
    for u in (-13.5,-10.5): s.win(((-16.3,12.1),(-6.3,12.1)),(u+16.3)/10,1.05,1.2,3.4)
    # central pediment + Tuscan porch
    s.roof_gable(8.6,11.45,-4.6,5.2,11.2,13.3,axis="u",over=0.18)
    for v in (-1.7,2.3): s.column(12.35,v,3.5,7.15,r=0.17)
    s.box(11.1,12.65,-2.2,2.8,7.15,7.55,mat="trim"); s.steps(((11.2,-10.6),(11.2,12.5)),(0.3+10.6)/23.1,w=2.6,top=3.5,n=7)
    for v in (-7.6,8.6): s.dormer(9.6,v,"E",11.35,w=1.25,h=1.7,depth=1.7)
    # clock tower + cupola on deck
    s.box(-0.6,5.6,-2.6,3.6,13.6,16.3,mat="wall"); s.box(-0.95,5.95,-2.95,3.95,16.3,16.65,mat="trim")
    s.win(((5.6,-2.6),(5.6,3.6)),0.5,1.7,14.35,15.95,"disc")
    s.win(((-0.6,-2.6),(5.6,-2.6)),0.5,1.0,14.2,15.9,"arch"); s.win(((-0.6,3.6),(5.6,3.6)),0.5,1.0,14.2,15.9,"arch")
    s.box(0.7,4.3,-1.5,2.5,16.65,18.15,mat="wall"); s.win(((4.3,-1.5),(4.3,2.5)),0.5,0.95,16.95,17.9,"arch")
    s.cone(2.5,0.5,2.15,18.15,18.85,seg=8); s.cone(2.5,0.5,1.25,18.75,19.5,seg=8)
    s.box(2.42,2.58,0.42,0.58,19.4,20.4,mat="accent")
    for a,b in [((-2.4,-5.4),(7.4,-5.4)),((-2.4,7.4),(7.4,7.4)),((-2.4,-5.4),(-2.4,7.4)),((7.4,-5.4),(7.4,7.4))]:
        s.rail((a,b),13.65,14.35,n=13)
    # stage-3 materials/refinement
    s.band(-6.3,11.2,-10.6,12.5,0,3.5,mat="accent",off=0.09)
    s.band(-6.3,11.2,-10.6,12.5,7.55,7.85,mat="trim",off=0.1); s.band(-6.3,11.2,-10.6,12.5,10.85,11.2,mat="trim",off=0.13)
    for v in (-10.6,-4.6,5.2,12.5): s.box(11.02,11.38,v-0.2,v+0.2,3.5,10.85,mat="trim")
    s.brackets(((11.35,-10.4),(11.35,12.3)),10.85,n=23)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.2m/deck 13.6m/clock tower+cupola 19.5m from 2 storeys over stone basement ground storey + tower in photo; Overture height 5.34m rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
