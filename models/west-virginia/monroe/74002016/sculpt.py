#!/usr/bin/env python3
""" Rehoboth Church (2 mi. E of Union off WV 3, Union).
Evidence: Section7: 1786 log church, interior 21x30ft, walls 13 logs to eaves, only door middle south 40x65in, one small window + larger 3ft square north window, gallery 3 sides, protective shed roof over entire structure (not touching, hand-riven oak boards). Footprint 199m2 L merged church+shed trace - flag merged; model log church under larger protective shed roof on posts.
MATCH: Top candidate score 34.5, dist 5.5m, area 199.9m2, name None, evidence ['dist 5.5m']; flag: merged protective-shed footprint.
Frame u at 1 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="74002016"; NAME='Rehoboth Church'; GERS="4708fa77-3889-4ef9-867d-4a1a8892e348"
ANG=1; EAVE=3.8; TOTAL=6.8
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.52, 0.44, 0.34, 1]; ACCENT=[0.2, 0.18, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-80.50656784444443, 37.59014564444445)
FOOTPRINTS=[
 {'gersId': '4708fa77-3889-4ef9-867d-4a1a8892e348', 'version': 4, 'outline': [[-80.5066746, 37.5901544], [-80.5066739, 37.5900936], [-80.5065398, 37.5900946], [-80.5065401, 37.5901222], [-80.5064195, 37.5901231], [-80.5064205, 37.5902073], [-80.5065841, 37.5902061], [-80.5065835, 37.5901551], [-80.5066746, 37.5901544]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b02d4d5b6d2054c096cbeb2d8acb4240278f5d586d2054c01acae42f88cb4240d5c7e8256b2054c0ea45483888cb424034e72a276b2054c061d2ce1f89cb4240a1a3552d692054c09c8e5b2789cb424089618731692054c024aeade98bcb42401c8bb7df6b2054c02ab39cdf8bcb42405e4c33dd6b2054c0a708cb338acb4240b02d4d5b6d2054c096cbeb2d8acb4240",-80.50656784444443,37.59014564444445)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-5.39,9.05,-2.96,3.98,0,3.8)
    s.roof_gable(-5.39,9.05,-2.96,3.98,3.8,5.6,axis='u',over=0.35)
    # protective shed over church (Section7, not touching): posts + broad board roof
    s.column(-6.99,-4.36,0,5.2,r=0.14,mat='trim')
    s.column(-6.99,5.38,0,5.2,r=0.14,mat='trim')
    s.column(10.65,-4.36,0,5.2,r=0.14,mat='trim')
    s.column(10.65,5.38,0,5.2,r=0.14,mat='trim')
    s.roof_gable(-7.19,10.85,-4.56,5.58,5.2,6.8,axis='u',over=0.2)
    # --- openings/features ---
    W(((9.05,-2.96),(-5.39,-2.96)),[],1.05,1.8,2.7)  # front bays story 1
    W(((-5.39,3.98),(9.05,3.98)),[0.25, 0.75],1.05,1.8,2.7)  # rear bays
    W(((9.05,3.98),(9.05,-2.96)),[0.5],1.05,1.8,2.7)  # side bays
    W(((-5.39,-2.96),(-5.39,3.98)),[0.5],1.05,1.8,2.7)  # side bays
    W(((9.05,-2.96),(-5.39,-2.96)),[0.5],1.0,0.25,2.7,'door')  # main entrance
    # --- materials/refinement ---
    s.band(-5.39,9.05,-2.96,3.98,3.38,3.8,mat='trim',off=0.07)  # cornice/eave band
    s.band(-5.39,9.05,-2.96,3.98,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'13 logs ~3.8m eave; shed roof above.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
