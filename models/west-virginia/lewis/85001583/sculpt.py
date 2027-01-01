#!/usr/bin/env python3
"""St. Bernard Church and Cemetery (Cty. Rds. 20/6 & 17/2, Camden).
Evidence: St Bernard Church 1909-10, rectangular gable-roofed one-story frame church, two-story entrance/bell tower with three tiers and enclosed louvered belfry, ten pointed-arch stained-glass windows, cove siding, wide corner boards, scroll brackets at shallow eaves, round stained-glass window in rear gable, partial return cornices, quarry-face sandstone foundation. Photos: white church, 5 Gothic windows per side, square tower with pyramidal cap and cross at front end.
MATCH: Name-sim 0.67 dist 17.4 m score 39.3, 241.6 m2 21.3x11.4 m (large one-room church; footprint may include tower/porch zone); accepted on name convergence, size flagged.
Frame u at 26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001583"; NAME='St. Bernard Church and Cemetery'; GERS="c18b6796-bf93-49b6-bb38-a73f38c29f2e"
ANG=26; EAVE=5.2; TOTAL=11.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.36, 0.37, 0.38, 1]; ACCENT=[0.3, 0.42, 0.36, 1]; TEXTURE="siding"
ANCHOR=(-80.592850425, 38.9931028)
FOOTPRINTS=[
 {'gersId': 'c18b6796-bf93-49b6-bb38-a73f38c29f2e', 'version': 2, 'outline': [[-80.5927683, 38.9931905], [-80.5929898, 38.9931078], [-80.5929325, 38.9930151], [-80.5927111, 38.9930978], [-80.5927683, 38.9931905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c1a673eaef2554c05419c6dd207f434024777d8bf32554c0853309281e7f4340130f289bf22554c09377691e1b7f43407a9e89faee2554c0625d26d41d7f4340c1a673eaef2554c05419c6dd207f4340",-80.592850425,38.9931028)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): oversize footprint NOT filled -- nave re-rooted
    # to documented/photo proportion (14.0 x 8.4 m nave + 3.0 m tower,
    # centred in the 21.3 x 11.4 m trace; excess flagged in README).
    # Three tower tiers with enclosed louvered belfry, scroll brackets on
    # both eaves, wide corner boards, partial return cornices.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.box(-8.7,8.7,-4.4,4.4,0,0.7,mat='trim')  # sandstone foundation, church only
    s.walls(-8.5,5.5,-4.2,4.2,0.7,5.2)
    s.roof_gable(-8.5,5.5,-4.2,4.2,5.2,8.2,axis='u',over=0.4)
    # tower: tier 1 + tier 2 + inset louvered belfry tier
    s.walls(5.5,8.5,-1.8,1.8,0.7,6.6)
    s.band(5.5,8.5,-1.8,1.8,4.05,4.35,mat='trim',off=0.1)
    s.band(5.5,8.5,-1.8,1.8,6.3,6.6,mat='trim',off=0.1)
    s.walls(5.7,8.3,-1.6,1.6,6.6,8.8)
    for h in (7.0,7.45,7.9,8.35):  # belfry louvers, all faces
        s.box(8.3,8.42,-1.25,1.25,h,h+0.16,mat='accent')
        s.box(5.58,5.7,-1.25,1.25,h,h+0.16,mat='accent')
        s.box(6.05,7.95,1.6,1.72,h,h+0.16,mat='accent')
        s.box(6.05,7.95,-1.72,-1.6,h,h+0.16,mat='accent')
    s.band(5.7,8.3,-1.6,1.6,8.5,8.8,mat='trim',off=0.1)
    s.pyramid(7.0,0,1.75,1.75,8.8,11.0)
    W(((-8.5,4.2),(5.5,4.2)),[0.14,0.32,0.5,0.68,0.86],1.0,1.7,4.7,'gothic')
    W(((5.5,-4.2),(-8.5,-4.2)),[0.14,0.32,0.5,0.68,0.86],1.0,1.7,4.7,'gothic')
    W(((8.5,-1.8),(8.5,1.8)),[0.5],1.25,0.7,3.8,'gothic')
    W(((8.5,-1.8),(8.5,1.8)),[0.5],0.95,4.7,6.2,'gothic')
    W(((-8.5,-4.2),(-8.5,4.2)),[0.5],1.1,5.7,6.8,'disc')  # round rear window
    # wide corner boards (pilaster-like), nave + tower
    for cu,cv in ((-8.5,-4.2),(-8.5,4.2),(5.5,-4.2),(5.5,4.2)):
        s.box(cu-0.22,cu+0.22,cv-0.22,cv+0.22,0.7,5.2,mat='trim')
    for cu,cv in ((5.5,-1.8),(5.5,1.8),(8.5,-1.8),(8.5,1.8)):
        s.box(cu-0.2,cu+0.2,cv-0.2,cv+0.2,0.7,6.6,mat='trim')
    s.band(-8.5,5.5,-4.2,4.2,4.9,5.2,mat='trim',off=0.08)
    s.brackets(((-8.5,4.32),(5.5,4.32)),4.9,n=14)   # scroll brackets, both eaves
    s.brackets(((5.5,-4.32),(-8.5,-4.32)),4.9,n=14)
    # partial return cornices at rear gable
    s.box(-8.72,-8.5,-4.35,-2.6,5.2,5.5,mat='trim')
    s.box(-8.72,-8.5,2.6,4.35,5.2,5.5,mat='trim')
    s.box(6.92,7.08,-0.08,0.08,11.0,11.9,mat='accent')
    s.box(6.7,7.3,-0.08,0.08,11.45,11.6,mat='accent')
    s.steps(((8.5,-1.8),(8.5,1.8)),0.5,w=2.0,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2 m / total 11.0 m from nomination description + photo proportion; Overture height 4.202065467834473 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
