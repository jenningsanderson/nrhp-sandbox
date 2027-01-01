#!/usr/bin/env python3
"""Franklin County Sheriff's Residence and Jail, 18 E. Central Ave. Hampton (96000896).
Evidence: 1880 Italianate: two-story hip-roof residence 33x32 ft with projecting front (south) gable on east half, small inset southwest porch, broad denticulated metal cornice, segmental-arch 2/2 sash with hoodmolds, limestone foundation/watertable; rear one-story gable jail wing 28x36 ft extending north, five short segmental windows each side plus east door, brick stringcourse; later 18x22 ft gable garage north. Red brick covered in creamy-yellow stucco with brown details (1980s). Photos viewed (front elevation).
Match: index GERS 7b600818-9f43-40ce-99d8-45702a0762c7 v1, score 90.0, dist 0.0 m, 288.5 m2, Overture 2026-12-16.0. footprintProblem: none.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '7b600818-9f43-40ce-99d8-45702a0762c7', 'version': 1, 'outline': [[-93.2065756, 42.7422566], [-93.2066637, 42.7422548], [-93.2066576, 42.7420931], [-93.2066743, 42.7420928], [-93.2066704, 42.7419885], [-93.2066183, 42.7419896], [-93.2066168, 42.7419833], [-93.2065352, 42.741985], [-93.2065393, 42.7420955], [-93.2065536, 42.7420953], [-93.2065572, 42.7421929], [-93.2065763, 42.7421925], [-93.2065773, 42.742221], [-93.2065254, 42.742222], [-93.2065265, 42.742251], [-93.2065754, 42.74225], [-93.2065756, 42.7422566]]},
]
import math, sys
from pathlib import Path
REF="96000896"; NAME="Franklin County Sheriff's Residence and Jail"; GERS="7b600818-9f43-40ce-99d8-45702a0762c7"
ANG=0; EAVE=7.2; TOTAL=10.4
WALL=[0.88, 0.78, 0.55, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-93.20659018125001, 42.74213524375)
WKB="01030000000100000011000000b389dd88384d57c0bd1ea743025f45404d3162fa394d57c046a68d34025f4540125ecce0394d57c02b8b1de8fc5e45401edbd7263a4d57c06d4c99e5fc5e454047437c163a4d57c009c1aa7af95e45405450f63b394d57c06efce483f95e454078b3ab35394d57c0ced60b4ff95e4540435e6adf374d57c0b08f4e5df95e4540aeb59cf0374d57c01f813ffcfc5e4540c037972c384d57c0f60192fafc5e454037b0b03b384d57c065694c2d005f45403c28cd8b384d57c0126bf129005f454025e6fe8f384d57c0c4b30419015f4540c6b24fb6374d57c0942f6821015f454078d0ecba374d57c02f36ad14025f45401fca0688384d57c05eba490c025f4540b389dd88384d57c0bd1ea743025f4540"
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

    s.walls(-6.6,4.5,-16.6,-4.4,0,EAVE); s.roof_hip(-6.6,4.5,-16.6,-4.4,EAVE,9.6,3.2,over=0.55)
    s.walls(0.0,4.5,-16.6,-10.0,0,EAVE,sides="ESW"); s.roof_gable(0.0,4.5,-16.6,-9.6,EAVE,TOTAL,axis="v",over=0.45)  # projecting front gable, east half
    s.walls(-5.5,2.7,-4.4,6.4,0,4.2,sides="NEW"); s.roof_gable(-5.5,2.7,-4.4,6.4,4.2,6.1,axis="v",over=0.4)  # jail wing north
    s.walls(-5.5,1.1,6.4,9.5,0,3.0,sides="EW"); s.box(-5.5,1.1,6.4,9.5,3.0,3.25,mat="roof")  # low link in outline
    s.walls(1.1,5.3,9.5,13.3,0,3.1); s.roof_gable(1.1,5.3,9.5,13.3,3.1,4.6,axis="v",over=0.35)  # garage
    s.box(-6.6,-0.4,-18.1,-16.6,0,0.35,mat="trim"); s.box(-6.6,-0.4,-18.1,-16.6,3.3,3.6,mat="roof")  # SW porch deck/roof

    S=((-6.6,-16.6),(4.5,-16.6)); E=((4.5,-16.6),(4.5,-4.4)); W=((-6.6,-4.4),(-6.6,-16.6))
    s.win(S,0.28,1.2,0.35,3.0,kind="door")
    for seg,ts in [(S,[0.08,0.52,0.82]),(E,[0.18,0.45,0.72,0.92]),(W,[0.25,0.55,0.85])]:
        for t in ts: s.win(seg,t,1.05,1.1,3.4,kind="arch"); s.win(seg,t,1.05,4.3,6.7,kind="arch")
    s.win(S,0.82,0.8,7.8,9.3,kind="arch")  # attic window in south gable
    JE=((2.7,-4.4),(2.7,6.4)); JW=((-5.5,6.4),(-5.5,-4.4))
    for seg in (JE,JW):
        for t in [0.18,0.36,0.54,0.72,0.90]: s.win(seg,t,0.85,1.7,3.2,kind="arch")  # five short jail windows/side
    s.win(JE,0.07,1.0,0.2,2.6,kind="door")
    s.win(((1.1,9.5),(5.3,9.5)),0.5,2.6,0.2,2.6,kind="door")  # garage door south
    for u in [-6.2,-3.5,-0.8]: s.column(u,-17.85,0.35,3.3,r=0.09)  # wrought-iron porch posts

    s.band(-6.6,4.5,-16.6,-4.4,6.75,EAVE,off=0.28); s.brackets(((-6.6,-16.6),(4.5,-16.6)),6.75,n=16); s.brackets(((4.5,-16.6),(4.5,-4.4)),6.75,n=14)  # denticulated cornice
    s.band(-6.6,4.5,-16.6,-4.4,0,0.75,mat="trim",off=0.14); s.band(-5.5,2.7,-4.4,6.4,0,0.6,mat="trim",off=0.12)  # limestone foundation/watertable
    s.band(-5.5,2.7,-4.4,6.4,3.25,3.5,off=0.10)  # jail stringcourse at window heads
    s.chimney(-3.0,-8.0,8.6,10.2,w=0.8,mat="wall")

    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos or labelled substitute; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 3, "status": "held-pending-independent-judge", "footprintProblem": "none"}))
