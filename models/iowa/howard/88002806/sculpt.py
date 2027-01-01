#!/usr/bin/env python3
"""Bohemian Savings Bank, Main St., Protivin (88002806). 1910, Classical Revival,
1-storey concrete block simulating stone on raised rusticated basement,
balustraded porches front/rear with Roman Doric columns, decorative cornices,
crenellated parapets with finials west/north, large single-light sash, on the
west end of a 25x75 ft lot east of Main St., community building to the south
(nomination text via NPS search index; pdfhost 503 on 2026-12-31; photo
viewed, Wikimedia: sign panel on south front, 4 tall west windows).
Index match c2e327bc kept: its west strip (7.5x19.1 m) is the bank; the east
arm is the later bank/addition merged into the outline.
footprintProblem: too-big. Held pending judge.
u east-ish, v north-ish (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c2e327bc-8cdc-4418-a412-f9053a3e54b1', 'version': 4, 'outline': [[-92.0904098, 43.2181597], [-92.0904112, 43.2182016], [-92.0905989, 43.2181983], [-92.0905931, 43.2180264], [-92.0905046, 43.2180279], [-92.0905051, 43.2180427], [-92.090414, 43.2180443], [-92.0904159, 43.218101], [-92.0903608, 43.218102], [-92.0903628, 43.2181606], [-92.0904098, 43.2181597]]},
]
import math, sys
from pathlib import Path
REF="88002806"; NAME="Bohemian Savings Bank"; GERS="c2e327bc-8cdc-4418-a412-f9053a3e54b1"
ANG=0; EAVE=6.4; TOTAL=7.4
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.18, 0.16, 0.13, 1]; TEXTURE="ashlar"
ANCHOR=(-92.09045762, 43.21810645)
WKB="0103000000010000000b0000003a8f2f46c90557c0106734a8ec9b45404ccc0e4cc90557c0aaf7af07ee9b45406e23545fcc0557c07a4501eced9b4540926f0047cc0557c012d5004ae89b4540ce48ced3ca0557c0cb0e9656e89b4540c227e7d5ca0557c0d6d0bcd2e89b45406f46cd57c90557c024ca28e0e89b45407562c55fc90557c0c91ccbbbea9b4540c935aa78c80557c09a982ec4ea9b454099b10d81c80557c04b23c1afec9b45403a8f2f46c90557c0106734a8ec9b4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-11.3,-3.8,-8.8,10.3,0,1.7,mat="trim")            # raised rusticated basement
    s.walls(-11.3,-3.8,-8.8,10.3,1.7,6.4)                     # 1-storey main floor
    s.box(-11.45,-3.65,-8.95,10.45,6.4,7.05,mat="wall")       # parapet block
    s.box(-11.1,-4.0,-8.6,10.1,7.05,7.4,mat="roof")           # flat roof behind parapet
    for u,v in ((-11.3,-8.8),(-10.25,-8.8),(-9.2,-8.8)): s.column(u,v,1.7,5.3,r=0.30)   # front Doric porch
    s.box(-11.6,-8.9,-9.15,-6.2,5.3,5.95,mat="trim")
    for u,v in ((-11.3,10.3),(-10.25,10.3),(-9.2,10.3)): s.column(u,v,1.7,5.3,r=0.30)   # rear porch
    s.box(-11.6,-8.9,7.4,10.65,5.3,5.95,mat="trim")
def openings(s):
    W=((-11.3,10.3),(-11.3,-8.8)); E=((-3.8,-8.8),(-3.8,10.3))
    for seg in (W,E):
        for v in (-4.5,-0.5,3.5,7.5):
            t=(10.3-v)/19.1 if seg is W else (v+8.8)/19.1
            s.win(seg,t,1.35,2.5,5.6); s.win(seg,t,0.8,0.4,1.3)
    S=((-3.8,-8.8),(-11.3,-8.8))
    s.win(S,0.30,1.7,2.5,5.6); s.win(S,0.62,1.7,2.5,5.6)      # large front sash
    s.win(S,0.90,1.15,1.7,4.6,kind="door")                    # porch entrance
    N=((-11.3,10.3),(-3.8,10.3))
    s.win(N,0.35,1.4,2.5,5.6); s.win(N,0.75,1.15,1.7,4.6,kind="door")
def refine(s):
    s.band(-11.3,-3.8,-8.8,10.3,1.55,1.85,mat="trim"); s.band(-11.3,-3.8,-8.8,10.3,5.85,6.4,mat="trim")
    s.box(-9.6,-4.6,-9.12,-8.82,6.45,6.95,mat="trim")        # BOHEMIAN SAVINGS BANK sign panel
    s.rail(((-11.3,-8.8),(-9.2,-8.8)),1.85,2.75,n=7); s.rail(((-11.3,-6.4),(-11.3,-8.8)),1.85,2.75,n=7)
    s.rail(((-11.3,10.3),(-9.2,10.3)),1.85,2.75,n=7); s.rail(((-11.3,7.9),(-11.3,10.3)),1.85,2.75,n=7); s.rail(((-9.2,-8.8),(-9.2,-6.4)),1.85,2.75,n=7)
    for v in range(-8,11,3): s.box(-11.55,-11.15,v-0.35,v+0.35,7.05,7.4,mat="trim")  # west crenellation
    for u in (-11,-8.5,-6,-3.9): s.box(u-0.35,u+0.35,10.2,10.6,7.05,7.4,mat="trim")  # north finials
    s.steps(((-3.8,-8.8),(-11.3,-8.8)),0.9,w=2.0,top=1.7,n=6)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-7.55,0.75)
    massing(s); openings(s); refine(s)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF / Wikimedia Commons")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
