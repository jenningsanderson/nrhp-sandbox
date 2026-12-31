#!/usr/bin/env python3
"""Clark House (13000453), Goodrich, Sheridan County, ND.
Evidence: 1901 Colonial Revival pressed-concrete-block house, cross gambrel roof, wood fishscale shingles under eaves, concrete sills/lintels, stone foundation.
Evidence: East facade: full porch on four rough concrete-block columns, knee wall patterned blocks, large single-pane window with stained-glass transom south of centre, door north, pair of 1/1 above porch, triangular pediment with diamond window.
Evidence: South: one-story bay with stained transom, skirt roof, pair of 16/1 windows with rosette/starburst, fishscale; north/west 1/1 windows, rear shed addition. Photos: tan block, bright blue trim/roof edges, brown gambrel.
Match: Reassigned to local nearest 15e7a449 (53.4m, 14.6x7.9m, long axis 71deg matching angled lot SW-NE in Section 7); nd-matches candidates 268m+ rejected as wrong blocks. Identity not confirmed by name/address, flagged.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 71.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="13000453"; NAME="Clark House"; GERS="15e7a449-eb08-4b9e-8b15-4e625f8a6c4e"
ANG=71.1; EAVE=5.2; TOTAL=8.6
WALL=[0.76, 0.68, 0.55]; ROOF=[0.32, 0.2, 0.16]; ACCENT=[0.25, 0.5, 0.65]; TEXTURE="ashlar"
ANCHOR=(-100.12654, 47.476322775)
FOOTPRINTS=[
 {'gersId': '15e7a449-eb08-4b9e-8b15-4e625f8a6c4e', 'version': 1, 'outline': [[-100.126459, 47.4763739], [-100.1265581, 47.4763966], [-100.126621, 47.4762717], [-100.1265219, 47.4762489], [-100.126459, 47.4763739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003b527de7170859c08095e8d1f9bc4740cf222587190859c07a765490fabc4740287ff78e1a0859c052c19778f6bc474094ae4fef180859c0c42055b9f5bc47403b527de7170859c08095e8d1f9bc4740",-100.12654,47.476322775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-5.2,5.2,-3.9,3.9,0,5.2)
    s.roof_gable(-5.2,5.2,-3.9,3.9,5.2,8.6,axis="u",over=0.5)
    s.roof_gable(-5.2,5.2,-3.9,3.9,5.2,8.15,axis="v",over=0.5)
    s.box(-4.6,4.6,-6.3,-3.9,0.55,0.85,mat="trim")
    s.walls(5.2,7.3,0.2,3.9,0,3.1); s.roof_shed_u(5.2,7.3,0.2,3.9,3.45,3.05,over=0.3)
    s.band(-5.2,5.2,-3.9,3.9,0,0.65,mat="trim",off=0.05)  # stone foundation (stage-5)

    s.win(((-5.2,-3.9),(5.2,-3.9)),0.38,1.9,1.25,3.55); s.win(((-5.2,-3.9),(5.2,-3.9)),0.38,1.9,3.65,4.35)
    s.win(((-5.2,-3.9),(5.2,-3.9)),0.72,1.1,0.85,3.25,"door")
    for u in (-1.0,1.0): s.win(((-5.2,-3.9),(5.2,-3.9)),(u+5.2)/10.4,0.95,5.65,7.15)
    s.win(((-5.2,-3.9),(-5.2,3.9)),0.5,1.8,1.25,3.55)
    for v in (-1.15,1.15): s.win(((-5.2,-3.9),(-5.2,3.9)),(v+3.9)/7.8,0.9,5.7,7.2)
    for u in (-2.8,0.6,3.4): s.win(((5.2,3.9),(-5.2,3.9)),(5.2-u)/10.4,1.0,1.7,3.7)
    for u in (-2.6,2.4): s.win(((5.2,3.9),(-5.2,3.9)),(5.2-u)/10.4,0.95,5.7,7.1)
    s.win(((5.2,-3.9),(5.2,3.9)),0.35,1.0,1.7,3.6)

    for u in (-4.3,-1.45,1.45,4.3): s.column(u,-6.0,0.85,3.55,r=0.24,mat="wall")
    s.roof_shed_v(-4.8,4.8,-6.5,-3.7,3.55,4.35,over=0.25)
    s.box(-4.6,4.6,-6.35,-6.05,0.85,1.75,mat="wall")
    for u in (-3.6,-2.2,-0.8,0.8,2.2,3.6): s.box(u-0.28,u+0.28,-6.42,-6.0,1.02,1.58,mat="wall")
    s.band(-5.2,5.2,-3.9,3.9,4.85,5.2,mat="accent",off=0.1)  # blue trim band only
    s.win(((-5.2,-3.9),(5.2,-3.9)),0.5,0.62,7.35,8.05,"disc")
    s.steps(((-5.2,-6.3),(5.2,-6.3)),0.72,w=1.7,top=0.85,n=4)
    for u,v in ((-5.2,-3.9),(-5.2,3.9),(5.2,-3.9),(5.2,3.9)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.65,5.2,mat="trim")
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    s.walls(-6.7,-5.2,-1.7,1.7,0,3.0)                       # south one-storey bay
    s.roof_shed_u(-6.7,-5.2,-1.7,1.7,3.35,3.0,over=0.3)
    s.win(((-6.7,-1.7),(-6.7,1.7)),0.5,1.9,0.9,2.45)
    s.win(((-6.7,-1.7),(-6.7,1.7)),0.5,1.9,2.55,2.95,"rect","accent")  # stained transom
    for v in (-1.15,1.15):
        s.win(((-6.7,-1.7),(-5.2,-1.7)) if v<0 else ((-5.2,1.7),(-6.7,1.7)),0.5,0.85,1.05,2.6)
    s.box(-0.42,0.42,-4.08,-3.9,7.15,8.25,mat="accent")      # diamond pediment window frame
    s.win(((-5.2,-3.9),(5.2,-3.9)),0.5,0.55,7.35,8.05,"disc")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/gambrel top 8.6m from photos (2 stories+porch).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
