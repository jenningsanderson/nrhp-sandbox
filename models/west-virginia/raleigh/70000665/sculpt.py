#!/usr/bin/env python3
"""Wildwood (117 Laurel Ter., Beckley).
Evidence: Wildwood: 1835-36 double log cabin 4 rooms two up/two down centre hall, remodelled 1874: two rear rooms dining/kitchen with loft, white clapboard outside (later aluminium), front porch added at remodelling, fireplace each of 4 rooms, pine sheathing. Photo viewed: white 2-story house, front porch across centre/right, gable roof, tall windows.
MATCH: Top score 39.3 dist 0.7 m, 96.8 m2, 8.6x11.4 m frame - house-sized, margin 13 over 205 m2 candidate north. Accepted provisional (low margin).
Frame u at 16 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="70000665"; NAME='Wildwood'; GERS="7d7bb783-e377-45a4-9ec4-58ef0319ce28"
ANG=16; EAVE=5.9; TOTAL=8.75  # chimney cap; ridge 8.4
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.4, 0.39, 0.38, 1]; ACCENT=[0.17, 0.21, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-81.186537975, 37.7709301)
FOOTPRINTS=[
 {'gersId': '7d7bb783-e377-45a4-9ec4-58ef0319ce28', 'version': 4, 'outline': [[-81.1865096, 37.7709901], [-81.1866026, 37.7709687], [-81.1865664, 37.7708701], [-81.1864733, 37.7708915], [-81.1865096, 37.7709901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f618f6c5ef4b54c01785b8cdafe242404f16084cf14b54c0ac5e341aafe2424014a232b4f04b54c06d7b16dfabe24240f144b52def4b54c0d7a19a92ace24240f618f6c5ef4b54c01785b8cdafe24240",-81.186537975,37.7709301)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing
    s.walls(-4.3,4.3,-3.4,3.4,0,5.9)  # double-pen core
    s.roof_gable(-4.3,4.3,-3.4,3.4,5.9,8.4,axis='u',over=0.4)
    s.walls(-3.6,3.6,-5.7,-3.4,0,4.4)  # 1874 rear dining/kitchen + loft
    s.roof_gable(-3.6,3.6,-5.7,-3.4,4.4,6.2,axis='u',over=0.3)
    # Stage-5: porch across centre/right per photo (not full width, within core width),
    # proper sloped shed-roof volume + deck, replacing flat slab
    s.box(-0.6,4.3,3.4,5.5,0.0,0.35,mat='trim')  # porch deck
    s.roof_shed_v(-0.6,4.3,3.4,5.5,3.75,3.15,over=0.25,mat='roof')
    s.box(-0.85,4.55,5.55,5.75,2.95,3.2,mat='trim')  # porch fascia beam
    # openings/features
    W(((-4.3,3.4),(4.3,3.4)),[0.18,0.82],1.0,1.1,3.0); W(((-4.3,3.4),(4.3,3.4)),[0.18,0.5,0.82],1.0,3.9,5.5)
    W(((-4.3,3.4),(4.3,3.4)),[0.5],1.15,0,2.9,'door')
    for seg in [((-4.3,-3.4),(-4.3,3.4)),((4.3,3.4),(4.3,-3.4))]:
        W(seg,[0.3,0.7],1.0,1.1,3.0); W(seg,[0.3,0.7],1.0,3.9,5.5)
    W(((3.6,-5.7),(-3.6,-5.7)),[0.3,0.7],1.0,1.0,2.9)
    # materials/refinement
    for u in (-0.4,1.2,2.8,4.1): s.column(u,5.35,0.35,3.05,r=0.14)
    s.column(-0.4,3.7,0.35,3.55,r=0.14)
    s.rail(((-0.5,5.4),(4.2,5.4)),0.35,1.15,n=10)
    s.rail(((-0.5,5.4),(-0.5,3.6)),0.35,1.15,n=4)
    # end chimneys (fireplace each room); capped 8.75, just above 8.4 ridge = TOTAL
    s.chimney(-3.9,0,7.2,8.75,w=0.85); s.chimney(3.9,0,7.2,8.75,w=0.85)
    # rear loft opening: loft documented, opening position inferred (labelled)
    W(((3.6,-5.7),(3.6,-3.4)),[0.5],0.8,4.55,5.35)  # in rear-wing gable end
    s.steps(((-4.3,3.4),(4.3,3.4)),0.5,w=1.8,top=0.35,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.9/total 8.4 from 2 stories+gable/photo; Overture height 4.62 not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
