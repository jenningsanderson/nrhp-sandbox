#!/usr/bin/env python3
"""The Stone House, 142 SR Buffalo Creek Rd, Wyarno (100008015).
Evidence: NPS Text/Photos NOT digitized (placeholder returned). Substitute
labelled evidence: Sheridan Community Land Trust Stone House page -
1898 native-stone Foursquare Classical Revival house, symmetrical facade,
hipped roof with dormers, center-hall plan; contributing 1922 Lunch House,
small wood-frame gable-roof one-room building. No substitute photo of the
house was obtained, so fenestration/porch are typological and flagged.
Match: top candidate 3696f0d3 (21.3x13.3 m rotated ML rectangle SW) is
too large/long for a Foursquare house and is left as an unmodelled
agricultural building; reassigned (flagged) to 02e4e787 v4, 14.1x13.3 m,
Overture height 6.07 m, near-square plan matching Foursquare form.
Lunch House modelled as second footprint 76981bd0 v4 (7.8x7.6 m, SE).
footprintProblem: house footprint has a SE notch (porch/ell, provisional);
facade orientation (modelled south) is unverified. Anchor = house
footprint ring vertex-mean. No arguments; no generator/photo textures.
Stage 5 (HELD, pending re-judge): unevidenced porch/quoins/belt course
and east dormer removed; one centred south dormer kept (dormers are
documented, placement provisional); Lunch House recoloured pale
wood-frame (colour provisional), openings reduced. Identity, SE notch
and orientation remain unsure-match/provisional."""
FOOTPRINTS=[{'gersId':'02e4e787-ec70-47b4-96e5-3096d6f7b6aa','version':4,'outline':[[-106.6907256,44.7915904],[-106.6907208,44.7914735],[-106.6906217,44.7914756],[-106.6906227,44.7915003],[-106.6905476,44.7915018],[-106.6905514,44.7915939],[-106.6907256,44.7915904]]},
{'gersId':'76981bd0-5c43-4994-a0b8-a68ab0034642','version':4,'outline':[[-106.69048,44.7913812],[-106.690475,44.7913159],[-106.6903814,44.7913194],[-106.6903864,44.7913848],[-106.69048,44.7913812]]}]
import sys
from pathlib import Path
REF="100008015"; NAME="Stone House, The"; GERS="02e4e787-ec70-47b4-96e5-3096d6f7b6aa"
EAVE=6.1; TOTAL=9.6
WALL=[0.66,0.58,0.47,1]; ROOF=[0.36,0.33,0.30,1]; ACCENT=[0.26,0.33,0.38,1]; TEXTURE="stone"
ANCHOR=(-106.69063163333334,44.79152258333334)
WKB="01030000000100000007000000a3a025d934ac5ac0ede98fd552654640afaa03c534ac5ac04913ef004f6546401bda5b2533ac5ac07eca8c124f65464004988d2933ac5ac019a3bfe14f65464034958fee31ac5ac0d1dc54ee4f65464040cd7ffe31ac5ac0471becf252654640a3a025d934ac5ac0ede98fd552654640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(0)
# House u -7.4..6.6, v -5.4..7.9. Lunch House centre offset (+15.9,-19.0).
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-0.4,1.2)
    # Stage 1: two-story stone Foursquare block + hip roof; Lunch House.
    s.walls(-7.2,6.4,-5.2,7.7,0,6.1)
    s.roof_hip(-7.2,6.4,-5.2,7.7,6.1,9.3,6.4,over=0.5)
    s.band(-7.2,6.4,-5.2,7.7,0,0.5,mat="trim",off=0.05)      # stone foundation
    s.B.c=s.T(15.9,-19.0)
    s.walls(12.2,19.6,-22.6,-15.4,0,2.7,mat="trim")        # Lunch House pale wood frame (colour provisional)
    s.roof_gable(12.2,19.6,-22.6,-15.4,2.7,4.6,axis="u",over=0.35,gable="trim")
    s.B.c=s.T(-0.4,1.2)
    # Symmetrical south facade: centre door, paired windows both floors.
    s.win(((-7.2,-5.2),(6.4,-5.2)),0.5,1.3,0.5,2.9,"door")
    for t in (0.18,0.82):
        s.win(((-7.2,-5.2),(6.4,-5.2)),t,1.4,1.2,2.9)
        s.win(((-7.2,-5.2),(6.4,-5.2)),t,1.4,3.9,5.6)
    s.win(((-7.2,-5.2),(6.4,-5.2)),0.5,1.2,3.9,5.6)
    for seg in (((6.4,-5.2),(6.4,7.7)),((-7.2,7.7),(-7.2,-5.2)),((6.4,7.7),(-7.2,7.7))):
        for t in (0.28,0.72):
            s.win(seg,t,1.3,1.2,2.9); s.win(seg,t,1.3,3.9,5.6)
    # One centred south dormer only: dormers documented, count/placement
    # provisional. Stone chimneys (fireplaces documented).
    s.walls(-1.5,0.7,-5.1,-2.9,6.3,7.9)                     # dormer block
    s.roof_gable(-1.5,0.7,-5.1,-2.9,7.9,8.6,axis="v",over=0.15)
    s.win(((-1.5,-5.1),(0.7,-5.1)),0.5,1.1,6.55,7.65)
    s.chimney(-4.5,4.5,7.5,9.6,0.7,"wall"); s.chimney(3.5,4.5,7.5,9.6,0.7,"wall")
    s.B.c=s.T(15.9,-19.0)
    s.win(((12.2,-22.6),(19.6,-22.6)),0.5,1.0,0.2,2.3,"door")
    s.win(((12.2,-22.6),(19.6,-22.6)),0.2,1.0,1.1,2.2)
    s.B.c=s.T(-0.4,1.2)
    s.band(-7.2,6.4,-5.2,7.7,5.85,6.1,mat="trim",off=0.08)   # eave cornice only
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Native stone walls, dark hip roof, one centred dormer (placement provisional), white trim; pale wood-frame Lunch House, gable roof SE. Eave 6.1 m, ridge 9.3 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage5 pending-rejudge; NPS not digitized, unsure-match reassigned footprint; see README"}))
