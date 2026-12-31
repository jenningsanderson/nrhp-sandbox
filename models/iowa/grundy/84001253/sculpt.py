#!/usr/bin/env python3
"""Chris Neessen House, 601 E. 4th St. Wellsburg (84001253).
Nomination Section 7 read: 1916 Prairie School, Howard B. Burr; irregular plan 68x56 ft; dark brick veneer over tile, five-foot eaves, low-pitched red tile roof, stone water-table/ribbon bands, heavily pilastered one-story front/side terraces (enclosed) broadening short two-story south/west wings, large double-hung sash, beveled-glass front door with sidelights, bracketed corner porch, large central chimney with stone cap, north third wing with second-story terraced porch. Photos viewed confirm low hip roof, enclosed front terrace with window band, entry porch. Match: candidate fd836488 point-in-footprint, 314 m2 irregular outline matching 68x56 ft plan. footprintProblem: outline merges terraces/wings into one polygon; terrace vs two-story split modelled from Section 7/photos, second contributing building (garage) not modelled.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'fd836488-52db-4147-823e-0dc692d95ba2', 'version': 2, 'outline': [[-92.9249198, 42.4342438], [-92.9248147, 42.4342453], [-92.924816, 42.4342936], [-92.9247411, 42.4342946], [-92.9247436, 42.43439], [-92.9248463, 42.4343885], [-92.9248473, 42.4344257], [-92.9249926, 42.4344236], [-92.924989, 42.4342875], [-92.924921, 42.4342885], [-92.9249198, 42.4342438]]},
]
import math, sys
from pathlib import Path
REF="84001253"; NAME="Chris Neessen House"; GERS="fd836488-52db-4147-823e-0dc692d95ba2"
ANG=0; EAVE=7.2; TOTAL=9.2
WALL=[0.30, 0.16, 0.12, 1]; ROOF=[0.55, 0.25, 0.18, 1]; ACCENT=[0.6, 0.7, 0.75, 1]; TEXTURE="brick"  # dark/red brick or clay tile; wall factor written stage 5
ANCHOR=(-92.92486314, 42.43432811)
WKB="0103000000010000000b000000101bd1e2313b57c0d1be034d953745400bd7fe29303b57c08af898599537454053b4722f303b57c0596ec4ee9637454018714bf52e3b57c02aea27f796374540dccbc7ff2e3b57c0cfda6d179a374540e71489ae303b57c016a1d80a9a374540cfd2bab2303b57c05d05e7429b374540b0822914333b57c0284e49319b374540390a1005333b57c0e3c798bb963745408d98d9e7313b57c0b343fcc396374540101bd1e2313b57c0d1be034d95374540"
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

    s.walls(-10.5,1.4,-4.5,10.7,0,EAVE); s.roof_hip(-10.5,1.4,-4.5,10.7,EAVE,9.2,3.4,over=1.4)
    s.walls(1.4,10.0,-3.8,6.8,0,EAVE,sides="NES"); s.roof_hip(1.4,10.0,-3.8,6.8,EAVE,9.0,3.2,over=1.4)
    s.walls(-4.7,4.0,-9.3,-4.5,0,3.4,sides="SEW"); s.roof_hip(-4.7,4.0,-9.3,-4.5,3.4,4.7,2.2,over=0.9)

    TT=((-4.7,-9.3),(4.0,-9.3)); TE=((4.0,-9.3),(4.0,-4.5))
    for t in [0.18,0.38,0.58,0.78,0.93]: s.win(TT,t,1.5,0.8,2.9)
    for t in [0.3,0.7]: s.win(TE,t,1.4,0.8,2.9)
    S=((-10.5,-4.5),(-4.7,-4.5)); E=((10.0,-3.8),(10.0,6.8)); N=((-10.5,10.7),(1.4,10.7)); W=((-10.5,10.7),(-10.5,-4.5))
    s.win(S,0.5,1.3,0.2,2.9,kind="door"); s.steps(S,0.5,w=2.0,top=0.2)
    for seg,ts in [(S,[0.15,0.85]),(E,[0.2,0.5,0.8]),(N,[0.2,0.5,0.8]),(W,[0.25,0.55,0.85])]:
        for t in ts: s.win(seg,t,1.5,1.0,3.1); s.win(seg,t,1.5,4.7,6.7)
    s.win(((-4.7,-4.5),(4.0,-4.5)),0.5,2.2,4.7,6.7)

    s.band(-10.5,1.4,-4.5,10.7,0,0.55,mat="trim",off=0.14); s.band(1.4,10.0,-3.8,6.8,0,0.55,mat="trim",off=0.14)  # stone water-table
    s.band(-10.5,1.4,-4.5,10.7,0.55,0.85,off=0.12); s.band(1.4,10.0,-3.8,6.8,0.55,0.85,off=0.12)  # stone ribbon
    s.band(-10.5,1.4,-4.5,10.7,4.3,4.65,off=0.12); s.band(1.4,10.0,-3.8,6.8,4.3,4.65,off=0.12)  # upper ribbon band
    s.band(-4.7,4.0,-9.3,-4.5,3.15,3.4)
    for u in [-4.7,-2.5,-0.3,1.9,4.0]:
        s.box(u-0.26,u+0.26,-9.6,-9.05,0,3.4,mat="trim")     # pilastered terrace piers
        s.box(u-0.36,u+0.36,-9.68,-8.98,3.05,3.4,mat="trim")  # pier capitals
    s.brackets(((-4.7,-9.3),(4.0,-9.3)),3.15,n=9)           # bracketed corner-porch/terrace cornice
    s.chimney(-3.5,3.5,8.2,10.6,w=1.5,mat="wall")
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
