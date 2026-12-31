#!/usr/bin/env python3
"""Elks Lodge No. 1353, 108 East 7th St, Casper (96001632).
Evidence read/seen: NPS nomination Section 7 + Photos (1996: SW/SE corners,
west side, main entrance, north side), fetched to shared Wyoming NPS cache
2026-12-30. 1922 Second Renaissance Revival, two-story, rectangular
138x57 ft, brown face brick Flemish bond + cream terra cotta on south/west,
plain red brick east/north, flat tar-and-gravel roof, concrete foundation.
South facade: central terra-cotta round-arched portal (fanlight, BPOE 1353
legend), balcony with balustrade on brackets above, later metal canopy to
curb; regularly spaced rectangular first-story windows (4-light + 3-light
transom) over decorative water table; terra-cotta belt course; round-arched
second-story windows (8 bays, end bays 6-light, intervening twin muntins),
recessed urn panels below, medallions above arches; bracketed projecting
marble/terra-cotta cornice with diamond pattern between brackets. West side
similar, narrower: 4 arched upper windows, center first-story window glass
brick + louver, vertical BPOE 1353 sign near SW corner. East: finished south
bay (upper bricked), red-brick remainder, 2 first-story windows + 1 bricked,
service door NE, 4 arched upper bays (3 bricked, 1 later multi-light),
corbelled brick cornice. North: finished west bay, plain red brick, modified/
bricked first-story windows, small flat-roofed basement-entrance addition,
fire escape to second-story door, arched upper windows west of exit only,
narrow chimney east of center, elevator penthouse NE corner. Named footprint
42.2x18.5 m vs documented 42.1x17.4 m. Origin = footprint ring vertex-mean,
never NRHP point. No arguments; writes candidate.gltf + rounds/stage-N.
No generic generator, no photo textures, no Mapillary. Pending-judge."""
FOOTPRINTS=[
 {'gersId': '509a6195-ddf6-4700-8f49-9ada3c6306af', 'version': 2, 'outline': [[-106.3245081, 42.8438875], [-106.3250231, 42.8438875], [-106.3250231, 42.8437203], [-106.3245081, 42.8437203], [-106.3245081, 42.8438875]]},
]
import sys
from pathlib import Path
REF="96001632"; NAME="Elks Lodge No. 1353"
GERS="509a6195-ddf6-4700-8f49-9ada3c6306af"
ANG=0; EAVE=9.4; TOTAL=10.3
WALL=[0.30,0.19,0.15,1]; ROOF=[0.30,0.29,0.28,1]; ACCENT=[0.14,0.15,0.17,1]; TEXTURE="brick"
ANCHOR=(-106.3247656,42.8438039)
WKB="0103000000010000000500000060329fbdc4945ac069006f81046c4540733cb02dcd945ac069006f81046c4540733cb02dcd945ac054bcdb06ff6b454060329fbdc4945ac054bcdb06ff6b454060329fbdc4945ac069006f81046c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
X0,X1,Y0,Y1=-21.09,21.09,-9.24,9.24
OUT=[(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]
SOUTH=((X0,Y0),(X1,Y0)); NORTH=((X1,Y1),(X0,Y1)); WEST=((X0,Y1),(X0,Y0)); EAST=((X1,Y0),(X1,Y1))
BAYS=[0.08+0.12*i for i in range(8)]  # eight south bays, centre portal between 4/5

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: footprint prism, flat roof behind projecting cornice.
    s.prism(OUT,0,EAVE,mat="wall")
    s.box(X0+0.3,X1-0.3,Y0+0.3,Y1-0.3,EAVE-0.25,EAVE+0.05,"roof")
    s.band(X0,X1,Y0,Y1,EAVE,TOTAL-0.35,mat="wall",off=0.28)  # projecting cornice mass
    s.box(15.5,20.6,5.2,9.0,EAVE,TOTAL+0.9,"wall")           # NE elevator penthouse
    s.chimney(9.0,Y1-0.5,0,TOTAL+0.7,w=0.9,mat="wall")       # narrow north chimney
    s.box(-14.0,-10.5,Y1,Y1+1.6,0,2.6,"wall")                # north basement addition
    if stage<2: return s
    # Stage 2 openings/features. South facade.
    s.win(SOUTH,0.5,3.0,0.2,4.3,"arch")                     # arched portal + fanlight
    s.win(SOUTH,0.5,2.2,0.2,3.0,"door")
    for t in BAYS:
        s.win(SOUTH,t,1.7,1.5,3.9,"rect")                    # first-story + transom
        s.win(SOUTH,t,1.7,5.3,8.6,"arch")                    # round-arched second story
    # West side: 4 arched upper, 3 first-story (centre glass brick).
    for t in (0.16,0.39,0.61,0.84):
        s.win(WEST,t,1.6,5.3,8.6,"arch")
    s.win(WEST,0.22,1.6,1.5,3.9,"rect"); s.win(WEST,0.78,1.6,1.5,3.9,"rect")
    s.win(WEST,0.5,1.6,1.5,3.9,"rect",mat="trim")            # glass-brick infill
    # East red-brick side: finished south bay, sparse/bricked openings.
    s.win(EAST,0.14,1.6,1.5,3.9,"rect")
    s.win(EAST,0.42,1.6,1.5,3.9,"rect"); s.win(EAST,0.62,1.6,1.5,3.9,"rect")
    s.win(EAST,0.86,1.1,0.2,2.4,"door")                      # NE service door
    s.win(EAST,0.48,1.5,5.6,8.2,"rect")                      # later multi-light in arch bay
    # North: finished west bay + arched windows west of fire-escape exit only.
    s.win(NORTH,0.93,1.5,1.8,3.6,"rect"); s.win(NORTH,0.93,1.6,5.3,8.6,"arch")
    for t in (0.80,0.68,0.56):
        s.win(NORTH,t,1.5,1.5,3.9,"rect"); s.win(NORTH,t,1.6,5.3,8.6,"arch")
    s.win(NORTH,0.44,1.1,4.9,7.4,"door")                     # fire-escape exit
    s.steps(((2.5,Y1+2.2),(2.5,Y1+0.4)),0.5,w=1.4,top=4.9,n=14)  # fire escape stair approx
    if stage<3: return s
    # Stage 3 materials/refinement: terra-cotta trim, balcony, canopy, sign.
    s.prism(OUT,0,0.9,mat="trim")                            # water table / foundation
    s.band(X0,X1,Y0,Y1,4.55,4.95,mat="trim",off=0.14)        # belt course
    s.band(X0,X1,Y0,Y1,TOTAL-0.35,TOTAL,mat="trim",off=0.34) # cornice cap
    s.brackets(SOUTH,EAVE+0.15,n=17); s.brackets(WEST,EAVE+0.15,n=8)
    for t in BAYS:                                           # urn panels + medallions
        u=X0+(X1-X0)*t
        s.box(u-0.65,u+0.65,Y0-0.10,Y0+0.02,4.95,5.3,"trim")
        s.win(((u-0.3,Y0-0.06),(u+0.3,Y0-0.06)),0.5,0.55,8.65,9.2,"disc",mat="trim")
    s.box(-3.4,3.4,Y0-1.5,Y0,4.55,4.85,"trim")               # balcony slab
    s.rail(((-3.4,Y0-1.45),(3.4,Y0-1.45)),4.85,5.75,n=17)    # balustrade
    s.brackets((( -3.2,Y0-0.7),(3.2,Y0-0.7)),4.55,n=5)
    s.roof_shed_v(-2.6,2.6,Y0-5.2,Y0,3.1,3.9,over=0.05,mat="trim")  # entrance canopy to curb
    s.box(X0-0.35,X0-0.05,Y0+0.8,Y0+1.7,3.2,8.8,"accent")    # vertical BPOE sign, unlettered
    s.box(-1.9,1.9,Y0-0.14,Y0,4.35,4.75,"trim")              # BPOE 1353 legend panel
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: two tall stories, cornice 9.4 m, cap 10.3 m; plan documented 138x57 ft.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            texture_from_stage=3,wall_color_from_stage=3,
            extras={"held":True,"heldReason":"named footprint matches documented 138x57ft; pending-judge","footprintProblem":"none"}))
    import shutil
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"named footprint matches documented 138x57ft; pending-judge","footprintProblem":"none"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
