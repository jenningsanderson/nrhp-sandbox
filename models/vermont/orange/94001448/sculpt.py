#!/usr/bin/env python3
"""Ely Boston & Maine Railroad Depot (94001448), Fairlee, Orange County, VT.
Evidence: Ely Boston & Maine Depot c.1900, partially two-story wood frame clapboard, 24x75ft parallel to rails, two-story bay window track side projects 3ft x 9.5ft wide, main roof 9/12 ridge parallel tracks, single-story freight house roof 3/12, wide freight overhang open soffits, 2/1 sash (bay 2/2), four freight sliding doors with 10-light transoms, stock doors (Sec.7). Photos 1-3 viewed: 2-story north end, freight south low, trackside bay+awnings.
Match: REASSIGNED to named 'Ely Boston & Maine Railroad Depot' a6d5f28b score 25.0 dist 72.5m; top e9e8ce4e (35.3, 4.7m, 1430m2 diamond) explicitly rejected as oversize rail-yard ML blob; d8909f85 (36.5m, 149m2) rejected - unnamed, shape/axis inconsistent with rail-parallel 24x75ft depot.
Footprint problem: partial footprint: named outline 62m2 covers only part of documented 24x75ft (167m2) depot; full documented building modelled rooted at named footprint anchor, extending beyond outline - held.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -31.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='94001448'; NAME='Ely Boston & Maine Railroad Depot'; GERS='a6d5f28b-a039-4e80-9d4e-3bb04574d636'
ANG=-31.0; EAVE=6.2; TOTAL=9.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.32, 0.33, 0.36]; ACCENT=[0.4, 0.36, 0.32]; TEXTURE='clapboard'
ANCHOR=(-72.178257575, 43.873143175)
FOOTPRINTS=[
 {'gersId': 'a6d5f28b-a039-4e80-9d4e-3bb04574d636', 'version': 1, 'outline': [[-72.1781926, 43.8731695], [-72.1782569, 43.8731969], [-72.1783226, 43.8731169], [-72.1782582, 43.8730894], [-72.1781926, 43.8731695]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('01030000000100000005000000e958ef81670b52c0ae2ea704c4ef454053f2a08f680b52c0fb3b80eac4ef4540d0c831a3690b52c0de8a694bc2ef45409bcf1495680b52c0fcbdb964c1ef4540e958ef81670b52c0ae2ea704c4ef4540',-72.178257575,43.873143175)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.65,3.65,-0.5,11.45,0,6.2)
    s.roof_gable(-3.65,3.65,-0.5,11.45,6.2,9.2,axis="v",over=0.45)
    s.walls(-3.65,3.65,-11.45,-0.5,0,3.6)
    s.roof_gable(-3.65,3.65,-11.45,-0.5,3.6,5.2,axis="v",over=0.85)  # broad 30in freight overhang
    s.walls(-4.55,-3.65,4.7,7.6,0,5.6)
    for v in (-10,-4.2,-1.2):
        s.win(((-3.65,11.45),(-3.65,-0.5)),(v+11.45)/11.95,1.05,1.05,3.25); s.win(((-3.65,11.45),(-3.65,-0.5)),(v+11.45)/11.95,1.05,3.85,5.85)
    s.win(((-4.55,7.6),(-4.55,4.7)),0.5,1.9,0.9,2.9)  # two-story bay, lower sash
    s.win(((-4.55,7.6),(-4.55,4.7)),0.5,1.9,3.45,5.35)  # two-story bay, upper sash
    s.box(-4.62,-4.48,4.95,7.35,2.9,3.45,mat="wall")  # bay spandrel between stories
    for v in (4.7,7.6):  # bay side lights (thin panels; centroid-normal win() would face inward here)
        s.box(-4.38,-3.82,v-0.07,v+0.07,0.95,2.85,mat="accent"); s.box(-4.38,-3.82,v-0.07,v+0.07,3.5,5.3,mat="accent")
    s.win(((-3.65,11.45),(3.65,11.45)),0.5,1.15,3.85,5.85); s.win(((-3.65,11.45),(3.65,11.45)),0.72,1.05,1.05,3.25)
    s.win(((-3.65,11.45),(3.65,11.45)),0.28,1.1,0.15,2.65,"door")
    for v in (-9.5,-6,-2.5):
        s.win(((3.65,11.45),(3.65,-0.5)),(v+11.45)/11.95,1.05,1.05,3.25); s.win(((3.65,11.45),(3.65,-0.5)),(v+11.45)/11.95,1.05,3.85,5.85)
    for v in (3.2,8.6):
        s.win(((-3.65,-0.5),(-3.65,-11.45)),(v-0.5)/10.95,2.0,0.15,2.75,"door"); s.win(((3.65,-0.5),(3.65,-11.45)),(v-0.5)/10.95,2.0,0.15,2.75,"door")
        s.win(((-3.65,-0.5),(-3.65,-11.45)),(v-0.5)/10.95,1.7,2.85,3.45)  # 10-light transom, track side
        s.win(((3.65,-0.5),(3.65,-11.45)),(v-0.5)/10.95,1.7,2.85,3.45)  # 10-light transom, far side
    s.win(((-3.65,-11.45),(3.65,-11.45)),0.35,1.05,1.05,2.9); s.win(((-3.65,-11.45),(3.65,-11.45)),0.7,1.05,1.05,2.9)
    s.steps(((-3.65,11.45),(3.65,11.45)),0.28,w=1.7,top=0.45,n=3)
    s.band(-3.65,3.65,-11.45,11.45,0,0.45,mat="accent",off=0.05)
    s.band(-3.65,3.65,-0.5,11.45,5.85,6.2,mat="trim",off=0.11)
    s.roof_shed_u(-4.55,-3.65,4.7,7.6,5.95,5.6)
    for v in (-10,-1.2): s.box(-4.35,-3.6,-v-0.85,-v+0.85,3.45,3.68,mat="roof")
    for x in (-4.15,4.15):  # exposed rafter tails, open freight soffits
        for i in range(9): s.box(x-0.5,x+0.5,-11.0+i*1.25,-10.82+i*1.25,3.32,3.52,mat="accent")
    for tt in (0.5,0.92):  # stock/pass doors beside freight doors, track side
        s.win(((-3.65,-0.5),(-3.65,-11.45)),tt,1.0,0.15,2.5,"door")
    s.box(-5.05,-3.65,-11.45,1.0,0,0.42,mat="accent")  # trackside loading dock platform
    s.chimney(0,8.8,7.9,9.7,w=0.65,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story portion eave 6.2m ridge 9.2m (9/12), freight house eave 3.6m ridge 5.2m (3/12); Overture height 4.8m on partial footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
