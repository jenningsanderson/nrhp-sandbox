#!/usr/bin/env python3
"""Union Pacific Athletic Club (Gray's Gables / Quadra Dangle Square Dance Clubhouse), Laramie (78002814). Section 7 + photos viewed: 1928 rustic lodgepole/ponderosa log hall, rectangular 64x96 ft, faces south to Gray's Gables Road; broad-roofed porch 14 ft 9 in wide along entire south front reached by steps under a decorative log archway with globed street lights on the support columns; massive wooden double doors; huge centre dance room 63x59 ft under a 25 ft gabled roof on log bridgework trusses; brick fireplaces/chimneys on east and west end walls; log window frames; basement double-door entry by the front arch (small boarded entry shed in photos); natural bare-log colour, reddish-brown shingle roof in colour photos. Match: top candidate 5e006d0e named 'Quadra-Dangle Square Dance Club' v2, point-in-footprint, 722.4 m2, envelope 31.2x25.4 m vs documented 29.3x19.5 m plus 4.5 m south porch. footprintProblem wrong-shape (single value): outline traces the south porch/basement-entry projection only across the centre-east, so the full-width porch is modelled inside the envelope and the main-block/porch split is estimated. Anchor footprint ring vertex-mean, never NRHP point. No generator, no photo textures. Held, pending judge."""
FOOTPRINTS=[
 {'gersId': '5e006d0e-0af9-4163-8549-3297e82c07b8', 'version': 2, 'outline': [[-105.5476714, 41.3211592], [-105.5476672, 41.3209715], [-105.5476129, 41.3209721], [-105.5476121, 41.3209353], [-105.5473941, 41.320938], [-105.547394, 41.3209338], [-105.5473758, 41.3209341], [-105.5473767, 41.3209784], [-105.5473207, 41.3209791], [-105.5472987, 41.3209794], [-105.5473027, 41.3211638], [-105.5476714, 41.3211592]]},
]
import math, sys
from pathlib import Path
REF="78002814"; NAME="Union Pacific Athletic Club"
GERS="5e006d0e-0af9-4163-8549-3297e82c07b8"
ANG=0; EAVE=4.0; TOTAL=7.8
WALL=[0.42, 0.29, 0.18, 1]; ROOF=[0.52, 0.3, 0.22, 1]; ACCENT=[0.26, 0.17, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-105.54745693636364, 41.32099497272728)
WKB="0103000000010000000c00000017fd570c0d635ac09e67a2be1ba94440e245bafa0c635ac05ab9179815a944408917fa160c635ac0d736209d15a9444035199f130c635ac0e4d06c6814a944407f61438108635ac09605137f14a94440b401d88008635ac02b97d75b14a94440cce7813408635ac0ead55b5e14a94440ea45483808635ac0785cf9d115a9444020bb664d07635ac08a99d8d715a944402c6920f106635ac048d85cda15a94440cd60e70107635ac05dd438e51ba9444017fd570c0d635ac09e67a2be1ba94440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local metres (anchor=ring vertex-mean): outline x -17.9..13.2, y -6.8..18.7.
# Main log block y 2.2..18.3 (16.1 m), full-width south porch y -2.2..2.2 (4.4 m,
# documented 14'9"), basement-entry shed in the traced south projection.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 5: outward reference at main-block centre, so south-wall
    # windows/doors offset out of the wall (stage 3 used (0,0), in the
    # porch, flipping them inside). Stages 1-3 keep (0,0) byte-exact.
    s.B.c=s.T(-2.35,10.25) if stage>=5 else s.T(0,0)
    s.walls(-17.4,12.7,2.2,18.3,0,4.0)                       # main log block
    s.roof_gable(-17.4,12.7,2.2,18.3,4.0,7.8,axis="u",over=0.55)  # 25 ft gabled roof, ridge E-W
    s.box(-17.4,12.7,-2.2,2.2,0,0.5,"wall" if stage>=5 else "accent")  # porch deck
    s.roof_shed_v(-17.4,12.7,-2.5,5.0,2.95,5.15,over=0.35)    # broad porch roof, main slope continued
    s.roof_gable(-5.2,3.2,-2.3,10.25,4.35,7.35,axis="v",over=0.3)  # central south cross-gable (dark triangle in photos)
    if stage>=5:
        # Small boarded basement-entry shed adjacent east of the arch
        # (Photos #1/#3), inside the traced south projection (x -13..6.8).
        s.walls(-5.9,-2.7,-6.2,-2.2,0,2.35)
        s.roof_shed_v(-5.9,-2.7,-6.2,-2.2,2.35,2.95,over=0.2)
    else:
        s.walls(-0.5,6.5,-6.5,-2.2,0,2.35)                    # basement-entry shed, traced projection
        s.roof_shed_v(-0.5,6.5,-6.5,-2.2,2.35,3.0,over=0.2)
    if stage<2: return s
    S=((-17.4,2.2),(12.7,2.2)); N=((12.7,18.3),(-17.4,18.3))
    E=((12.7,2.2),(12.7,18.3)); W=((-17.4,18.3),(-17.4,2.2))
    if stage>=5:
        # Reversed segment so window offsets face south, out of the wall
        # (stage-3 eastward segment offset them inside; judge: illegible).
        S5=((12.7,2.2),(-17.4,2.2))
        s.win(S5,0.70,2.6,0.5,3.1,"door")                     # massive wooden double doors, under log arch
        for t in (0.06,0.16,0.45,0.58,0.71,0.84,0.95):
            s.win(S5,1-t,1.5,1.15,3.15,mat="trim")            # pale-glazed south windows, legible in porch shade
    else:
        s.win(S,0.30,2.2,0.5,3.1,"door")                      # massive wooden double doors, under log arch
        for t in (0.06,0.16,0.45,0.58,0.71,0.84,0.95):
            s.win(S,t,1.25,1.35,2.95)                         # log-framed south windows behind porch
    for t in (0.08,0.22,0.36,0.50,0.64,0.78,0.92):
        s.win(N,t,1.25,1.35,2.95)                             # north windows (undocumented count, regular rhythm)
    for seg in (E,W):
        s.win(seg,0.28,1.2,1.35,2.95); s.win(seg,0.72,1.2,1.35,2.95)
        if stage>=5:
            # Gable windows flank the full-height end fireplace stack.
            s.win(seg,0.36,0.85,4.9,6.1); s.win(seg,0.64,0.85,4.9,6.1)
        else:
            s.win(seg,0.5,1.0,4.9,6.3)                        # gable window
    if stage>=5:
        s.win(((-5.9,-6.2),(-2.7,-6.2)),0.5,2.2,0.1,2.15,"door")  # boarded basement-entry doors
        s.win(W,0.88,1.1,0.1,2.15,"door")                     # west basement entrance (Photo #2)
        s.win(E,0.12,1.1,0.1,2.15,"door")                     # east basement entrance (Photo #4)
    else:
        s.win(((-0.5,-6.5),(6.5,-6.5)),0.5,2.6,0.1,2.15,"door")   # boarded basement-entry doors
    for u in (-16.6,-13.8,-11.0,-5.4,-2.6,0.2,3.0,5.8,8.6,11.4):
        s.column(u,-1.95,0.5,2.95,0.17,"accent")              # log porch posts
    for u in (-10.35,-6.75):                                  # decorative log archway columns
        s.box(u-0.34,u+0.34,-2.85,-2.2,0,3.0,"accent")
        if stage>=5:
            s.cyl(u,-2.52,0.30,3.02,3.52,mat="trim",seg=12)   # globed street light globe
            s.cone(u,-2.52,0.34,3.52,3.78,mat="accent",seg=12)  # globe cap
        else:
            s.box(u-0.24,u+0.24,-2.75,-2.3,3.0,3.45,"trim")  # globed street light (plain block, no lettering)
    s.box(-10.7,-6.4,-2.85,-2.2,2.72,3.02,"accent")           # arch top beam
    s.steps(((-10.2,-2.2),(-6.9,-2.2)),0.5,w=3.0,top=0.5,n=3)
    s.rail(((-17.2,-2.05),(-11.2,-2.05)),0.5,1.35,n=10)       # porch railing (photo 1 note)
    if stage>=5:
        s.rail(((-2.4,-2.05),(12.5,-2.05)),0.5,1.35,n=22)     # railing east of the small entry shed
    else:
        s.rail(((-6.2,-2.05),(0.0,-2.05)),0.5,1.35,n=10)
        s.rail(((6.8,-2.05),(12.5,-2.05)),0.5,1.35,n=9)
    if stage<3: return s
    # Stage 3: horizontal log courses, corner log ends, foundation, chimneys.
    courses=(0.55,1.1,1.65,2.2,2.75,3.3,3.8) if stage>=5 else (0.85,1.65,2.45,3.25)
    for z in courses:
        s.band(-17.4,12.7,2.2,18.3,z,z+0.13,mat="accent",off=0.05)
    for u,v in ((-17.4,2.2),(12.7,2.2),(12.7,18.3),(-17.4,18.3)):
        s.box(u-0.2,u+0.2,v-0.2,v+0.2,0,4.0,"accent")         # interlocked log corners
    s.band(-17.4,12.7,2.2,18.3,0,0.5,mat="trim",off=0.07)     # concrete basement/foundation
    if stage>=5:
        # Full-height brick fireplace stacks on the east/west end walls
        # (roof material = reddish-brown brick, distinct from dark log
        # accent), centred on the gable, cap above the ridge.
        for u0,u1 in ((-17.95,-17.1),(12.4,13.25)):
            s.box(u0,u1,9.0,11.5,0,8.55,"roof")
            s.box(u0-0.08,u1+0.08,8.88,11.62,3.85,4.12,"roof")   # shoulder course at eave
            s.box(u0-0.1,u1+0.1,8.85,11.65,8.55,8.85,"trim")     # cap
        # Cross-gable face: dark barge outline, lighter log triangle,
        # horizontal log courses and a small centre window so it reads
        # as a gable, not a flat inset (Photo #1).
        a,b=s.T(-5.2,-2.35),s.T(3.2,-2.35)
        s.B.poly(a,b,0.5,8.55,[(-.5,4.3),(.5,4.3),(0,7.42)],"accent",0.06)
        s.B.poly(a,b,0.5,7.95,[(-.5,4.42),(.5,4.42),(0,7.28)],"wall",0.1)
        for z,w in ((5.0,6.3),(5.7,4.4),(6.4,2.5)):
            s.box(-1.0-w/2,-1.0+w/2,-2.52,-2.42,z,z+0.13,"accent")
        s.win(((-1.7,-2.5),(-0.3,-2.5)),0.5,0.8,4.75,5.95,mat="trim")
    else:
        s.chimney(-15.9,10.25,5.6,8.7,1.15,"accent")          # west fireplace chimney
        s.chimney(11.2,10.25,5.6,8.7,1.15,"accent")           # east fireplace chimney
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0 m, ridge 7.8 m (documented 25 ft dance-hall roof); Overture ML height 5.52 m between the two. Held pending independent judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for stage in (1,2,3):
        print(write_model(SPEC,build(stage).B.g,HERE,f"rounds/stage-{stage}",stage=stage))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":'wrong-shape',
                "heldReason":'pending-judge stage 3; south porch/basement-entry projection traced only centre-east in footprint, full-width porch modelled inside envelope'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
    # Stage 5 judge fix (stages 1-3 retained exactly as judged above):
    # natural bare-log walls lightened (texture carries the colour),
    # reddish-brown roof/brick separated from dark log accent, small
    # boarded entry shed by the arch, west/east basement entrances,
    # full-height brick end stacks, globe lights, cross-gable face.
    SPEC.wall=[0.72,0.56,0.38,1]; SPEC.roof=[0.55,0.28,0.20,1]; SPEC.accent=[0.30,0.20,0.12,1]
    SPEC.height_note+=" Stage 5 judge fix: small entry shed, basement entrances, full-height brick end stacks, lighter bare logs, globes, cross-gable face; pending re-judge."
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'wrong-shape',
                "heldReason":'stage-5 judge fix pending independent re-judge (stage-3 mean 3.20); south porch projection traced only centre in footprint'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
