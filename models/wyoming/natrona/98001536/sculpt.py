#!/usr/bin/env python3
"""Casper Federal Building, 111 S. Wolcott St (98001536).
Evidence read/seen: NPS nomination Section 7 + Photos (1998: west front,
NW corner, frontispiece, north side, east rear, south side, rear dock),
fetched to shared Wyoming NPS cache 2026-12-30. 1932 Classical Revival,
massive three-story rectangle 158x87 ft (48.2x26.5 m), hip roof slate tiles,
red pressed brick + Wyoming sandstone trim, concrete foundation, raised
basement sandstone veneer to first-story spandrels, SE corner E. First /
S. Wolcott. West facade five bays: projecting central sandstone frontispiece,
arcade of three tall semicircular arches (keystones, recessed double doors
8 lights/leaf, patterned panels, stilted arch transoms, medallions between),
raised stone-veneer platform, cornice with FEDERAL BUILDING lettering, four
two-story engaged sandstone pilasters (23 ft) supporting entablature with
dentils + sandstone pediment; flat-arched 8/8 windows between pilasters.
Flanking bays 4 windows/story, slightly projecting quoined end bays 1/story;
first story 10/10 with semicircular arched transoms, keystones/imposts;
upper 8/8 flat arched, gauged brick lintels 2nd, stone keystones/sills;
horizontal 8-light basement windows in wells. North/south: quoined outer
bays 1 window/story flanking broad centre 5 upper / 4 + arched entrance
first story (south ramp, north stairs), belt course/cornice/frieze repeated,
flat-roofed brick dormer + fanlight north. East rear: hip-roof quoined
three-story end bays, flat-roof two-story inside bays enclosing light wells,
taller central slightly projecting two-story flat-roof bay, continuous belt
courses, mezzanine windows, blind arch + medallions centre, one-story flat
roof loading dock projecting centre (brick side walls, pole supports, stairs,
slab doors). Named footprint 29.9x48.8 m vs documented 26.5x48.2 m: length
exact, width ~3.4 m too wide (platform/dock merged into solid rectangle,
light wells not cut) -- main block modelled at documented width inside it.
Origin = footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf + rounds/stage-N. No generic generator, no photo textures,
no Mapillary. Pending-judge."""
FOOTPRINTS=[
 {'gersId': '88750eb2-8a4d-4e2b-b61b-a0cc3476e6a8', 'version': 2, 'outline': [[-106.323205, 42.8499749], [-106.3235696, 42.8499734], [-106.3235663, 42.8495336], [-106.3232017, 42.8495351], [-106.323205, 42.8499749]]},
]
import sys
from pathlib import Path
REF="98001536"; NAME="Casper Federal Building"
GERS="88750eb2-8a4d-4e2b-b61b-a0cc3476e6a8"
ANG=0; EAVE=14.6; TOTAL=17.6
WALL=[0.36,0.19,0.15,1]; ROOF=[0.30,0.32,0.36,1]; ACCENT=[0.15,0.18,0.22,1]; TEXTURE="brick"
ANCHOR=(-106.3233857,42.8497543)
WKB="01030000000100000005000000d6390664af945ac0dff53efacb6c4540b57e445db5945ac027bca9edcb6c45409d256d4fb5945ac0346d5a84bd6c4540bee02e56af945ac0eca6ef90bd6c4540d6390664af945ac0dff53efacb6c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Main block at documented 26.5 m width inside 29.9 m footprint; length 48.2.
X0,X1,Y0,Y1=-13.2,13.3,-24.1,24.1
WEST=((X0,Y1),(X0,Y0)); EAST=((X1,Y0),(X1,Y1)); NORTH=((X1,Y1),(X0,Y1)); SOUTH=((X0,Y0),(X1,Y0))
FLANK=[-19.5,-16.2,-12.9,-9.6,9.6,12.9,16.2,19.5]  # west flanking-bay windows (y)
ENDS=[-22.6,22.6]

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: main block, hip slate roof, frontispiece, rear bays/dock.
    s.box(X0,X1,Y0,Y1,0,EAVE,"wall")
    s.roof_hip(X0,X1,Y0,Y1,EAVE,TOTAL,10.5,over=0.35,mat="roof")
    s.box(X0-1.3,X0,-6.8,6.8,0,15.4,"trim")                   # sandstone frontispiece
    s.box(X1,X1+0.7,-5.5,5.5,0,10.8,"wall")                   # rear central bay
    s.box(X1,X1+2.2,-4.5,4.5,0,4.4,"wall")                    # loading dock
    s.box(X1,X1+2.35,-4.7,4.7,4.4,4.75,"roof")                # dock flat roof
    if stage<2: return s
    # Stage 2 openings. West frontispiece arcade: 3 arches + doors, 3 windows
    # between 4 pilasters on upper stories.
    for cy in (-4.3,0,4.3):
        s.win(((X0-1.3,cy-1.5),(X0-1.3,cy+1.5)),0.5,2.4,1.0,5.6,"arch")
        s.win(((X0-1.3,cy-1.1),(X0-1.3,cy+1.1)),0.5,1.9,1.0,3.9,"door")
    for cy in (-4.3,0,4.3):
        s.win(((X0-1.3,cy-1.1),(X0-1.3,cy+1.1)),0.5,1.7,7.0,10.2,"rect")
        s.win(((X0-1.3,cy-1.1),(X0-1.3,cy+1.1)),0.5,1.7,11.2,13.9,"rect")
    s.steps(((X0-3.6,-3.2),(X0-3.6,3.2)),0.5,w=5.6,top=1.0,n=4)  # raised platform steps
    # West flanking + end bays: arched-transom first story, 8/8 above, basement.
    for y in FLANK+ENDS:
        s.win(((X0,y-1),(X0,y+1)),0.5,1.5,1.6,5.4,"arch")
        s.win(((X0,y-1),(X0,y+1)),0.5,1.5,7.0,10.2,"rect")
        s.win(((X0,y-1),(X0,y+1)),0.5,1.5,11.2,13.9,"rect")
        s.win(((X0,y-1),(X0,y+1)),0.5,1.6,0.25,1.15,"rect")
    # North/south: quoined end bays + centre 5 upper / 4 + entrance first.
    for seg,sgn in ((NORTH,1),(SOUTH,-1)):
        yv=Y1 if sgn>0 else Y0
        for x in (-11.6,-7.6,-3.8,0,3.8,7.6,11.6):
            s.win(((x-1,yv),(x+1,yv)),0.5,1.5,7.0,10.2,"rect")
            s.win(((x-1,yv),(x+1,yv)),0.5,1.5,11.2,13.9,"rect")
        for x in (-11.6,-3.8,0,3.8,11.6):
            s.win(((x-1,yv),(x+1,yv)),0.5,1.5,1.6,5.4,"arch")
        s.win(((-8.9,yv),(-6.3,yv)),0.5,2.0,0.8,4.6,"arch")   # side entrance
        s.win(((-8.9,yv),(-6.3,yv)),0.5,1.7,0.8,3.6,"door")
    s.box(-9.2,-6.0,Y1,Y1+1.4,0,0.8,"trim")  # north entrance stoop
    # East rear: end bays full height, inside/centre mezzanine + upper windows.
    for y in ENDS+[-19.5,-16.2,16.2,19.5]:
        s.win(((X1,y-1),(X1,y+1)),0.5,1.5,1.6,5.4,"arch")
        s.win(((X1,y-1),(X1,y+1)),0.5,1.5,7.0,10.2,"rect")
        s.win(((X1,y-1),(X1,y+1)),0.5,1.5,11.2,13.9,"rect")
    for y in (-12.5,-9.5,9.5,12.5):
        s.win(((X1,y-1),(X1,y+1)),0.5,1.5,2.2,4.2,"rect")     # mezzanine rows
        s.win(((X1,y-1),(X1,y+1)),0.5,1.5,7.0,10.2,"rect")
    for y in (-3.2,3.2):
        s.win(((X1+0.7,y-1.1),(X1+0.7,y+1.1)),0.5,1.7,6.6,10.0,"arch")
    s.win(((X1+2.2,-1.4),(X1+2.2,1.4)),0.5,2.2,1.2,3.8,"door")  # dock slab doors
    s.dormer(0,Y1-3.4,"N",15.2,w=1.6,h=1.6,depth=1.6)         # north dormer + fanlight approx
    if stage<3: return s
    # Stage 3 materials/refinement: sandstone base, belt course, cornice/frieze,
    # quoins, pilasters, pediment, lettering panel, medallions.
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,1.5,mat="trim")  # sandstone basement veneer
    s.band(X0,X1,Y0,Y1,5.9,6.45,mat="trim",off=0.14)          # belt course 1st/2nd
    s.band(X0,X1,Y0,Y1,13.95,14.6,mat="trim",off=0.20)        # frieze + cornice
    for cx,cy in ((X0,Y0),(X0,Y1),(X1,Y0),(X1,Y1)):           # quoins (corner stacks)
        for i in range(7):
            s.box(cx-0.42,cx+0.42,cy-0.42,cy+0.42,1.6+i*1.85,2.35+i*1.85,"trim")
    for cy in (-6.4,-2.15,2.15,6.4):                          # 4 engaged pilasters
        s.box(X0-1.55,X0-1.15,cy-0.55,cy+0.55,6.45,13.55,"trim")
    s.box(X0-1.55,X0-1.05,-7.1,7.1,13.55,14.25,"trim")        # entablature
    s.brackets(((X0-1.45,-6.8),(X0-1.45,6.8)),13.55,n=15)     # dentils approx
    s.roof_gable(X0-1.5,X0-0.1,-7.1,7.1,14.25,16.3,axis="u",over=0.08,mat="trim",gable="trim")  # pediment
    s.box(X0-1.48,X0-1.28,-6.6,6.6,5.95,6.4,"accent")         # FEDERAL BUILDING lettering panel
    for cy in (-2.15,2.15):                                   # arcade medallions
        s.win(((X0-1.42,cy-0.4),(X0-1.42,cy+0.4)),0.5,0.75,4.6,5.4,"disc",mat="trim")
    s.box(X0-3.4,X0-1.3,-6.8,6.8,0,1.0,"trim")                # raised platform
    s.band(X1,X1+0.7,-5.5,5.5,10.45,10.8,mat="trim",off=0.08) # rear centre coping
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: three stories + raised basement, cornice 14.6 m, hip ridge 17.6 m; plan documented 158x87 ft.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            texture_from_stage=3,wall_color_from_stage=3,
            extras={"held":True,"heldReason":"named footprint length exact, width 3.4m too wide solid; pending-judge","footprintProblem":"too-big"}))
    import shutil
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"named footprint length exact, width 3.4m too wide solid; pending-judge","footprintProblem":"too-big"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
