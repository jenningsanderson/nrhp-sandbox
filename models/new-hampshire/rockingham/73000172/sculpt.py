#!/usr/bin/env python3
"""Portsmouth Public Library (73000172), 8 Islington St., Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed for Library/Academy; Benedict House (73000168, 30 Middle St) Text read, Photos NOT digitized. Academy: 2-story brick, granite foundation, rectangular + narrow rear ell, 7-bay Islington front, marble stringcourse, central 3-bay pavilion projecting 4in with low pediment + small arched tympanum window, arched north/east doorways flat entablatures engaged Ionic columns, low-pitched hip roof, 2 chimneys north elevation, 2 ridge skylights, marble lintels/sills. Benedict (connected 1954, west/south part of same merged footprint): 3-story Flemish-bond brick, low hip, 2 chimneys north/rear, 5-bay facade, arched door sidelights elliptical fanlight, semicircular Ionic portico, Palladian window above in arched recess, wooden cornice, large brick west wing added pre-1850/1860s-70s. Model = whole merged complex, Academy host ref.
MATCH confident shared/merged: point-in-footprint score90 dist0 area721.9m2 for BOTH 73000172 and 73000168 (joined complex); sculpted once here, 73000168 reported shared. Identity of sub-blocks by facade width/orientation: Academy 19.9m 7-bay north front, Benedict 12.6m 5-bay south front.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 26.3deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="73000172"; NAME="Portsmouth Public Library"; GERS="14e36d4b-c9f6-4ee4-9da6-e451be03e480"
ANG=26.3; EAVE=7.4; TOTAL=11.2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.62, 0.58, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-70.76083949166666,43.07538734166667)
FOOTPRINTS=[
 {'gersId': '14e36d4b-c9f6-4ee4-9da6-e451be03e480', 'version': 2, 'outline': [[-70.7608151, 43.0755897], [-70.7610337, 43.0755103], [-70.7609497, 43.0753868], [-70.7610059, 43.0753663], [-70.7608695, 43.0751658], [-70.7607683, 43.0752026], [-70.7608085, 43.0752616], [-70.7606692, 43.0753122], [-70.7607672, 43.0754562], [-70.7608109, 43.0754404], [-70.760827, 43.0754639], [-70.7607489, 43.0754923], [-70.7608151, 43.0755897]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006433d131b1b051c00db55cecac894540d929b1c6b4b051c06d814e52aa894540aad95e66b3b051c069465046a689454009241752b4b051c03adc589aa589454087c1fc15b2b051c08b636e089f8945405815866db0b051c07ec9213da089454034812216b1b051c083520f2ca2894540c444decdaeb051c0b2fe85d4a3894540a6f7e868b0b051c0e5a37b8ca88945402e7c3320b1b051c00966f107a88945407cbaba63b1b051c0aa4313cda8894540f37d271cb0b051c0c7cc4fbba98945406433d131b1b051c00db55cecac894540",-70.76083949166666,43.07538734166667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.1,11.7,7.1,19.2,0,7.4)  # Academy/Library main
    s.roof_hip(-8.1,11.7,7.1,19.2,7.4,9.6,3.6,over=0.35)
    s.walls(-3.9,8.7,-13.6,3.9,0,9.6)  # Benedict main (shared ref 73000168)
    s.roof_hip(-3.9,8.7,-13.6,3.9,9.6,11.2,3.4,over=0.35)
    s.walls(-13.1,-3.9,-20.9,3.9,0,7.0)  # Benedict west wing
    s.roof_hip(-13.1,-3.9,-20.9,3.9,7.0,8.6,2.6,over=0.3)
    s.walls(4.7,8.7,3.9,7.1,0,6.2)  # connector/addition
    s.roof_shed_v(4.7,8.7,3.9,7.1,6.2,6.7,over=0.2)
    F=((-8.1,19.2),(11.7,19.2)); E=((11.7,7.1),(11.7,19.2)); BF=((8.7,-13.6),(-3.9,-13.6))
    for i,t in enumerate((0.09,0.23,0.37,0.63,0.77,0.91)):
        s.win(F,t,1.0,1.1,3.4); s.win(F,t,1.0,4.6,6.7)
    s.win(F,0.5,1.5,0.4,3.7,'arch'); s.win(F,0.5,1.0,4.6,6.7)
    for t in (0.25,0.55,0.85):
        s.win(E,t,1.0,1.1,3.4); s.win(E,t,1.0,4.6,6.7)
    for t in (0.14,0.32,0.68,0.86):
        s.win(BF,t,1.0,1.1,3.5); s.win(BF,t,1.0,4.5,6.8); s.win(BF,t,0.95,7.6,9.2)
    s.win(BF,0.5,1.5,0.4,3.8,'arch'); s.win(BF,0.5,1.7,4.4,7.0,'arch')
    s.band(-8.1,11.7,7.1,19.2,0,0.7,mat='accent',off=0.06)
    s.band(-8.1,11.7,7.1,19.2,3.95,4.2,mat='trim',off=0.08)
    s.band(-8.1,11.7,7.1,19.2,7.0,7.4,mat='trim',off=0.1)
    s.box(-1.2,4.8,19.2,19.42,7.4,7.62,mat='trim')  # central pediment base
    s.pyramid(1.8,19.3,3.0,0.2,7.62,8.28,mat='wall')  # LOW triangular tympanum on 3-bay pavilion (stage-5)
    s.win(((-1.2,19.46),(4.8,19.46)),0.5,0.55,7.7,8.12,'arch')  # small arched tympanum window
    s.chimney(-4.5,17.6,7.8,10.6,w=1.0,mat='wall'); s.chimney(7.5,17.6,7.8,10.6,w=1.0,mat='wall')  # brick
    s.box(-1.0,2.4,12.2,14.0,9.35,9.75,mat='trim'); s.box(4.2,7.6,12.2,14.0,9.35,9.75,mat='trim')  # skylights
    s.band(-3.9,8.7,-13.6,3.9,9.15,9.6,mat='trim',off=0.1)
    s.chimney(-1.5,2.6,9.8,12.0,w=1.0,mat='wall'); s.chimney(6.0,2.6,9.8,12.0,w=1.0,mat='wall')  # brick
    # stage-5: fenestrate Benedict west wing (was blank 24.8m block) + other blank faces
    WF=((-13.1,-20.9),(-13.1,3.9))
    for t in (0.1,0.28,0.46,0.64,0.82,0.95): s.win(WF,t,0.95,1.1,3.1); s.win(WF,t,0.95,3.9,6.2)
    for t in (0.3,0.7):
        s.win(((-13.1,-20.9),(-3.9,-20.9)),t,0.95,1.1,3.1); s.win(((-13.1,-20.9),(-3.9,-20.9)),t,0.95,3.9,6.2)
        s.win(((-3.9,3.9),(-13.1,3.9)),t,0.95,1.1,3.1); s.win(((-3.9,3.9),(-13.1,3.9)),t,0.95,3.9,6.2)
    for t in (0.25,0.5,0.75):  # Benedict east face, three stories
        s.win(((8.7,-13.6),(8.7,3.9)),t,0.95,1.1,3.5); s.win(((8.7,-13.6),(8.7,3.9)),t,0.95,4.5,6.8); s.win(((8.7,-13.6),(8.7,3.9)),t,0.9,7.6,9.2)
    s.win(((-8.1,7.1),(-3.9,7.1)),0.5,0.95,1.1,3.4); s.win(((-8.1,7.1),(-3.9,7.1)),0.5,0.95,4.6,6.7)  # Academy rear exposed part
    s.win(((8.7,3.9),(8.7,7.1)),0.5,0.9,1.1,3.2); s.win(((8.7,3.9),(8.7,7.1)),0.5,0.9,3.9,5.8)  # connector east
    # Benedict Palladian sidelights + fuller portico
    s.win(BF,0.415,0.55,4.5,6.5,'arch'); s.win(BF,0.585,0.55,4.5,6.5,'arch')
    s.column(1.45,-15.05,0.4,3.55,0.11); s.column(3.35,-15.05,0.4,3.55,0.11)
    s.cyl(2.4,-14.15,1.55,3.55,3.85,mat='trim',seg=14)  # semicircular portico roof disc approx
    s.column(1.05,-14.75,0.4,3.55,0.11); s.column(3.75,-14.75,0.4,3.55,0.11)
    s.steps(F,0.5,w=2.2,top=0.4,n=2); s.steps(BF,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Academy eave 7.4/total 9.6m, Benedict eave 9.6/total 11.2m (model max) from story counts + photo proportion; Overture height 7.41m corroborates Academy eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
