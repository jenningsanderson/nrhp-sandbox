#!/usr/bin/env python3
"""Waterbury Center Methodist Church (78000251), Waterbury Center, Washington County, VT.
Evidence: Waterbury Center Methodist Church 1833: 2.5-story Federal brick church, 3-bay gable front, asphalt shingle roof, central double paneled doors with flat arch/radiating voussoirs flanked by 12/12 windows with relieving arches and shutters (nomination description).
Evidence: Wooden fan with 1833 date in gable; four-bay sides, stained-glass second-story windows 1894; two-tiered wooden tower topped with octagonal fleche.
Evidence: Footprint includes small east ell; main church + tower modelled.
Match: confident (point-in-footprint, named Waterbury Center Community Church, score 109.7). Chosen 2603ecd7-5328-4542-af9f-6780bbd8967f score 109.7 dist 0.0m.
Footprint problem: none major
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4.2 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="78000251"; NAME='Waterbury Center Methodist Church'; GERS="2603ecd7-5328-4542-af9f-6780bbd8967f"
ANG=-4.2; EAVE=6.4; TOTAL=9.8
WALL=[0.55, 0.3, 0.22]; ROOF=[0.4, 0.4, 0.42]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.71995944999999, 44.38098886666666)
FOOTPRINTS=[
 {'gersId': '2603ecd7-5328-4542-af9f-6780bbd8967f', 'version': 2, 'outline': [[-72.7201161, 44.3810556], [-72.7201275, 44.3809461], [-72.7199052, 44.3809342], [-72.7199005, 44.3809791], [-72.7198571, 44.3809768], [-72.7198503, 44.3810414], [-72.7201161, 44.3810556]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("01030000000100000007000000adb4d661162e52c095fa0d6ec6304640d15ca791162e52c0f68480d7c23046401a8e42ed122e52c0c676ad73c2304640f0f78bd9122e52c0d17a53ecc3304640c7928323122e52c0724408d9c33046400321fe06122e52c006b6eff6c5304640adb4d661162e52c095fa0d6ec6304640",-72.71995944999999,44.38098886666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-13,4.8,-5.7,6.4,0,6.4)
    s.roof_gable(-13,4.8,-5.7,6.4,6.4,9.8,axis='u')
    # stage-2 identity/openings
    W(((-13,6.4),(-13,-5.7)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((4.8,-5.7),(4.8,6.4)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((-13,6.4),(-13,-5.7)),[0.167, 0.5, 0.833],1.05,4.4,6.1)
    W(((4.8,-5.7),(4.8,6.4)),[0.167, 0.5, 0.833],1.05,4.4,6.1)
    s.win(((-13,6.4),(-13,-5.7)),0.5,1.25,0.25,2.85,'door')
    s.box(-15.2,-13,-1.6,2.6,0,8.8,mat='trim'); s.box(-15.5,-12.7,-1.9,2.9,8.8,9.3,mat='trim')  # wooden (white) tower tier 1
    s.cyl(-14.1,0.5,1.55,9.3,12.1,mat='trim',seg=8); s.cone(-14.1,0.5,1.95,12.1,15.0,mat='roof',seg=8)  # white tier 2 + octagonal fleche
    s.cone(-14.1,0.5,0.22,14.9,15.9,mat='trim',seg=8)
    s.win(((-15.2,2.6),(-15.2,-1.6)),0.5,1.5,0.25,3.2,'door'); s.win(((-15.2,2.6),(-15.2,-1.6)),0.5,1.2,4.6,6.8)
    s.win(((-13,6.4),(-13,-5.7)),0.5,1.3,7.4,9.0)
    # stage-3 materials/refinement
    s.band(-13,4.8,-5.7,6.4,6.0,6.4,mat='trim',off=0.1); s.band(-13,4.8,-5.7,6.4,0,0.7,mat='trim',off=0.07)

    # stage-5: fan with 1833 date plaque, shutters, relieving arches, tall side windows
    s.win(((-13,6.4),(-13,-5.7)),0.5,1.9,7.15,8.9,'disc')  # gable fan
    s.box(-13.35,-13.05,-0.55,1.55,6.55,7.05,mat='trim')  # 1833 date plaque band
    for t in (0.28,0.72):
        s.win(((-13,6.4),(-13,-5.7)),t,1.25,1.0,4.3,'arch')  # relieving-arch front windows
        for dv in (-0.95,0.95): s.box(-13.32,-13.08,(-5.7+12.1*t)+dv-0.24,(-5.7+12.1*t)+dv+0.24,1.0,4.3,mat='accent')  # shutters
    for t in (0.16,0.39,0.62,0.85):  # four-bay sides, tall windows
        s.win(((-13,-5.7),(4.8,-5.7)),t,1.2,1.1,5.7,'arch'); s.win(((4.8,6.4),(-13,6.4)),t,1.2,1.1,5.7,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.8m, tower/fleche to 14.6m; Overture height 5.2m excludes tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
