#!/usr/bin/env python3
"""Commercial Hotel (Hotel Wapello), 227 N. Main St., Wapello (01000912).
Two joined 2-storey brick parts: 1853 Greek Revival school (owner's residence,
mid-block end) and 1906 L-shaped brick-veneer hotel wing by H. O. Pease with
hip roof and present 2-storey porch (late 1930s) (nomination text via NPS
search index; pdfhost 503 on 2026-12-31; photo viewed, Wikimedia: white
painted brick, green trim, dentil band, paired sash, tall porch column).
Index match 4cbc4528 kept (point-in-footprint, 12.8x22.3 m); the two parts are
not separable in the outline. footprintProblem: none. Held pending judge.
u across (front at +u), v along the long axis.
u east-ish, v north-ish (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '4cbc4528-dfb3-42d0-a272-a23973107f26', 'version': 4, 'outline': [[-91.186893, 41.181118], [-91.18703, 41.181074], [-91.186923, 41.180884], [-91.186786, 41.180928], [-91.186893, 41.181118]]},
]
import math, sys
from pathlib import Path
REF="01000912"; NAME="Commercial Hotel"; GERS="4cbc4528-dfb3-42d0-a272-a23973107f26"
ANG=23; EAVE=7.2; TOTAL=9.3
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.34, 0.34, 0.35, 1]; ACCENT=[0.1, 0.25, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-91.186908, 41.181001)
WKB="010300000001000000050000007cb60e0ef6cb56c0c45be7df2e974440bc57ad4cf8cb56c0f513ce6e2d974440b1f7e28bf6cb56c0512ff834279744407156444df4cb56c0217711a6289744407cb60e0ef6cb56c0c45be7df2e974440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-6.4,6.4,-11.15,0.5,0,7.2)                       # 1853 school part
    s.walls(-6.4,6.4,0.5,11.15,0,7.2)                        # 1906 hotel wing (L junction at v=0.5)
    s.box(6.35,6.55,0.3,0.7,0,7.2,mat="trim")                 # junction pier
    s.roof_hip(-6.4,6.4,-11.15,11.15,7.2,9.3,4.2)
    s.box(6.4,8.9,-0.5,11.15,0,0.45,mat="trim")               # full-width 2-storey porch deck
    for v in (-0.2,2.2,4.6,7.0,9.4,11.0): s.column(8.65,v,0.45,7.0,r=0.19)
    s.box(6.3,9.05,-0.65,11.3,3.55,3.85,mat="roof"); s.box(6.3,9.05,-0.65,11.3,7.0,7.35,mat="roof")
    s.chimney(-2.5,-6.5,8.6,10.1,w=0.8)
def openings(s):
    F=((6.4,-11.15),(6.4,11.15)); Bk=((-6.4,11.15),(-6.4,-11.15))
    for v in (-8.6,-4.6,-0.6,3.4):                           # paired front sash
        for dv in (-0.62,0.62):
            t=(v+dv+11.15)/22.3
            s.win(F,t,1.0,4.3,6.6); s.win(F,t,1.0,1.1,3.3)
    s.win(F,(8.6+11.15)/22.3,1.3,0.45,3.1,kind="door")        # porch entrance
    for v in (-8,-4,0,4,8):
        t=(11.15-v)/22.3; s.win(Bk,t,1.05,4.3,6.6); s.win(Bk,t,1.05,1.1,3.3)
    for seg in (((-6.4,11.15),(6.4,11.15)),((6.4,-11.15),(-6.4,-11.15))):
        for t in (0.32,0.68): s.win(seg,t,1.05,4.3,6.6); s.win(seg,t,1.05,1.1,3.3)
def refine(s):
    s.band(-6.4,6.4,-11.15,11.15,0,0.55,mat="trim"); s.band(-6.4,6.4,-11.15,11.15,6.75,7.2,mat="trim")
    for i in range(26):                                       # green dentil band, front
        v=-10.6+i*0.85; s.box(6.42,6.62,v-0.16,v+0.16,6.35,6.72,mat="accent")
    s.rail(((8.8,-0.4),(8.8,11.1)),3.85,4.75,n=18); s.rail(((8.8,-0.4),(8.8,11.1)),0.45,1.3,n=18)
    s.steps(((6.4,-11.15),(6.4,11.15)),(8.6+11.15)/22.3,w=2.0,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF / Wikimedia Commons")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
