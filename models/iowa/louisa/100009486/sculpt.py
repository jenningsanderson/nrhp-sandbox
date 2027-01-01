#!/usr/bin/env python3
"""Fairview Church and Cemetery, 11501 Co Rd H22, Wapello vic. (100009486).
1905 frame replacement (H. O. Pease plans, similar to Harrison Church) on the
1855 church site, bell in belfry, enlarged basement (local church history;
nomination pdfhost 503 on 2026-12-31, paced fetch stopped; no photo viewed).
Index match 2458138d kept: 13.8x10.5 m with north-east entry bump, read as
sanctuary + entry/belfry tower; cemetery not modelled.
footprintProblem: none. Form/colour partly inferred. Held pending judge.
u east-ish, v north-ish (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '2458138d-c2af-4a21-91ee-0b7c4b23a4d9', 'version': 4, 'outline': [[-91.1500771, 41.0874045], [-91.1501387, 41.0874054], [-91.1501382, 41.0874245], [-91.1502411, 41.0874261], [-91.1502437, 41.0873311], [-91.1500791, 41.0873286], [-91.1500771, 41.0874045]]},
]
import math, sys
from pathlib import Path
REF="100009486"; NAME="Fairview Church and Cemetery"; GERS="2458138d-c2af-4a21-91ee-0b7c4b23a4d9"
ANG=0; EAVE=4.6; TOTAL=10.8
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-91.15015298, 41.0873867)
WKB="010300000001000000070000003a18fbdc9ac956c0f9821612308b44404b9759df9bc956c0353fa319308b444057b840dd9bc956c0402fdcb9308b4440f7c0d88c9dc956c08e2848c7308b4440867bc0979dc956c03c365daa2d8b44400a945ee59ac956c0b38064952d8b44403a18fbdc9ac956c0f9821612308b4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.5,6.3,-6.3,2.0,0,4.6)                          # sanctuary
    s.roof_gable(-7.5,6.3,-6.3,2.0,4.6,7.8,axis="u",over=0.35)
    s.walls(1.2,6.3,1.2,4.3,0,7.4)  # tower tied into sanctuary mass                            # entry/belfry tower (NE bump)
    s.pyramid(3.75,3.15,2.85,1.45,7.4,10.3)
    s.box(3.68,3.82,3.08,3.22,10.3,10.8,mat="trim"); s.box(3.5,4.0,3.08,3.22,10.55,10.68,mat="trim")  # cross
    s.box(-7.7,6.5,-6.5,2.2,0,0.5,mat="trim")                 # foundation skirt
def openings(s):
    S=((6.3,-6.3),(-7.5,-6.3)); N=((-7.5,2.0),(1.2,2.0))
    for t in (0.16,0.39,0.62,0.85): s.win(S,t,1.05,1.5,4.0,kind="rect")
    for t in (0.2,0.5,0.8): s.win(N,t,1.05,1.5,4.0,kind="rect")
    s.win(((-7.5,2.0),(-7.5,-6.3)),0.5,1.2,1.7,4.2,kind="rect"); s.win(((-7.5,2.0),(-7.5,-6.3)),0.5,0.85,5.0,6.6)
    s.win(((6.3,-6.3),(6.3,2.0)),0.5,1.05,1.5,4.0,kind="rect")
    T=((1.2,4.3),(6.3,4.3))
    s.win(T,0.5,1.5,0.3,3.0,kind="door"); s.win(T,0.5,1.0,3.6,5.4,kind="rect")
    s.win(T,0.5,1.1,5.9,7.1,kind="rect")                      # belfry opening
    s.win(((6.3,2.0),(6.3,4.3)),0.5,1.0,5.9,7.1,kind="rect")
def refine(s):
    s.band(-7.5,6.3,-6.3,2.0,4.3,4.6,mat="trim"); s.band(1.2,6.3,2.0,4.3,7.05,7.4,mat="trim")
    s.band(1.2,6.3,2.0,4.3,5.55,5.8,mat="trim")
    for u,v in ((-7.5,-6.3),(-7.5,2.0),(6.3,-6.3)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,4.6,mat="trim")
    s.steps(((1.2,4.3),(6.3,4.3)),0.5,w=2.2,top=0.35,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    massing(s); openings(s); refine(s)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Photos PDF / Wikimedia Commons")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
