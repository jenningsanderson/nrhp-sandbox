#!/usr/bin/env python3
"""Lewis “Lew” J. Metcalf Residence, 226 Geneseo Street Storm Lake (100012735). Evidence: Not digitized: NPS pdfhost returned placeholder for Text and Photos (listed 2026-02-23 per NPS weekly list). Substitute web evidence only: Metcalf House bed & breakfast at 226 Geneseo. Footprint 21.0x12.8 m, Overture height 5.39 m. No photo reviewed; labelled not-digitized. Match: Point-in-footprint; rectangle likely merges house, porch and additions, modelled as main block + south porch + east bay within outline. Anchor = footprint ring vertex-mean, unverified. Stage-5 fix per independent JUDGE.md (2026-12-31); held pending re-judge. No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'c2d0a313-b022-4003-af5d-34114d49b622', 'version': 4, 'outline': [[-95.203726, 42.639077], [-95.203724, 42.639191], [-95.203981, 42.639193], [-95.203982, 42.639078], [-95.203726, 42.639077]]},
]
import math, sys
from pathlib import Path
REF="100012735"; NAME='Lewis “Lew” J. Metcalf Residence'; GERS="c2d0a313-b022-4003-af5d-34114d49b622"
ANG=0; EAVE=3.9; TOTAL=5.39  # stage-5: reconciled to recorded Overture height 5.39 m (judge); form still unverified, nomination not digitized
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.25, 0.32, 0.38, 1]; TEXTURE="wood"
ANCHOR=(-95.20385325, 42.63913475)
WKB="0103000000010000000500000013d6c6d809cd57c01a506f46cd514540425a63d009cd57c0e272bc02d1514540580053060ecd57c0836a8313d151454040be840a0ecd57c0eacbd24ecd51454013d6c6d809cd57c01a506f46cd514540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def massing(s):
    # UNVERIFIED massing (nomination not digitized): kept only as a labelled
    # placeholder inside the merged outline, heights now capped at Overture 5.39 m
    s.walls(-10.5,8.0,-4.2,6.35,0,EAVE)
    s.roof_hip(-10.5,8.0,-4.2,6.35,EAVE,TOTAL,4.5,over=0.4)
    s.walls(8.0,10.5,-2.5,3.5,0,3.6)  # east bay/addition in outline (unverified)
    s.roof_gable(8.0,10.5,-2.5,3.5,3.6,4.9,axis="u",over=0.3)
    s.box(-10.5,6.0,-6.35,-4.2,0,0.45,mat="trim")  # south porch deck (unverified)
    s.box(-10.7,6.2,-6.55,-4.0,2.9,3.15,mat="roof")
    for u in (-10.0,-6.5,-3.0,0.5,4.0,5.7): s.column(u,-6.15,0.45,2.9,r=0.11)
def openings(s):
    S=((-10.5,-4.2),(8.0,-4.2)); N=((8.0,6.35),(-10.5,6.35)); W=((-10.5,6.35),(-10.5,-4.2))
    s.win(S,0.42,1.25,0.45,2.7,kind="door"); s.steps(((-10.5,-6.35),(6.0,-6.35)),0.47,w=2.6,top=0.45,n=3)
    # stage-5: single-storey opening rhythm under the 5.39 m cap; the invented
    # second storey of windows is deleted. Counts remain regularised/unverified.
    for u in (-8.5,-5.5,1.5,4.5,6.8):
        s.win(S,(u+10.5)/18.5,1.05,0.9,2.7)
    for u in (-8,-4,0,4):
        s.win(N,(8.0-u)/18.5,1.05,0.9,2.7)
    for v in (-1.5,2.5):
        s.win(W,(6.35-v)/10.55,1.05,0.9,2.7)
    s.win(((10.5,-2.5),(10.5,3.5)),0.5,1.4,0.9,2.8)
def refinement(s):
    s.band(-10.5,8.0,-4.2,6.35,0,0.6,mat="trim",off=0.09)
    s.band(-10.5,8.0,-4.2,6.35,3.6,3.9,off=0.1)
    # stage-5: invented dormers and chimneys deleted (judge: complexity without evidence)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage-5 held pending re-judge; nomination Text/Photos NOT digitized -- form remains an unverified labelled placeholder, heights reconciled to Overture 5.39 m (eave 3.9/total 5.39), invented dormers/chimneys/second-storey windows deleted; do not present details as documented.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-pending-rejudge"}))
