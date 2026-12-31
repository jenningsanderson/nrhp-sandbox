#!/usr/bin/env python3
"""Swan Land and Cattle Company Headquarters (66000760) - GENERAL STORE modelled. Evidence: nomination Section 7 + 1975 photos viewed. Complex of 4 buildings in N-S row facing east: general store (1913, northernmost, 52x90 ft, white clapboard, black corner boards, heavy plank porch across main facade, red asphalt gable roof, 3 chimneys, shed dormer in loft), manager's house, 1918 office, red barn. Match decision: candidate 7c9eccf8 (430.8 m2, northernmost/westernmost in polygon) = general store: 52x90 ft = 434 m2, span 29x21 m vs 27.4x15.8 m + porch/skew. Other candidates are the other complex buildings/smaller structures; modelled building only per SKILL, rest flagged. u east (front east), v north.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '7c9eccf8-fa70-4f2a-8984-ceea8710e798', 'version': 2, 'outline': [[-104.819594, 41.754473], [-104.819583, 41.754521], [-104.819337, 41.754489], [-104.819304, 41.754627], [-104.819611, 41.754667], [-104.819655, 41.754481], [-104.819594, 41.754473]]},
]
import math, sys
from pathlib import Path
REF="66000760"; NAME="Swan Land and Cattle Company Headquarters"
GERS="7c9eccf8-fa70-4f2a-8984-ceea8710e798"
ANG=0; EAVE=5.6; TOTAL=10.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.48, 0.24, 0.2, 1]; ACCENT=[0.12, 0.12, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-104.81951399999998,41.754543)
WKB="01030000000100000007000000dc7f643a74345ac0855b3e9292e04440e256410c74345ac09692e52494e04440c7d9740470345ac08b18761893e04440d95e0b7a6f345ac0dcd6169e97e04440471cb28174345ac06a2fa2ed98e044402fc03e3a75345ac0083a5ad592e04440dc7f643a74345ac0855b3e9292e04440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Store eave 5.6 m, gable ridge 8.6 m, chimneys 10.2 m (stage-5 raised) (photo proportion; 52x90 ft documented plan).')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(1.5,2.4)
    # STAGE1 massing: general store (1913), documented 52x90 ft, white
    # clapboard, facing east. Stage 5: walls regularised to the documented
    # rectangle (front 15.8 m = 52 ft; depth 25 m + porch = ~90 ft) inside
    # the skewed ML outline - skewed polygon walls poked through the
    # rectangular roof, breaking gable ends (judge stage 3). Anchor and
    # general-store assignment remain unverified/coordinator items.
    s.walls(-11,14,-5.5,10.3,0,5.6)
    s.roof_gable(-11,14,-5.5,10.3,5.6,8.6,axis="u",over=0.35)  # closed gable ends
    # Heavy wood-plank porch across east facade, modelled INTACT as built
    # (Section 7: badly decayed in 1975 - condition choice stated here and
    # in README). One-plane shed roof (was red shards), beam, thick posts.
    s.B.roof_quad("roof",(s.T(13.9,-5.7),5.05),(s.T(13.9,10.5),5.05),
                  (s.T(17.7,10.5),4.25),(s.T(17.7,-5.7),4.25))
    s.box(17.35,17.75,-5.7,10.5,3.85,4.28,"accent")         # porch beam/fascia (black)
    for v in (-5.0,-1.2,2.4,6.0,9.8):
        s.column(17.45,v,0.35,3.9,r=0.19,mat="accent")      # heavy porch posts
    s.box(13.9,17.7,-5.7,10.5,0,0.35,"trim")                # plank porch deck
    for u in (-7,2,11): s.chimney(u,2.4,7.8,10.2,w=0.95,mat="accent")  # 3 chimneys piercing ridge, raised stage 5
    # STAGE2 openings/features (ESTIMATED - no close store photo in set;
    # regular storefront rhythm under porch, labelled in README)
    for v in (-3.0,2.4,7.8): s.win(((14,v-0.85),(14,v+0.85)),0.5,1.5,0.35,3.3,"door")
    for v in (-0.3,5.1): s.win(((14,v-1.1),(14,v+1.1)),0.5,2.0,1.0,3.4)
    s.win(((14,1.75),(14,3.05)),0.5,1.15,6.1,7.35)  # east gable loft window (estimated)
    for u in (-7,-1,5,11):
        s.win(((u-0.75,-5.5),(u+0.75,-5.5)),0.5,1.3,1.4,3.6)
        s.win(((u+0.75,10.3),(u-0.75,10.3)),0.5,1.3,1.4,3.6)
    # Shed-roof loft dormer on north slope (stage 5: shed form, was a
    # small gable dormer): box cheeks, sloped shed cap, three lights.
    s.box(2.6,7.4,6.2,9.1,6.0,7.55,"wall")
    s.B.roof_quad("roof",(s.T(2.4,6.0),7.95),(s.T(7.6,6.0),7.95),
                  (s.T(7.6,9.35),7.45),(s.T(2.4,9.35),7.45))
    for u in (3.6,5.0,6.4):
        s.win(((u+0.45,9.1),(u-0.45,9.1)),0.5,0.8,6.35,7.3)
    # STAGE3/5 materials: continuous black corner boards + eave fascia,
    # clapboard shadow-course bands, foundation plinth.
    for (u,v) in ((14,-5.5),(14,10.3),(-11,-5.5),(-11,10.3)):
        s.box(u-0.2,u+0.2,v-0.2,v+0.2,0,5.6,"accent")       # black corner boards
    s.band(-11,14,-5.5,10.3,5.32,5.66,mat="accent",off=0.14)  # black eave fascia
    for h in (1.1,2.0,2.9,3.8,4.7):
        s.band(-11,14,-5.5,10.3,h,h+0.07,mat="trim",off=0.025)  # clapboard courses
    s.band(-11,14,-5.5,10.3,0,0.5,mat="trim",off=0.08)      # foundation plinth
    return s

if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 judge fixes applied, pending independent re-judge; WEAK identity (general store by size/position convergence), other 3 contributing buildings unmodelled, anchor unverified - coordinator rematch/complex decision'}))
