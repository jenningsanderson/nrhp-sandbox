#!/usr/bin/env python3
"""King, C. H., Company, and First National Bank of Shoshoni, 127 Main St.
(94001135). Evidence read/seen: NPS nomination Section 7 + Photos (1994:
NE view of east facade + north side, oval-window detail, storefront views),
fetched to shared Wyoming NPS cache 2026-12-30. c.1906 two-story frame
commercial building, documented overall 50x110 ft, pressed-metal siding
imitating rock-faced ashlar, metal sloped roof behind parapet, concrete
foundation. East facade: two recessed entries separated by substantial
pressed-metal pilaster with egg-and-dart molding; King Co. south half
(larger entry, wood door + transom flanked by stationary glass, storefront
window with 2 large lites south, covered clerestory), First National Bank
north half (entry covered with pressed metal, concrete steps remain, oval
ornamental stained-glass window with 4 narrow keystones, large stationary
storefront window with smaller lites on three sides north of oval);
ornamental secondary pressed-metal cornice above first story, four
symmetrical double-hung upper windows, primary pressed-metal cornice with
five brackets + medallion blocks, corner/edge pilasters. North side (Hwy
20/26): three entries, bank storefront windows, upstairs entry mid-facade,
additional recessed-entry storefront, smaller rear storefront (library),
irregular double-hung upper windows (one paired), simpler dentil cornice.
West rear: outside stair to upper story under corrugated plastic,
imitation-brick pressed metal, hopper windows, parapet above roof. Named
footprint matches documented 50x110 ft (see README). Local frame u east /
v north; origin = footprint ring vertex-mean, never the NRHP point. No
arguments; writes candidate.gltf + rounds/stage-N beside itself. No generic
generator, no photo textures. Pending-judge."""
FOOTPRINTS=[
 {'gersId': '94d4ef70-5154-49f0-805e-d7259ddf11dc', 'version': 2, 'outline': [[-108.1078651, 43.2352905], [-108.1078633, 43.2354231], [-108.1082775, 43.2354258], [-108.1082792, 43.2352934], [-108.1078651, 43.2352905]]},
]
import math, sys
from pathlib import Path
REF="94001135"; NAME="King, C. H., Company, and First National Bank of Shoshoni"
GERS="94d4ef70-5154-49f0-805e-d7259ddf11dc"
ANG=0; EAVE=7.6; TOTAL=8.5
WALL=[0.88,0.87,0.83,1]; ROOF=[0.42,0.43,0.44,1]; ACCENT=[0.12,0.12,0.13,1]; TEXTURE="ashlar"
ANCHOR=(-108.1080713,43.2353582)
WKB="010300000001000000050000004e380543e7065bc09d47c5ff1d9e4540137c783be7065bc0899c1958229e45402159c004ee065bc03cd1bf6e229e454092b5e10bee065bc07afb18181e9e45404e380543e7065bc09d47c5ff1d9e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
OUT=[(16.72,-7.48),(16.87,7.17),(-16.73,7.47),(-16.86,-7.16)]
X0,X1,Y0,Y1=-16.8,16.8,-7.3,7.3
EAST=((X1,Y0),(X1,Y1)); NORTH=((X1,Y1),(X0,Y1)); WEST=((X0,Y1),(X0,Y0)); SOUTH=((X0,Y0),(X1,Y0))

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: footprint prism, parapet, sloped metal roof behind it.
    s.prism(OUT,0,EAVE,mat="wall")
    s.roof_shed_u(X0+0.4,X1-0.4,Y0+0.4,Y1-0.4,7.15,7.95,over=0.1)
    s.band(X0,X1,Y0,Y1,EAVE,TOTAL-0.15,mat="wall",off=0.04)  # parapet
    if stage<2: return s
    # Stage 2 openings/features. East facade, t south->north.
    s.win(EAST,0.13,2.6,0.65,3.1,"rect")           # King storefront, 2 lites
    s.win(EAST,0.30,1.9,0.3,3.0,"door")            # King entry + sidelights
    s.win(EAST,0.30,1.9,3.05,3.55,"rect")          # transom / covered clerestory
    s.win(EAST,0.52,1.15,1.15,3.35,"disc")         # oval stained-glass window
    s.win(EAST,0.68,1.5,0.3,3.0,"rect")            # covered bank entry (metal)
    s.steps(EAST,0.68,w=1.8,top=0.3,n=2)           # concrete steps remain
    s.win(EAST,0.87,2.7,0.65,3.3,"rect")           # bank storefront, lites 3 sides
    for t in (0.16,0.38,0.62,0.84):                # four upper windows
        s.win(EAST,t,1.15,4.75,6.85,"rect")
    # North side, t east->west: entries, storefronts, irregular upper windows.
    s.win(NORTH,0.06,1.1,0.3,2.9,"door")           # NE original entry
    s.win(NORTH,0.13,1.1,1.6,2.9,"rect")           # AC-unit window approx
    s.win(NORTH,0.24,3.2,0.65,3.1,"rect")          # bank storefront windows
    s.win(NORTH,0.40,1.1,0.3,2.9,"door")           # upstairs entry
    s.win(NORTH,0.55,4.6,0.65,3.1,"rect")          # mid storefront glazing
    s.win(NORTH,0.55,1.4,0.3,3.0,"door")           # its recessed entry
    s.win(NORTH,0.55,4.6,3.15,3.6,"rect")          # covered clerestory
    s.win(NORTH,0.86,2.0,0.65,2.9,"rect")          # rear library storefront
    s.win(NORTH,0.93,1.05,0.3,2.9,"door")
    for t in (0.10,0.26,0.47,0.66,0.82,0.92):      # irregular upper windows
        s.win(NORTH,t,1.1,4.75,6.85,"rect")
    s.win(NORTH,0.30,1.1,4.75,6.85,"rect")         # paired unit
    # West rear: exterior stair under corrugated cover, hopper windows.
    for t in (0.25,0.55,0.82):
        s.win(WEST,t,1.2,1.5,2.7,"rect")
    s.win(WEST,0.4,1.1,4.8,6.7,"rect")
    s.win(WEST,0.68,1.05,0.3,2.7,"door")           # entrance under staircase
    s.steps(((X0-2.6,Y0+2.0),(X0-2.6,Y1-2.0)),0.5,w=1.6,top=4.3,n=12)
    s.roof_shed_u(X0-3.1,X0-0.1,Y0+1.6,Y1-1.6,5.2,6.4,over=0.1,mat="accent")
    for t in (0.3,0.7):                            # south party wall, sparse
        s.win(SOUTH,t,1.1,4.75,6.85,"rect")
    s.chimney(-10.0,0.0,7.6,8.9,w=0.7,mat="wall")
    if stage<3: return s
    # Stage 3 materials/refinement: cornices, pilasters, foundation, signs.
    s.band(X0,X1,Y0,Y1,3.85,4.15,mat="trim",off=0.12)   # secondary cornice
    s.band(X0,X1,Y0,Y1,7.25,EAVE,mat="trim",off=0.16)   # primary cornice
    s.band(X0,X1,Y0,Y1,TOTAL-0.15,TOTAL,mat="trim",off=0.10)  # parapet coping
    s.brackets(EAST,7.25,n=5)                           # five cornice brackets
    s.brackets(NORTH,7.25,n=16)                         # dentil cornice approx
    for v in (Y0+0.3,0.0,Y1-0.3):                       # east pilasters (centre = egg-dart)
        s.box(X1-0.05,X1+0.28,v-0.3,v+0.3,0.0,EAVE,"trim")
    s.box(X1+0.02,X1+0.3,-0.45,0.45,3.6,4.3,"accent")   # pilaster ornament block
    for t in (0.16,0.38,0.62,0.84):                     # medallion blocks
        v=Y0+(Y1-Y0)*t
        s.win(((X1+0.18,v-0.3),(X1+0.18,v+0.3)),0.5,0.6,7.3,7.9,"disc")
    s.prism(OUT,0,0.45,mat="trim")                      # poured concrete foundation
    s.box(X1+0.05,X1+0.22,-4.6,-0.6,3.3,3.8,"accent")   # facade sign panel, unlettered
    s.box(2.0,9.0,Y1+0.05,Y1+0.22,3.3,3.8,"accent")     # north sign panel, unlettered
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: two stories, cornice 7.6 m, parapet 8.5 m; plan documented 50x110 ft.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            texture_from_stage=3,wall_color_from_stage=3,
            extras={"held":True,"heldReason":"named footprint matches documented 50x110ft; pending-judge"}))
    import shutil
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"named footprint matches documented 50x110ft; pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
