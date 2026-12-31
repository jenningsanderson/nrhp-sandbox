#!/usr/bin/env python3
"""Methodist Episcopal Church (82001645), 256 S. 1st Ave., Yuma.
Evidence read/viewed: NPS nomination inventory sheet (Section 7 equivalent) + Photos PDF (1 B/W photo, front elevation from east). 1905 one-story Mission Revival church 35 ft wide x 50 ft deep, pitched roof concealed by curvilinear gable wall, string course top of facade, main entry through two-story bell tower southeast corner capped mission tile roof, round ventilator, arched doorways, Gothic window front facade, semi-circular element atop facade removed.
MATCH: Score 39.0, dist 1.0 m, area 91.5 m2, footprint 9.7x9.5 m vs documented 10.7x15.2 m: front portion only, rear nave depth truncated/missing in Overture. Address sequence 248 parsonage/256 church/268 Brown supports assignment. Identity probable, footprint too-small.
Frame: u east / v north (Yuma grid, footprint axes axis-aligned); modelled walls
u -4.9..4.9, v -4.8..4.8 m about anchor, front east. Openings are placed
on the modelled walls (not the footprint bbox); Builder centre is reset to the
modelled centre so opening offsets face outward from those walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001645"; NAME="Methodist Episcopal Church"; GERS="c7f12717-d59d-4340-a6e1-64a9bdd9dec6"
ANG=0; EAVE=5.2; TOTAL=9.0
U0=-10.3; U1=4.9; V0=-5.35; V1=5.35; CU=-2.7; CV=0.0
WALL=[0.91, 0.87, 0.79, 1]; ROOF=[0.62, 0.32, 0.24, 1]; ACCENT=[0.28, 0.29, 0.31, 1]; TEXTURE="stucco"
ANCHOR=(-114.62116965,32.72239928)
FOOTPRINTS=[
 {'gersId': 'c7f12717-d59d-4340-a6e1-64a9bdd9dec6', 'version': 2, 'outline': [[-114.6211184, 32.7224424], [-114.6212215, 32.7224419], [-114.6212209, 32.7223561], [-114.6211178, 32.7223567], [-114.6211184, 32.7224424]]},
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
PTS=footprint_from_wkb("0103000000010000000500000068bc6367c0a75cc0339f18fe785c40409d84d217c2a75cc04be1e6f9785c4040de454e15c2a75cc076c8282a765c4040a97ddf64c0a75cc0f345312f765c404068bc6367c0a75cc0339f18fe785c4040",-114.62116965,32.72239928)
T,_th=uv_transform(ANG)
E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
F=((4.9,-5.35),(4.9,5.35))  # modelled front wall
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.4,shed_v_step=0.9); s.B.c=(CU,CV)
    # Stage 1: footprint lock + massing
    # Stage 5: nave extended west to documented 35x50 ft plan, anchored
    # at the front facade (truncated-footprint inference flagged)
    s.walls(-10.3,4.9,-5.35,5.35,0,5.2)
    FR.gable(s.B,-10.3,4.9,-5.35,5.35,5.2,7.3,axis='u',over=0.35,mat='accent')  # main roof dark; mission tile only on tower cap
    s.walls(2.7,5.3,-5.3,-2.7,0,8.0)  # SE bell tower
    FR.hip(s.B,2.35,5.65,-5.65,-2.35,8.0,9.4,inset=1.65,over=0)  # mission tile tower cap
    # Stage 2: openings/features
    s.win(F,0.58,1.5,1.4,4.7,'gothic')  # Gothic front window
    s.win(F,0.58,0.9,5.5,6.4,'disc')  # round ventilator
    s.win(((5.3,-5.3),(5.3,-2.7)),0.5,1.25,0.15,3.0,'arch')  # arched tower entry
    s.win(((5.3,-5.3),(5.3,-2.7)),0.5,0.95,5.6,7.4,'arch')
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-10.3,5.35),(4.9,5.35)),t,1.05,1.6,4.2,'arch')
        s.win(((4.9,-5.35),(-10.3,-5.35)),t,1.05,1.6,4.2,'arch')
    # Stage 3: materials/refinement
    # Curvilinear gable wall concealing the pitched roof: stepped curve
    # peaking at centre, in the front facade plane
    for v0,v1,hh in ((-5.35,-4.2,5.75),(-4.2,-3.0,6.45),(-3.0,-1.8,7.05),(-1.8,-0.6,7.45),(-0.6,0.6,7.6),(0.6,1.8,7.45),(1.8,3.0,7.05),(3.0,4.2,6.45),(4.2,5.35,5.75)):
        s.box(4.55,5.12,v0,v1,5.2,hh,mat='wall')
    s.band(-10.3,4.9,-5.35,5.35,4.85,5.2,mat='trim',off=0.12)  # string course
    s.band(2.7,5.3,-5.3,-2.7,7.65,8.0,mat='trim',off=0.1)
    s.steps(((5.3,-5.3),(5.3,-2.7)),0.5,w=1.9,top=0.38,n=3)
    s.column(4.0,-4.0,9.4,10.15,0.05,mat='accent')  # tower finial/cross stem approx
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story nave + two-story bell tower from sheet/photo; Overture height 6.5 m between nave/tower.",photo_credit="NRHP nomination Photos PDF")
def main():
    # stage-5: wall colour as baseColorFactor (brick/stucco not washed tan)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
