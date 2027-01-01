#!/usr/bin/env python3
"""Smith--Nelson Hotel (01000305), 118 S. Main St., Reidsville.
Evidence: 1908 two-story wood-frame weatherboard Georgian-type hotel, hipped roof with center gables, interior corbeled chimneys, two-story rear ell, single 2/2 double-hung windows, wrap-around porch (main+east) Folk Victorian turned posts/brackets/balusters; front central entry+sidelights flanked by windows, 2nd floor central double window flanked by two each side; east/rear/west window counts per Section 7; 1950s one-story kitchen ell. Photo 1 viewed.
MATCH: chosen GERS 033a559e-721c-4ce5-a6e7-6bafd2a6584e v2, score 115.0, dist 0.0m, area 298.7m2. Margin 97.7 over next candidate; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Smith-Nelson Hotel'"]; name=Smith-Nelson Hotel.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=19.2m at 140.8deg, v=15.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Footprint is main rectangle (porch/ell inside it) so blocks scaled; porch side assumed east=+u; dormer stands for center gable."""
import math, sys
from pathlib import Path
REF="01000305"; NAME="Smith--Nelson Hotel"; GERS="033a559e-721c-4ce5-a6e7-6bafd2a6584e"
ANG=140.79; EAVE=6.9; TOTAL=9.8; W=19.17; D=15.58
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.44, 0.45, 0.47, 1]; ACCENT=[0.24, 0.28, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-82.11664405,32.08579960)
FOOTPRINTS=[{'gersId': '033a559e-721c-4ce5-a6e7-6bafd2a6584e', 'version': 2, 'outline': [[-82.1166184, 32.0856905], [-82.1165127, 32.0857994], [-82.1166697, 32.0859087], [-82.1167754, 32.0857998], [-82.1166184, 32.0856905]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000288705ad768754c0f88903e8f70a40406504aff1748754c01a828879fb0a4040c97b3084778754c08f78680eff0a40408cfe863f798754c06d80e37cfb0a4040288705ad768754c0f88903e8f70a4040",-82.11664405,32.08579960)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: main block inset so wrap porch sits inside rectangle footprint
    s.walls(-W2,W2-2.3,-D2*0.25,D2-2.3,0,EAVE); s.walls(-W*0.30,W*0.30,-D2,-D2*0.25,0,EAVE); s.walls(-W2,-W*0.30,-D2,-D2*0.55,0,3.4)
    s.roof_hip(-W2,W2-2.3,-D2*0.25,D2-2.3,EAVE,TOTAL,3.0,over=0.5); s.roof_hip(-W*0.30,W*0.30,-D2,-D2*0.25,EAVE,TOTAL-0.5,2.2,over=0.4)
    # Stage 2: openings/features
    Fm=((-W2,D2-2.3),(W2-2.3,D2-2.3))
    s.win(Fm,0.5,1.7,0.2,3.1,'door')
    for t in (0.14,0.30,0.70,0.86): s.win(Fm,t,1.0,1.15,3.05); s.win(Fm,t,1.0,4.35,6.25)
    s.win(Fm,0.5,1.9,4.35,6.25)
    Wm=((-W2,-D2*0.25),(-W2,D2-2.3))  # west: 4 per floor
    for t in (0.14,0.38,0.62,0.86): s.win(Wm,t,1.0,1.15,3.05); s.win(Wm,t,1.0,4.35,6.25)
    Em=((W2-2.3,D2-2.3),(W2-2.3,-D2*0.25))  # east main: doors flanked by windows
    s.win(Em,0.5,1.1,0.2,3.05,'door'); s.win(Em,0.18,1.0,1.15,3.05); s.win(Em,0.82,1.0,1.15,3.05)
    s.win(Em,0.5,1.1,3.6,6.25,'door'); s.win(Em,0.18,1.0,4.35,6.25); s.win(Em,0.82,1.0,4.35,6.25)
    Bk2=((-W*0.30,-D2),(W*0.30,-D2))  # rear: 2 per floor, on rear-ell wall
    for t in (0.3,0.7): s.win(Bk2,t,1.0,1.15,3.05); s.win(Bk2,t,1.0,4.35,6.25)
    # Stage 3: materials/refinement
    # two-story porch: lower + upper tiers (posts, rails, brackets, top slab) front and east, inside footprint
    for z0,z1 in ((0,0.32),(3.35,3.55),(6.7,6.92)):
        s.box(-W2,W2,D2-2.3,D2,z0,z1,mat='trim'); s.box(W2-2.3,W2,-D2*0.25,D2,z0,z1,mat='trim')
    for u in (-W2+0.4,-W*0.25,-1.15,W*0.15,W2-0.4):
        s.column(u,D2-0.25,0.3,3.35,0.11); s.column(u,D2-0.25,3.55,6.7,0.11)
    for v in (-D2*0.1,D2*0.35,D2-0.25):
        s.column(W2-0.25,v,0.3,3.35,0.11); s.column(W2-0.25,v,3.55,6.7,0.11)
    s.rail(((-W2,D2-0.12),(W2,D2-0.12)),0.35,1.15,n=18); s.rail(((-W2,D2-0.12),(W2,D2-0.12)),3.6,4.4,n=18)
    s.rail(((W2-0.12,-D2*0.25),(W2-0.12,D2)),3.6,4.4,n=10)
    s.brackets(((-W2,D2-0.1),(W2,D2-0.1)),3.35,n=12); s.brackets(((-W2,D2-0.1),(W2,D2-0.1)),6.7,n=12)
    s.dormer(-1.15,D2-2.7,'N',EAVE+0.55,w=2.6,h=1.7,depth=2.0)
    s.chimney(-W*0.32,D2*0.2,EAVE+0.7,TOTAL+0.55,0.8); s.chimney(W*0.16,D2*0.2,EAVE+0.7,TOTAL+0.55,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.8m from stories + nomination/photo proportion; Overture height 7.208944320678711 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
