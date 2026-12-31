#!/usr/bin/env python3
"""John Foley House, 511 N. Locust St. New Hampton (79000889).
Nomination Section 7 read: c.1875 Italianate, brick all-stretcher bond on rock-faced limestone foundation; main block two stories rectangular with two-story polygonal bay of unusual depth on south side; two-story rear (east) block slightly lower, one-story kitchen behind; wooden porch wraps west (front) and south, broken by bay, chamfered posts/bracketed cornice, enclosed vestibule before front door (left of front facade); 2/2 sash segmental arches with wooden keystone hoods; plate-glass bay window with leaded transom; cornice with gigantic enriched bedmold, low hipped roof to central deck; three chimneys survive. Photos viewed. Match: candidate 1b252152 point-in-footprint 280 m2. footprintProblem: outline is a simplified rectangle merging main/rear/kitchen/porch and omitting the polygonal bay; bay and porch modelled from Section 7 projecting beyond the rectangle.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1b252152-1774-400b-ba03-004021681f13', 'version': 4, 'outline': [[-92.3135705, 43.0646092], [-92.3138273, 43.0646045], [-92.3138232, 43.064484], [-92.3135664, 43.0644887], [-92.3135705, 43.0646092]]},
]
import math, sys
from pathlib import Path
REF="79000889"; NAME="John Foley House"; GERS="1b252152-1774-400b-ba03-004021681f13"
ANG=0; EAVE=8.6; TOTAL=10.6
WALL=[0.40, 0.19, 0.13, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.6, 0.7, 0.75, 1]; TEXTURE="brick"  # dark/red brick or clay tile; wall factor written stage 5
ANCHOR=(-92.31369685, 43.0645466)
WKB="01030000000100000005000000629f008a111457c0a782401d45884540e38519bf151457c05456d3f544884540782ee7ad151457c0c18eff0241884540f747ce78111457c014bb6c2a41884540629f008a111457c0a782401d45884540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)

    s.walls(-10.5,2.5,-6.7,6.7,0,EAVE); s.roof_hip(-10.5,2.5,-6.7,6.7,EAVE,TOTAL-0.45,4.6,over=0.55)
    s.box(-7.2,-0.8,-3.2,3.2,TOTAL-0.45,TOTAL,mat="roof")    # central roof deck
    s.walls(2.5,7.5,-5.8,5.8,0,7.8,sides="NES"); s.roof_hip(2.5,7.5,-5.8,5.8,7.8,9.4,2.4,over=0.45)
    s.walls(7.5,10.6,-4.5,4.5,0,3.6,sides="NES"); s.roof_hip(7.5,10.6,-4.5,4.5,3.6,4.9,1.6,over=0.35)
    bay=[(-5.2,-6.7),(-4.4,-8.9),(-1.6,-9.6),(1.2,-8.9),(2.0,-6.7)]
    s.prism(bay,0,8.2,mat="wall"); s.roof_hip(-5.2,2.0,-9.6,-6.7,8.2,9.3,1.5,over=0.3)

    W=((-10.5,6.7),(-10.5,-6.7)); N=((-10.5,6.7),(2.5,6.7)); S=((-10.5,-6.7),(-5.2,-6.7)); E=((10.6,-4.5),(10.6,4.5))
    s.win(W,0.78,1.4,0.3,3.2,kind="door")
    for seg,ts in [(W,[0.18,0.45]),(N,[0.2,0.5,0.8]),(S,[0.5]),(E,[0.3,0.7])]:
        for t in ts: s.win(seg,t,1.3,1.2,3.8,kind="arch"); s.win(seg,t,1.3,5.2,7.8,kind="arch")
    s.win(W,0.78,1.3,5.2,7.8,kind="arch")
    s.win(((-4.4,-8.9),(-1.6,-9.6)),0.5,1.8,1.0,3.9); s.win(((-1.6,-9.6),(1.2,-8.9)),0.5,1.8,1.0,3.9)
    s.win(((-4.4,-8.9),(-1.6,-9.6)),0.5,1.3,5.2,7.8,kind="arch"); s.win(((-1.6,-9.6),(1.2,-8.9)),0.5,1.3,5.2,7.8,kind="arch")

    s.box(-12.4,-10.5,-6.9,6.9,0,0.35,mat="trim"); s.box(-10.5,-5.2,-8.6,-6.7,0,0.35,mat="trim")  # porch decks (wrap W+S, broken by bay)
    s.box(-12.4,-10.5,-6.9,6.9,3.5,3.85,mat="roof"); s.box(-10.5,-5.2,-8.6,-6.7,3.5,3.85,mat="roof")  # porch roofs
    s.box(-12.45,-12.25,-6.9,6.9,3.15,3.55,mat="trim"); s.box(-10.5,-5.2,-8.65,-8.45,3.15,3.55,mat="trim")  # bracketed porch cornice/frieze
    for v in [-6.2,-3.1,0,3.1,6.2]: s.column(-12.15,v,0.35,3.5,r=0.17)  # chamfered porch posts (stylised)
    for u in [-10.0,-7.8,-5.6]: s.column(u,-8.35,0.35,3.5,r=0.17)
    s.brackets(((-12.3,6.7),(-12.3,-6.7)),3.5,n=12); s.brackets(((-10.5,-8.5),(-5.2,-8.5)),3.5,n=6)
    s.box(-12.25,-10.5,-5.0,-2.5,0,3.5,mat="wall")           # enclosed vestibule before front door
    s.win(((-12.25,-2.5),(-12.25,-5.0)),0.5,1.2,0.3,2.9,kind="door")
    s.band(-10.5,2.5,-6.7,6.7,7.65,8.6,off=0.24)            # gigantic enriched bedmold cornice
    s.brackets(((-10.5,6.7),(-10.5,-6.7)),7.65,n=12); s.brackets(((-10.5,-6.7),(2.5,-6.7)),7.65,n=12)
    s.band(-10.5,2.5,-6.7,6.7,0,0.7,mat="trim",off=0.12)     # rock-faced limestone foundation
    s.chimney(0.5,4.5,9.4,TOTAL+0.8,w=0.9,mat="wall"); s.chimney(0.5,-4.5,9.4,TOTAL+0.8,w=0.9,mat="wall"); s.chimney(5.0,0,8.8,10.2,w=0.8,mat="wall")
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
