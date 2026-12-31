#!/usr/bin/env python3
"""McWhorter, Port and Helen, House (100001400) — NPS Text PDF Section 7 read; Photos PDF not digitized, exterior photos embedded in Text PDF viewed (west facade, SW porch, south/rear). Two-story wood-frame Queen Anne free-classic, cross-gabled roof, half-hipped front (SW) porch on Tuscan columns, half-hipped one-story rear (east) component, stone basement, narrow clapboard pale yellow with brown trim, shingled gables (greenish), brick chimney in front-gable ridge, facade west: cottage+ox-eye windows under porch, cottage north, arched gable window; north bumped-out 2nd-floor bay on brackets. Match: Top candidate accepted: point-in-footprint, score 90.0, 12.5x11.8 m roughly rectangular footprint at SE corner of N Broadway/5th as described; Overture height 5.45 m below ridge (eave-ish). Held pending judge."""
FOOTPRINTS=[
 {'gersId': 'ae0a9c69-27f4-4c44-abfa-956d8fdf4e7b', 'version': 4, 'outline': [[-98.9884036, 44.5203808], [-98.9882491, 44.5203829], [-98.9882518, 44.520488], [-98.9884063, 44.520486], [-98.9884036, 44.5203808]]},
]
import sys
from pathlib import Path
REF="100001400"; NAME="McWhorter, Port and Helen, House"
GERS="ae0a9c69-27f4-4c44-abfa-956d8fdf4e7b"
ANG=0; EAVE=6.3; TOTAL=9.3
WALL=[0.82, 0.72, 0.48, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.3, 0.22, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-98.9883277, 44.520434425)
WKB="01030000000100000005000000ea4f2c0142bf58c0b0bb8ad69b4246404b3327793fbf58c0e67228e89b424640a44d7a843fbf58c0f0facc599f424640436a7f0c42bf58c04f0306499f424640ea4f2c0142bf58c0b0bb8ad69b424640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local metres: u=east, v=north about footprint ring vertex-mean anchor.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)

    s.prism([(-6.1,-5.8),(2.6,-5.8),(2.6,5.8),(-6.1,5.8)],0,EAVE,mat="wall")  # main 2-story block
    s.roof_gable(-6.1,2.6,-5.8,5.8,EAVE,TOTAL,axis="u",over=0.45)  # front (west) gable, ridge E-W
    s.roof_gable(-4.6,0.6,-5.8,5.8,EAVE,8.9,axis="v",over=0.4)  # cross gable N-S
    s.prism([(2.6,-4.6),(6.1,-4.6),(6.1,3.4),(2.6,3.4)],0,3.4,mat="wall")  # one-story rear component
    s.roof_hip(2.6,6.1,-4.6,3.4,3.4,5.0,1.6,over=0.35)
    if stage<2: return s
    # SW front porch: deck, Tuscan columns, half-hip roof, railing
    s.box(-6.7,-2.2,-6.6,-2.4,0,0.85,"trim")
    for u,v in ((-6.45,-6.35),(-6.45,-2.65),(-2.45,-6.35)): s.column(u,v,0.85,3.55,r=0.13)
    s.roof_hip(-6.85,-2.05,-6.75,-2.25,3.55,5.15,1.5,over=0.15)
    s.rail(((-6.45,-6.35),(-2.45,-6.35)),0.85,1.75,n=10); s.rail(((-6.45,-6.35),(-6.45,-2.65)),0.85,1.75,n=8)
    s.steps(((-6.7,-2.4),(-2.2,-2.4)),0.25,w=1.6,top=0.85,n=4)
    W=((-6.1,5.8),(-6.1,-5.8))
    s.win(W,0.78,1.5,1.15,2.9)  # cottage under porch
    s.win(W,0.62,0.85,1.5,2.35,"disc")  # ox-eye
    s.win(W,0.28,1.5,1.15,2.9)  # cottage north of porch
    s.win(W,0.68,0.8,4.3,5.2); s.win(W,0.3,0.95,4.15,5.85); s.win(W,0.48,0.95,4.15,5.85)
    s.win(W,0.39,0.9,6.7,8.1,"arch")  # arched gable window
    s.win(((-6.1,-2.4),(-2.2,-2.4)),0.5,1.05,0.9,3.15,"door")  # front door under porch (south wall)
    S=((2.6,-5.8),(-6.1,-5.8)); N=((-6.1,5.8),(2.6,5.8)); E=((6.1,-4.6),(6.1,3.4))
    s.win(S,0.45,0.95,1.2,2.95); s.win(S,0.45,0.95,4.15,5.85); s.win(S,0.45,0.85,6.8,7.9)  # south gable stack
    for t in (0.25,0.5,0.75): s.win(N,t,0.95,1.2,2.95)
    s.box(-3.4,-0.6,5.8,6.25,3.9,6.0,"wall")  # north bumped-out bay
    s.win(((-3.4,6.25),(-0.6,6.25)),0.32,0.9,4.15,5.85); s.win(((-3.4,6.25),(-0.6,6.25)),0.68,0.9,4.15,5.85)
    s.win(N,0.5,0.85,6.8,7.9)
    for t in (0.3,0.7): s.win(E,t,0.95,1.2,2.8)
    s.chimney(-1.8,0,8.6,10.0,w=0.8,mat="accent")
    if stage<3: return s
    s.band(-6.1,6.1,-5.8,5.8,0,0.8,mat="trim",off=0.05)  # stone basement
    s.band(-6.1,2.6,-5.8,5.8,3.35,3.55,mat="accent",off=0.06)  # floor trim band
    s.band(-6.1,2.6,-5.8,5.8,6.05,6.3,mat="accent",off=0.07)  # cornice
    for u,v in ((-6.1,-5.8),(-6.1,5.8),(2.6,5.8)): s.box(u-0.13,u+0.13,v-0.13,v+0.13,0,EAVE,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights: Pale-yellow two-story cross-gabled house (eave 6.3, ridge 9.3 m), SW half-hip porch, east one-story rear wing, chimney, ox-eye window. Held pending independent judge.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"heldReason":"pending independent judge; Cross-gable split inside rectangular footprint inferred from photos/text; rear depot placed 1988 not modelled."}))
