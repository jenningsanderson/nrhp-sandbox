#!/usr/bin/env python3
"""Griffin, Alfred, House (82001637), 641 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from west). 1908 one-story brick cottage, masonry core 25 ft deep x 30 ft wide, frame additions south and east, symmetrical front single double-hung windows either side paneled door with sidelights, segmental arches over brick openings, pyramidal roof moderate pitch, chimney protrudes from apex, triangular ventilator dormers, front porch removed.
MATCH: Point-in-footprint score 90.0, area 209.1 m2, footprint 17.7x13.3 m vs core 7.6x9.1 m plus south/east additions: oversize incl. additions, modelled as core+additions block. Rival 167 m2 at 4.4 m rejected, point-in wins. Identity probable.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -8.0..9.0, v -5.8..7.2 m about anchor, front west. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001637"; NAME="Griffin, Alfred, House"; GERS="a257e438-6e88-456d-84a2-c15119e8b9fb"
ANG=0; EAVE=3.4; TOTAL=6.2
U0=-8.0; U1=9.0; V0=-5.8; V1=7.2; CU=0.5; CV=0.7
WALL=[0.52, 0.28, 0.2, 1]; ROOF=[0.42, 0.38, 0.35, 1]; ACCENT=[0.25, 0.27, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-114.62057435,32.71526037)
FOOTPRINTS=[
 {'gersId': 'a257e438-6e88-456d-84a2-c15119e8b9fb', 'version': 2, 'outline': [[-114.6204757, 32.7153245], [-114.6206624, 32.7153274], [-114.6206645, 32.7152287], [-114.6206563, 32.7152286], [-114.6206568, 32.715209], [-114.620502, 32.7152067], [-114.6205004, 32.7152792], [-114.6204767, 32.7152789], [-114.6204757, 32.7153245]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame, install_panelization
from manual_lib import Builder
# Stage-5 fix: panelize large wall/roof planes (<=2.4 m) so openings/features
# are not hidden/twisted by single-quad painter sorting in renders/viewers.
PANEL=[True,2.4]
if not getattr(Builder,'_nrhp_panelized',False):
    install_panelization(Builder,PANEL); Builder._nrhp_panelized=True
FR=Frame(0,0,ANG,panel=PANEL)
PTS=footprint_from_wkb("010300000001000000090000009dddb5dfb5a75cc087c3d2c08f5b4040d776c9eeb8a75cc0637726d98f5b4040725298f7b8a75cc08ed4319d8c5b40409ba333d5b8a75cc0fa145b9c8c5b404090824cd7b8a75cc00667f0f78b5b40409146054eb6a75cc0a730a5e48b5b4040ea494f47b6a75cc028c1d1448e5b4040859be7e3b5a75cc06a824d428e5b40409dddb5dfb5a75cc087c3d2c08f5b4040",-114.62057435,32.71526037)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((-8.0,4.6),(-8.0,-4.6))  # modelled masonry-core front wall
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 5: documented 25x30 ft masonry core modelled separately from
    # the frame south/east additions (was one broad oversize block)
    s.walls(-8.0,-0.4,-4.6,4.6,0,3.4)  # masonry core, front west
    FR.hip(s.B,-8.0,-0.4,-4.6,4.6,3.4,6.2,inset=4.6,over=0.4)  # pyramidal roof
    s.walls(-0.4,6.5,-3.5,3.5,0,2.9)  # east frame addition
    FR.hip(s.B,-0.4,6.5,-3.5,3.5,2.9,4.0,inset=2.2,over=0.3)
    s.walls(-7.0,1.0,-7.0,-4.6,0,2.8)  # south frame addition
    FR.slab(s.B,-7.15,1.15,-7.15,-4.45,2.8,2.98,mat='roof')
    # Symmetrical front: paneled door + sidelights, segmental-arch windows
    s.win(F,0.5,1.1,0.15,2.65,'door')
    s.win(F,0.415,0.42,0.6,2.5); s.win(F,0.585,0.42,0.6,2.5)  # sidelights
    s.win(F,0.15,0.95,0.85,2.7,'arch'); s.win(F,0.85,0.95,0.85,2.7,'arch')
    for t in (0.28,0.72):
        s.win(((-8.0,4.6),(-0.4,4.6)),t,0.95,0.85,2.7,'arch')  # core north wall
    s.win(((6.5,-3.5),(6.5,3.5)),0.5,0.95,0.15,2.6,'door')  # east addition
    s.win(((6.5,-3.5),(-0.4,-3.5)),0.5,0.95,0.85,2.55)
    s.win(((1.0,-7.0),(-7.0,-7.0)),0.35,0.95,0.85,2.5); s.win(((1.0,-7.0),(-7.0,-7.0)),0.7,0.95,0.85,2.5)
    s.chimney(-4.2,0.0,5.7,7.05,0.65)  # documented chimney from roof apex
    # Triangular ventilator dormers on core roof planes
    for seg in (((-7.2,-1.1),(-7.2,1.1)),((-5.3,3.9),(-3.1,3.9)),((-3.1,-3.9),(-5.3,-3.9))):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,1.25,[(-.5,3.95),(.5,3.95),(0,4.95)],'trim',0.12)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.95,[(-.5,4.05),(.5,4.05),(0,4.8)],'accent',0.16)
    s.band(-8.0,-0.4,-4.6,4.6,3.18,3.4,mat='trim',off=0.06)
    s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One story + pyramidal roof/chimney apex from sheet/photo; Overture height 4.1 m below ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
