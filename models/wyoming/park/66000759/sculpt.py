#!/usr/bin/env python3
"""Wapiti Ranger Station, Shoshone National Forest, Wapiti (66000759, NHL). Nomination Section 7 read + Photos viewed (1975: long south log front behind split-rail fence, gable end with rear wing): single-story brown log cabin built 1903, originally rectangular, two rear additions make a U-shaped structure, three stone chimneys (one per section), low-pitch gabled roof, rail fence separating it from later Forest Service buildings to the east. Top match candidate fb00c892 v1 accepted (polygon-overlap 1.00, westernmost building, E-W axis facing road south/river north); the named 'Wapiti Ranger Station' candidate fb7292c1 45 m east is a later cluster building. Rectangle outline vs documented U plan = footprintProblem wrong-shape (single value); U modelled inside envelope. No generic generator, no photo textures, no Mapillary needed. Held, pending judge."""
FOOTPRINTS=[
 {'gersId': 'fb00c892-519a-42ba-abb2-ca8b9508a826', 'version': 1, 'outline': [[-109.6141712, 44.4645185], [-109.6144383, 44.4645217], [-109.6144404, 44.4644318], [-109.6141733, 44.4644286], [-109.6141712, 44.4645185]]},
]
import math, sys
from pathlib import Path
REF="66000759"; NAME="Wapiti Ranger Station"
GERS="fb00c892-519a-42ba-abb2-ca8b9508a826"
ANG=0; EAVE=3.0; TOTAL=6.2
WALL=[0.36, 0.25, 0.16, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.14, 0.12, 0.1, 1]; TEXTURE="clapboard"
ANCHOR=(-109.61430580000001, 44.46447515)
WKB="010300000001000000050000004989b8944e675bc088f19a57753b46403bfa04f552675bc023e47272753b4640d6d5d3fd52675bc0781c5080723b4640e464879d4e675bc0dd297865723b46404989b8944e675bc088f19a57753b4640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local metres: envelope x -10.63..10.63, y -5.17..5.17. Documented U:
# original front (south) bar + two rear (north) additions, three stone
# chimneys (nomination Section 7). U modelled inside the rectangle.
def build(stage=3):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-10.63,-5.17),(10.63,-5.17),(10.63,0.6),(-10.63,0.6)],0,EAVE,mat="wall")  # front bar
    s.prism([(-10.63,0.6),(-5.2,0.6),(-5.2,5.17),(-10.63,5.17)],0,EAVE,mat="wall")      # west rear wing
    s.prism([(5.2,0.6),(10.63,0.6),(10.63,5.17),(5.2,5.17)],0,EAVE,mat="wall")         # east rear wing
    s.roof_gable(-10.63,10.63,-5.17,0.6,EAVE,5.0,axis="u",over=0.5)
    s.roof_gable(-10.63,-5.2,0.6,5.17,EAVE,TOTAL,axis="v",over=0.45)
    s.roof_gable(5.2,10.63,0.6,5.17,EAVE,TOTAL,axis="v",over=0.45)
    if stage<2: return s
    S=((10.63,-5.17),(-10.63,-5.17))
    for t in (0.14,0.32,0.68,0.86): s.win(S,t,1.15,1.05,2.55,"rect")  # south log front
    s.win(S,0.5,1.1,0.15,2.55,"door")
    s.win(((-10.63,5.17),(-10.63,-5.17)),0.5,1.1,1.05,2.55,"rect")    # west gable end
    s.win(((10.63,-5.17),(10.63,5.17)),0.5,1.1,1.05,2.55,"rect")      # east gable end
    s.win(((-10.63,5.17),(-5.2,5.17)),0.5,1.5,1.05,2.55,"rect")       # rear wing ends
    s.win(((5.2,5.17),(10.63,5.17)),0.5,1.5,1.05,2.55,"rect")
    s.win(((-5.2,0.6),(-5.2,5.17)),0.5,1.0,1.05,2.5,"rect")           # courtyard faces
    s.win(((5.2,5.17),(5.2,0.6)),0.5,1.0,1.05,2.5,"rect")
    s.win(((5.2,0.6),(-5.2,0.6)),0.5,1.05,0.15,2.5,"door")            # rear door to courtyard
    for u,v in ((-6.5,-2.3),( -7.9,3.2),(7.9,3.2)):                   # three stone chimneys
        s.chimney(u,v,4.2,6.15,w=0.85,mat="trim")
    # Split-rail administrative fence south of cabin (nomination + photos).
    for z in (0.45,0.85):
        s.box(-13,13,-8.6,-8.45,z,z+0.12,"accent")
    for u in range(-13,14,4):
        s.box(u-0.09,u+0.09,-8.62,-8.43,0,1.05,"accent")
    if stage<3: return s
    # Stage 3: log-course bands, corner log ends, stone foundation.
    for z in (0.75,1.5,2.25):
        s.band(-10.63,10.63,-5.17,0.6,z,z+0.12,mat="accent",off=0.05)
        s.band(-10.63,-5.2,0.6,5.17,z,z+0.12,mat="accent",off=0.05)
        s.band(5.2,10.63,0.6,5.17,z,z+0.12,mat="accent",off=0.05)
    s.band(-10.63,10.63,-5.17,5.17,0,0.4,mat="trim",off=0.04)
    for u,v in ((-10.63,-5.17),(10.63,-5.17),(-10.63,5.17),(10.63,5.17)):
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,EAVE,"accent")
    return s

