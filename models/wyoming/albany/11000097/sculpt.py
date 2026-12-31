#!/usr/bin/env python3
"""Durlacher House (Residence), 501 S. 5th St., Laramie (11000097). Section 7 read, photos in Text PDF viewed 2026-12-30 (Photos PDF placeholder): 1878 two-and-a-half-story Queen Anne, roughly square irregular plan, faces west at 5th/Custer, sandstone foundation, stuccoed-brick first story, coursed wood-shingle upper floors (flared), steeply pitched hipped gray asphalt roof with 3 lower cross gables (west dominant, north Palladian grouping, east smaller), open eave/bracket cornice returns, scalloped shingle gable ends, wraparound west-to-north porch with turned spindle posts + diagonal NW-corner entrance gable, arched 4-light west window, elliptically arched 2-over-2 first-story windows, Queen Anne stained-glass windows, south stuccoed-brick chimney. COMPLEX UNMODELLED: east 1-story hipped ell detail, outdoor stair, shed dormers, iron fence/sign/shed. Match: point-in-footprint 6f690694 v3 named 'Turtle Rock' (current occupant), 12.1x15.1 m plain rectangle merging porch/ell/projections. footprintProblem wrong-shape. No generator/textures. Pending judge. Stage 5 (judge fix): cross gables projected as real volumes with gable-end windows, NW entrance gable/steps joined to wraparound porch deck, stucco/shingle wall split at story molding, east ell as distinct inset one-story hipped volume; footprintProblem remains wrong-shape, pending re-judge."""
FOOTPRINTS=[
 {'gersId': '6f690694-164c-41be-a97f-4a6e8e204e4f', 'version': 3, 'outline': [[-105.5856122, 41.3142013], [-105.5857402, 41.3142097], [-105.5857563, 41.3140846], [-105.5856283, 41.3140743], [-105.5856122, 41.3142013]]},
]
import math, sys
from pathlib import Path
REF="11000097"; NAME="Durlacher House"
GERS="6f690694-164c-41be-a97f-4a6e8e204e4f"
ANG=0; EAVE=6.7; TOTAL=10.4
WALL=[0.74,0.75,0.67,1]; ROOF=[0.42,0.43,0.44,1]; ACCENT=[0.2,0.28,0.24,1]; TEXTURE="clapboard"
ANCHOR=(-105.58568425, 41.314142475)
WKB="01030000000100000005000000dfc897ab7a655ac02bee89bf37a84440f6bc76c47c655ac001cb000638a8444043fbfd077d655ac0b09696ec33a844402c071fef7a655ac0ce812f9633a84440dfc897ab7a655ac02bee89bf37a84440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local m: tilted rect x -6..6, y -7.6..7.5 (askew town plat). West front x~-5.5.
def build(stage=3):
    fix=stage>=5  # stage-5 judge fix; stages 1-3 unchanged
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(PTS,0,EAVE,mat="wall")
    if fix:
        # Judge: cross gables were flat triangles on the hip. Project each
        # as a real wall volume proud of its facade, gable roof carried out
        # to the projection face (windows moved onto those faces below).
        s.box(-7.0,-5.3,-4.4,0.4,0,EAVE,"wall")                      # west dominant projection
        s.box(-1.3,2.3,6.8,7.9,0,EAVE,"wall")                        # north projection
        s.box(5.4,6.8,-2.3,1.3,3.3,EAVE,"wall")                      # east projection (above ell)
        # East one-story hipped ell: distinct volume inset within the
        # wrong-shape rectangle, stucco walls, own hip roof + flat porch.
        s.box(2.8,5.9,-3.4,2.4,0,3.1,"roof")                         # ell walls (gray stucco)
        s.roof_hip(2.8,5.9,-3.4,2.4,3.1,4.35,1.1,over=0.35)         # ell hip roof
        s.box(5.9,6.75,-2.1,0.6,2.55,2.72,"roof")                    # ell flat porch roof
        s.band(2.8,5.9,-3.4,2.4,2.95,3.14,mat="trim",off=0.06)       # ell eave fascia delineating volume
        # Wraparound porch deck joining NW entrance gable + steps to porch.
        s.box(-7.7,-5.0,-6.6,7.1,0,0.35,"trim")                      # west porch deck
        s.box(-7.7,3.6,5.4,7.1,0,0.35,"trim")                        # north porch deck (wrap)
        s.box(-7.85,-4.65,3.65,7.35,3.28,3.52,"roof")                # entrance-gable eave plate tying porch roofs
    s.roof_hip(-5.6,5.6,-7.2,7.2,EAVE,TOTAL,3.2,over=0.45)           # steep main hip
    if fix:
        s.roof_gable(-7.18,0.5,-4.6,0.6,EAVE,9.6,axis="u",over=0.18)  # west gable, face at x=-7.0
        s.roof_gable(-1.5,2.5,1.5,8.08,EAVE,9.4,axis="v",over=0.18)   # north gable, face at y=7.9
        s.roof_gable(0.5,6.98,-2.5,1.5,EAVE,9.2,axis="u",over=0.18)   # east gable, face at x=6.8
    else:
        s.roof_gable(-6.4,0.5,-4.6,0.6,EAVE,9.5,axis="u",over=0.35)      # west dominant cross gable
        s.roof_gable(-1.5,2.5,1.5,7.8,EAVE,9.3,axis="v",over=0.35)       # north cross gable
        s.roof_gable(0.5,6.4,-2.5,1.5,EAVE,9.1,axis="u",over=0.35)       # east cross gable
    s.box(-7.6,-5.2,-6.5,5.5,3.25,3.5,"roof")                        # west porch shed roof
    s.box(-7.6,3.5,5.5,7.0,3.25,3.5,"roof")                          # north porch wrap
    s.roof_gable(-7.8,-4.8,3.8,7.2,3.5,5.0,axis="v",over=0.25)       # diagonal NW entrance gable (approx)
    if stage<2: return s
    W=((-5.8,6),(-6.0,-6.5)); N=((5.5,7.0),(-5,7.4))
    S=((-5.5,-7.2),(5,-7.5)); E=((5.8,-6.5),(6.0,6.5))
    if fix:
        WP=((-7.0,0.4),(-7.0,-4.4))                                  # west projection face
        s.win(WP,0.5,2.4,0.9,3.0,"arch")                             # arched 4-light window on projection
        s.win(W,0.35,1.2,0.9,2.9,"arch")
        for tt in (0.36,0.64): s.win(WP,tt,1.0,3.9,6.0,"rect")       # upper pair on projection
        for tt in (0.38,0.62): s.win(WP,tt,0.85,7.0,8.55,"rect")     # gable Queen Anne pair, on gable face
    else:
        s.win(W,0.68,2.4,0.9,3.0,"arch")                                 # arched 4-light west window
        s.win(W,0.35,1.2,0.9,2.9,"arch")
        for t in (0.6,0.78): s.win(W,t,1.0,3.9,6.0,"rect")               # upper west pair + shutters zone
        s.win(W,0.68,1.8,7.0,8.6,"rect")                                 # gable Queen Anne pair
    s.win(((-6.2,5.2),(-4.6,7.2)),0.5,1.25,0.25,2.9,"door")          # NW diagonal main entrance
    for t in (0.2,0.42,0.64,0.86): s.win(N,t,1.15,0.9,2.9,"arch")    # north 4 bays
    for t in (0.35,0.6): s.win(N,t,1.0,3.9,6.0,"rect")
    if fix:
        NP=((2.3,7.9),(-1.3,7.9))                                    # north projection face
        s.win(NP,0.5,1.15,6.95,8.55,"arch")                          # Palladian centre (13-light)
        for tt in (0.18,0.82): s.win(NP,tt,0.6,7.05,8.3,"rect")      # Palladian hopper sidelights
        s.win(NP,0.5,1.0,3.9,6.0,"rect")                             # projection upper window
    else:
        s.win(N,0.5,2.2,7.0,8.5,"rect")                                  # north Palladian grouping
    for t in (0.15,0.55,0.75,0.93): s.win(S,t,1.1,0.9,2.9,"arch")    # south 5 bays (chimney bay skipped)
    for t in (0.15,0.35,0.55,0.75,0.93): s.win(S,t,1.0,3.9,6.0,"rect")
    if fix:
        EP=((6.8,-2.3),(6.8,1.3))                                    # east projection face
        for tt in (0.36,0.64): s.win(EP,tt,0.8,7.0,8.4,"rect")       # east gable pair on face
        for tt in (0.36,0.64): s.win(EP,tt,0.9,3.9,6.0,"rect")       # projection upper pair
        EL=((5.9,-3.4),(5.9,2.4))                                    # ell east wall
        s.win(EL,0.72,1.1,0.9,2.6,"arch")                            # ell window
        s.win(EL,0.38,1.15,0.35,2.65,"door")                         # ell steel door under flat porch
        s.win(((2.8,2.4),(5.9,2.4)),0.5,1.6,0.9,2.6,"rect")          # ell north windows
        s.win(E,0.88,1.1,0.9,2.9,"arch")                             # east bay clear of ell
    else:
        for t in (0.2,0.8): s.win(E,t,1.1,0.9,2.9,"arch")
        s.win(E,0.5,1.7,7.0,8.4,"rect")                                  # east gable pair
        s.win(E,0.5,1.2,0.25,2.7,"door")                                 # east ell door
    s.steps(((-7.6,4.2),(-6.2,6.0)),0.5,w=2.0,top=0.5,n=3)
    if stage<3: return s
    for v in (-6,-3.5,-1,1.5,4): s.column(-7.35,v,0.25,3.25,r=0.09,mat="trim")  # turned spindle posts W
    for u in (-5,-2.5,0,2.5): s.column(u,6.75,0.25,3.25,r=0.09,mat="trim")      # porch posts N
    if fix:
        # Wall split at story molding (Section 7/photo): gray stuccoed-brick
        # first story below, coursed wood shingle above (wall texture/colour
        # carries the shingle sage), flared shingle skirt over the molding.
        s.band(-5.85,5.85,-7.35,7.35,0.55,3.35,mat="roof",off=0.045)  # stucco first story
        s.band(-7.0,-5.3,-4.4,0.4,0.55,3.35,mat="roof",off=0.045)     # west projection stucco
        s.band(-1.3,2.3,6.8,7.9,0.55,3.35,mat="roof",off=0.045)       # north projection stucco
        s.band(-5.9,5.9,-7.4,7.4,3.6,3.95,mat="wall",off=0.13)        # flared shingle skirt
        s.column(-7.55,4.0,0.35,3.3,r=0.1,mat="trim")                  # entrance-gable posts to deck
        s.column(-7.55,7.0,0.35,3.3,r=0.1,mat="trim")
        s.column(-4.9,7.0,0.35,3.3,r=0.1,mat="trim")
        s.column(6.6,-1.95,0,2.55,r=0.07,mat="trim")                   # ell porch posts
        s.column(6.6,0.45,0,2.55,r=0.07,mat="trim")
        s.box(-7.85,-4.65,3.65,3.9,3.0,3.3,"trim")                     # barge/fascia tying gable to west porch
        s.box(-7.85,-7.6,3.65,7.35,3.0,3.3,"trim")
    s.band(-5.8,5.8,-7.3,7.3,3.35,3.6,mat="trim",off=0.09)           # story molding / flared shingle line
    s.band(-5.8,5.8,-7.3,7.3,6.35,EAVE,mat="trim",off=0.12)          # bracket cornice zone
    s.band(-5.8,5.8,-7.3,7.3,0,0.6,mat="accent",off=0.07)            # sandstone foundation
    s.chimney(-2.8,-6.6,6.5,11.2,w=0.95,mat="wall")                  # south stuccoed-brick chimney
    if fix: s.chimney(5.75,-0.5,3.4,6.0,w=0.7,mat="roof")            # ell chimney, centre of ell east wall
    else: s.chimney(5.2,-0.5,3.0,6.2,w=0.7,mat="wall")                     # east ell chimney
    if fix:
        WP=((-7.0,0.4),(-7.0,-4.4))
        for tt in (0.36,0.64):                                       # shutters on projection upper pair
            s.win(WP,tt-0.11,0.35,3.9,6.0,"rect",mat="accent"); s.win(WP,tt+0.11,0.35,3.9,6.0,"rect",mat="accent")
    else:
        for t in (0.6,0.78):                                          # shutters flanking upper west
            s.win(W,t-0.055,0.35,3.9,6.0,"rect",mat="accent"); s.win(W,t+0.055,0.35,3.9,6.0,"rect",mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (2.5-story Queen Anne); Overture height 3.98 disregarded; pending judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for stage in (1,2):
        print(write_model(SPEC,build(stage).B.g,HERE,f"rounds/stage-{stage}",stage=stage))
    # Stage 3 retained exactly as judged: write as candidate, copy, then
    # overwrite candidate with stage 5 below.
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":'wrong-shape',
                "heldReason":'plain rectangle merges porch/ell/cross-gable projections; complex east ell/stair unmodelled; pending judge'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    SPEC.height_note+=" Stage 5 judge fix: projected cross gables with gable-end windows, NW entrance joined to wraparound porch, stucco/shingle split, inset east ell; footprintProblem wrong-shape retained; pending re-judge."
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'wrong-shape',
                "heldReason":'stage-5 judge fix pending independent re-judge (stage-3 mean 3.00, footprint 2.5); plain rectangle still merges porch/ell/projections'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
