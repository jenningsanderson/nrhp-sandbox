#!/usr/bin/env python3
"""Fairlee Railroad Depot (98000906), Fairlee, Orange County, VT.
Evidence: Fairlee Railroad Depot, 30ft6x74ft6, simple gable roof ~10/12 dark gray asphalt (orig wood shingle), wall height floor-to-plate ~12ft, 3x8ft4 bay window track (east) side shallow hipped metal roof, wood frame clapboard, broad eaves/rakes, square brick chimney ridge +3ft, brick foundation except southerly ~24ft addition on piers skirt boarding, 6/6 sash gable/freight + 2/2 newer, four freight sliding doors 6x6ft9 (two east track, two west Main St), pass doors north/east, deep maroon/red clapboards cream trim in 1997 (orig B&M cream/maroon) (Sec.7). Photos 1-3 viewed.
Match: point-in-footprint score 90, nearest by 242m; Fairlee Town Hall footprint rejected (separate listing).
Footprint problem: outline 257m2 vs documented 211m2 inflated; modelled at documented dimensions inside footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 124.2 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='98000906'; NAME='Fairlee Railroad Depot'; GERS='277ee325-89b9-45cd-83c6-78bfe20c0e1c'
ANG=124.2; EAVE=3.9; TOTAL=8.1
WALL=[0.34, 0.13, 0.12]; ROOF=[0.32, 0.33, 0.36]; ACCENT=[0.12, 0.10, 0.09]  # deep maroon clapboard, cream trim, dark glass/doors
TEXTURE='clapboard'
ANCHOR=(-72.1441325, 43.9063825)
FOOTPRINTS=[
 {'gersId': '277ee325-89b9-45cd-83c6-78bfe20c0e1c', 'version': 1, 'outline': [[-72.144216, 43.906282], [-72.143973, 43.906402], [-72.144049, 43.906483], [-72.144292, 43.906363], [-72.144216, 43.906282]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('01030000000100000005000000d6e3bed53a0952c00b7a6f0c01f4454073a087da360952c0b68311fb04f4454060014c19380952c0a3b08ba207f44540c34483143c0952c0f8a6e9b303f44540d6e3bed53a0952c00b7a6f0c01f44540',-72.1441325,43.9063825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.65,4.65,-11.35,11.35,0,3.9)
    s.roof_gable(-4.65,4.65,-11.35,11.35,3.9,7.7,axis="v",over=0.75)  # broad eaves/rakes
    s.walls(-5.55,-4.65,-1.3,1.3,0,3.35)
    s.win(((-5.55,-1.3),(-5.55,1.3)),0.32,0.95,0.85,3.05); s.win(((-5.55,-1.3),(-5.55,1.3)),0.68,0.95,0.85,3.05)
    for x in (-4.65,4.65):  # documented four freight doors: two east (track), two west (Main St)
        for v in (-8.5,3.5): s.win(((x,-11.35),(x,11.35)),(v+11.35)/22.7,1.85,0.15,2.9,"door")
        for v in (-6.0,-1.5,1.0,6.5,9.5): s.win(((x,-11.35),(x,11.35)),(v+11.35)/22.7,1.05,1.05,3.15)
    for u in (-2.6,2.6):
        s.win(((-4.65,11.35),(4.65,11.35)),(u+4.65)/9.3,1.05,1.05,3.0)
    s.win(((-4.65,11.35),(4.65,11.35)),0.5,1.05,4.6,6.3)
    s.win(((-4.65,-11.35),(4.65,-11.35)),0.5,1.05,4.6,6.3)
    s.win(((4.65,-11.35),(4.65,11.35)),0.06,1.1,0.15,2.65,"door")
    s.band(-4.65,4.65,-11.35,11.35,0,0.5,mat="trim",off=0.06)  # brick foundation / skirt boarding
    s.band(-4.65,4.65,-11.35,11.35,3.62,3.9,mat="trim",off=0.1)
    for u in (-4.4,4.4):
        for v in (-11.1,11.1): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,3.9,mat="trim")
    s.roof_hip(-5.55,-4.5,-1.3,1.3,3.35,3.85,inset=0.7)
    # stage-3 8m pole at bay removed: not part of the building
    s.chimney(0,-8.6,6.7,8.6,w=0.7,mat="wall")  # square brick ridge chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wall plate 3.9m (12ft), gable ridge 7.7m (10/12 pitch, 30.5ft wide), chimney 8.1m; Overture height 7.7m matches ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