# Stage 5 (judge HELD 2.70 fix): wing gable ridges at front-ridge height
# 5.0 m (6.2 m reserved for chimney tops), wide multi-pane windows centred
# under each wing gable with horizontal gable siding, foundation only under
# the three U bars (courtyard notch left open), south fence segment only.
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-10.63,-5.17),(10.63,-5.17),(10.63,0.6),(-10.63,0.6)],0,EAVE,mat="wall")
    s.prism([(-10.63,0.6),(-5.2,0.6),(-5.2,5.17),(-10.63,5.17)],0,EAVE,mat="wall")
    s.prism([(5.2,0.6),(10.63,0.6),(10.63,5.17),(5.2,5.17)],0,EAVE,mat="wall")
    s.roof_gable(-10.63,10.63,-5.17,0.6,EAVE,5.0,axis="u",over=0.5)
    s.roof_gable(-10.63,-5.2,0.6,5.17,EAVE,5.0,axis="v",over=0.45)
    s.roof_gable(5.2,10.63,0.6,5.17,EAVE,5.0,axis="v",over=0.45)
    S=((10.63,-5.17),(-10.63,-5.17))
    for t in (0.14,0.32,0.68,0.86): s.win(S,t,1.25,1.05,2.55,"rect")
    s.win(S,0.5,1.1,0.15,2.55,"door")
    # wide multi-pane windows centred under wing gables (photo ph-3)
    s.win(((-10.63,5.17),(-5.2,5.17)),0.5,2.6,1.0,2.6,"rect")
    s.win(((5.2,5.17),(10.63,5.17)),0.5,2.6,1.0,2.6,"rect")
    s.win(((-10.63,0.6),(-10.63,-5.17)),0.5,2.0,1.05,2.55,"rect")   # west gable end
    s.win(((10.63,-5.17),(10.63,0.6)),0.5,2.0,1.05,2.55,"rect")     # east gable end
    s.win(((-5.2,0.6),(-5.2,5.17)),0.5,1.0,1.05,2.5,"rect")
    s.win(((5.2,5.17),(5.2,0.6)),0.5,1.0,1.05,2.5,"rect")
    s.win(((5.2,0.6),(-5.2,0.6)),0.5,1.05,0.15,2.5,"door")
    # horizontal siding lines in gable triangles (photo)
    for cx in (-7.915,7.915):
        for z,w in ((3.35,4.2),(3.85,3.2),(4.35,2.2)):
            s.box(cx-w/2,cx+w/2,5.17,5.27,z,z+0.09,"accent")
    for sx in (-1,1):
        for z,w in ((3.35,4.6),(3.85,3.6),(4.35,2.6)):
            x0,x1=(10.63,10.73) if sx>0 else (-10.73,-10.63)
            s.box(x0,x1,-2.285-w/2,-2.285+w/2,z,z+0.09,"accent")
    for u,v in ((-6.5,-2.3),(-7.9,3.2),(7.9,3.2)):  # three stone chimneys, tops ~6.15
        s.chimney(u,v,4.2,6.15,w=0.85,mat="trim")
    # split-rail fence: south segment only (not the full 175x150 ft enclosure)
    for z in (0.45,0.85):
        s.box(-11,11,-8.6,-8.45,z,z+0.12,"accent")
    for u in range(-11,12,4):
        s.box(u-0.09,u+0.09,-8.62,-8.43,0,1.05,"accent")
    for z in (0.75,1.5,2.25):  # log-course bands, three U bars
        s.band(-10.63,10.63,-5.17,0.6,z,z+0.12,mat="accent",off=0.05)
        s.band(-10.63,-5.2,0.6,5.17,z,z+0.12,mat="accent",off=0.05)
        s.band(5.2,10.63,0.6,5.17,z,z+0.12,mat="accent",off=0.05)
    # stone foundation only under the three U bars; courtyard notch open
    s.band(-10.63,10.63,-5.17,0.6,0,0.4,mat="trim",off=0.04)
    s.band(-10.63,-5.2,0.6,5.17,0,0.4,mat="trim",off=0.04)
    s.band(5.2,10.63,0.6,5.17,0,0.4,mat="trim",off=0.04)
    for u,v in ((-10.63,-5.17),(10.63,-5.17),(-10.63,5.17),(10.63,5.17),(-5.2,0.6),(5.2,0.6)):
        s.box(u-0.17,u+0.17,v-0.17,v+0.17,0,EAVE,"accent")
    return s

SPEC5=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage-5 fix: eave 3.0 m, front and wing ridges 5.0 m, chimney tops 6.2 m (photo-estimated); held pending re-judge.")

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    # Stages 1-3 are frozen (judged); no-arg run writes stage 5 = candidate.
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'wrong-shape',
                "heldReason":'pending-rejudge after stage-5 fix (judge 2.70 HELD); Overture rectangle vs documented U-shaped plan (two rear additions); U proportions inferred inside envelope'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
