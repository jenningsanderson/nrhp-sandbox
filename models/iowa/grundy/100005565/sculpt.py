#!/usr/bin/env python3
"""Grundy Center High School, 1001 8th St. Grundy Center (100005565).
Nomination Text/Photos NOT digitized at NPS pdfhost (placeholder PNG returned 2026-12-31). Substitute evidence: NPS listing data (Education; Romanesque/Other; Seeley Son & Co., Kramer & Zoll), local school history (1916 building, gymnasium), and a vintage postcard photograph viewed (two-story brick, flat roof/parapet, brick-pier bays of tall windows, raised basement, three double-door entrances with steps, stone trim). Match: candidate e54d7de4 education/school, 1348.7 m2 L-plan 13.2 m from NRHP point = identity accepted. East leg modelled as principal facade to 8th St.; west wing is the north half only, per outline. footprintProblem: L outline is coarse (7 vertices); gymnasium/wing split and facade orientation inferred, not nomination-verified.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e54d7de4-6e26-4c51-b641-4a4636f07cca', 'version': 2, 'outline': [[-92.774175, 42.3585436], [-92.7746928, 42.3585355], [-92.7746877, 42.3583578], [-92.7744979, 42.3583608], [-92.774493, 42.3581918], [-92.7741651, 42.3581969], [-92.774175, 42.3585436]]},
]
import math, sys
from pathlib import Path
REF="100005565"; NAME="Grundy Center High School"; GERS="e54d7de4-6e26-4c51-b641-4a4636f07cca"
ANG=0; EAVE=8.2; TOTAL=8.7
WALL=[0.42, 0.20, 0.14, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.62, 0.72, 0.78, 1]; TEXTURE="brick"  # dark/red brick or clay tile; wall factor written stage 5
ANCHOR=(-92.77445192, 42.3583644)
WKB="010300000001000000070000005f984c158c3157c05518b6c1e42d4540961c1c91943157c03e7ac37de42d45404307b87b943157c01da21babde2d454086d4a35f913157c08e1546c4de2d4540c87e164b913157c00259993ad92d4540188dc6eb8b3157c0a9836165d92d45405f984c158c3157c05518b6c1e42d4540"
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

    s.walls(-3.6,23.1,-18.8,19.4,0,EAVE); s.box(-3.6,23.1,-18.8,19.4,EAVE-0.15,EAVE,mat="roof")
    s.walls(-19.6,-3.6,-0.6,19.2,0,EAVE,sides="NWS"); s.box(-19.6,-3.6,-0.6,19.2,EAVE-0.15,EAVE,mat="roof")

    E=((23.1,-18.8),(23.1,19.4)); S=((-3.6,-18.8),(23.1,-18.8)); N=((-19.6,19.2),(23.1,19.4)); W=((-19.6,19.2),(-19.6,-0.6))
    for t in [0.08,0.20,0.32,0.68,0.80,0.92]:
        if t not in (0.20,0.80): s.win(E,t,2.0,1.6,4.1)  # 0.20/0.80 are entrances below
        s.win(E,t,2.0,5.0,7.6)
    for t in (0.20,0.80):  # flanking stepped entrances (three total with centre)
        s.win(E,t,2.2,0.4,3.4,kind="door"); s.steps(E,t,w=3.0,top=0.4)
    s.win(E,0.5,2.4,0.4,3.4,kind="door"); s.win(E,0.5,2.6,5.0,7.6)
    s.win(E,0.44,1.4,1.6,4.1); s.win(E,0.56,1.4,1.6,4.1)
    for seg,ts in [(S,[0.15,0.35,0.65,0.85]),(N,[0.1,0.25,0.4,0.6,0.75,0.9]),(W,[0.25,0.5,0.75])]:
        for t in ts: s.win(seg,t,1.9,1.6,4.1); s.win(seg,t,1.9,5.0,7.6)
    s.steps(E,0.5,w=3.4,top=0.4)

    for t in (0.02,0.14,0.26,0.38,0.62,0.74,0.86,0.98):  # articulated brick piers, east bays
        v=-18.8+38.2*t; s.box(23.0,23.5,v-0.38,v+0.38,0.9,EAVE,mat="wall")
    s.band(-3.6,23.1,-18.8,19.4,0,0.9,mat="trim",off=0.12)  # stone raised basement
    s.band(-3.6,23.1,-18.8,19.4,0.9,1.15); s.band(-19.6,-3.6,-0.6,19.2,0.9,1.15)
    s.band(-3.6,23.1,-18.8,19.4,4.45,4.7); s.band(-3.6,23.1,-18.8,19.4,EAVE,EAVE+0.5)
    s.band(-19.6,-3.6,-0.6,19.2,EAVE,EAVE+0.5); s.chimney(-12,10,EAVE,11.0,w=1.4)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="substitute photographs (nomination not digitized); see README")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
