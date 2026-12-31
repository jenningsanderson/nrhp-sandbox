#!/usr/bin/env python3
"""US Post Office--Powell Main, 270 N. Bent St., Powell (87000787).
Evidence read/seen: NPS nomination Section 7 (Item 7 continuation) + Photos
(1984: view to SW, east front '270', view to NW, lobby mural), fetched to
shared Wyoming NPS cache 2026-12-30. 1937 one-story (raised basement) red
brick Stripped Classical post office, flat built-up roof behind plain brick
parapet with sandstone coping; symmetrical five-bay east front, recessed
central three bays, doubled entry with 3-light transom, flanking 3-over-3
double-hung sash with plain sandstone panel below and bas-relief panel above
(locomotive/ship/airplane), end bays with flat sandstone lintels/sills,
sandstone water table + belt course at bay tops, six granite entry steps,
iron/bronze railings, torch lanterns on buttresses flanking stairs. North
and south sides identical five bays. 1973 rear (west) one-story red-brick
addition, lower, flat roof, cast-stone coping: south three vehicle overhead
doors + smaller overhead door to raised loading platform + pedestrian door;
north two overhead doors + fixed metal sash. Match: wyoming-matches.json
top candidate named 'United States Post Office', score 53.4, dist 0.3 m;
footprint T-plan = original block east + narrower rear addition west,
exactly as documented. Local frame u east / v north; origin = footprint
ring vertex-mean, never the NRHP point. No arguments; writes
rounds/stage-1..3.gltf and candidate.gltf byte-identical to stage 3.
Brick texture carries the red wall colour (no near-white texture wash).
No generic generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[
 {'gersId': 'b388464c-8792-4a7e-bd0a-427e7f73f997', 'version': 2, 'outline': [[-108.7577909, 44.7551329], [-108.7577918, 44.755312], [-108.7580409, 44.7553113], [-108.7580407, 44.755271], [-108.7582771, 44.7552704], [-108.7582766, 44.755178], [-108.7580289, 44.7551786], [-108.7580286, 44.7551323], [-108.7577909, 44.7551329]]},
]
import math, sys
from pathlib import Path
REF="87000787"; NAME="US Post Office--Powell Main"
GERS="b388464c-8792-4a7e-bd0a-427e7f73f997"
ANG=0; EAVE=5.6; TOTAL=5.9
WALL=[0.46,0.22,0.16,1]; ROOF=[0.30,0.29,0.28,1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
TRIM=[0.82,0.76,0.64,1]  # sandstone trim/coping/panels
ANCHOR=(-108.7580344,44.7552233)
WKB="01030000000100000009000000362d67a57f305bc01bd1e231a8604640548b2da97f305bc060234910ae604640f2a1fabd83305bc04ee6690aae6046405de223bd83305bc0014f5ab8ac6046409173ac9c87305bc084d151b3ac6046409d94939a87305bc0505436aca960464010bba58b83305bc0cdd13eb1a9604640b19b638a83305bc09e53da2ca8604640362d67a57f305bc01bd1e231a8604640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres: original block x -0.5..19.25, y -10.0..9.8
# (19.8 m five-bay east front); 1973 addition x -19.2..0.45, y -5.0..5.25.
X0,X1,Y0,Y1=-0.5,19.25,-10.0,9.8
AX0,AX1,AY0,AY1=-19.2,0.45,-5.0,5.25
EAST=((X1,Y0),(X1,Y1)); NORTH=((X1,Y1),(X0,Y1)); SOUTH=((X0,Y0),(X1,Y0))
ADD_S=((AX0,AY0),(AX1,AY0)); ADD_N=((AX1,AY1),(AX0,AY1)); ADD_W=((AX0,AY1),(AX0,AY0))

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: original block + parapet cap, lower rear addition.
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,EAVE,mat="wall",cap="roof")
    s.prism([(AX0,AY0),(AX1,AY0),(AX1,AY1),(AX0,AY1)],0,4.2,mat="wall",cap="roof")
    s.box(X1,X1+1.6,-2.2,2.2,0,0.95,"trim")            # granite entry landing
    if stage<2: return s
    # Stage 2 openings/features. East front five bays (t south->north).
    s.win(EAST,0.5,2.0,0.95,3.35,"door")               # doubled entry
    s.win(EAST,0.5,2.0,3.35,3.85,"rect")               # 3-light transom
    for t in (0.3,0.7):                                # flanking bays
        s.win(EAST,t,1.9,1.55,3.85,"rect")
    for t in (0.1,0.9):                                # end bays
        s.win(EAST,t,1.5,1.55,3.85,"rect")
    # North/south sides: five bays each (identical per Section 7).
    for seg in (NORTH,SOUTH):
        for t in (0.12,0.31,0.5,0.69,0.88):
            s.win(seg,t,1.5,1.55,3.85,"rect")
    # Raised-basement slit windows, east + sides.
    for t in (0.1,0.3,0.7,0.9): s.win(EAST,t,1.1,0.25,0.85,"rect")
    for seg in (NORTH,SOUTH):
        for t in (0.31,0.69): s.win(seg,t,1.1,0.25,0.85,"rect")
    # Entry steps (six granite), buttresses + torch lanterns, railings.
    s.steps(((X1+1.6,-1.6),(X1+1.6,1.6)),0.5,w=3.2,top=0.95,n=6)
    for v in (-2.55,2.55):
        s.box(X1,X1+1.7,v-0.35,v+0.35,0,1.35,"trim")   # buttress
        s.cyl(X1+1.25,v,0.16,1.35,2.15,mat="accent")   # torch lantern
        s.cone(X1+1.25,v,0.30,2.15,2.5,mat="accent")
    s.rail(((X1+1.55,-2.1),(X1+2.6,-2.1)),0.35,1.25,n=5)
    s.rail(((X1+1.55,2.1),(X1+2.6,2.1)),0.35,1.25,n=5)
    # Chimney on original block roof (NW photo), brick.
    s.chimney(3.5,6.5,5.2,7.0,w=1.1,mat="wall")
    # 1973 addition: south 3 vehicle overhead doors + small overhead +
    # pedestrian door; north 2 overhead doors + fixed sash; west plain.
    for t in (0.18,0.42,0.66): s.win(ADD_S,t,3.0,0.15,3.1,"door")
    s.win(ADD_S,0.86,1.8,0.9,3.1,"door")               # to loading platform
    s.win(ADD_S,0.96,0.95,0.15,2.3,"door")             # pedestrian
    for t in (0.3,0.62): s.win(ADD_N,t,3.0,0.9,3.4,"door")
    s.win(ADD_N,0.88,1.2,1.6,2.9,"rect")
    if stage<3: return s
    # Stage 3 materials: sandstone water table, belt course, coping,
    # bas-relief/plain panels, lintels/sills, addition coping.
    s.band(X0,X1,Y0,Y1,1.02,1.28,mat="trim",off=0.09)  # water table
    s.band(X0,X1,Y0,Y1,4.02,4.28,mat="trim",off=0.09)  # belt course
    s.band(X0,X1,Y0,Y1,5.32,5.62,mat="trim",off=0.13)  # sandstone coping
    s.band(AX0,AX1,AY0,AY1,3.98,4.22,mat="trim",off=0.1)
    s.band(AX0,AX1,AY0,AY1,0,0.5,mat="trim",off=0.05)
    for t in (0.3,0.5,0.7):                            # relief panels above
        v=Y0+(Y1-Y0)*t                                 # central bays + plain
        s.box(X1,X1+0.14,v-0.95,v+0.95,4.35,5.15,"trim")
        if t!=0.5: s.box(X1,X1+0.12,v-0.95,v+0.95,0.55,1.45,"trim")
    for t in (0.1,0.9):                                # end-bay lintel/sill
        v=Y0+(Y1-Y0)*t
        s.box(X1,X1+0.14,v-0.9,v+0.9,3.92,4.18,"trim")
        s.box(X1,X1+0.14,v-0.9,v+0.9,1.28,1.5,"trim")
    # Recessed central-three-bay suggestion: shallow piers between bays.
    for v in (-3.96,3.96):
        s.box(X1-0.05,X1+0.18,v-0.3,v+0.3,0.95,4.28,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: parapet 5.6 m (Overture height 5.42 m), 1973 addition 4.2 m; footprint T-plan original block + rear addition.")
if __name__=="__main__":
    import json, shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2,3):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"stage":st,"footprintProblem":"none",
                    "heldReason":"stage 1-3 sculpt; pending independent judge"}))
        p=HERE/"rounds"/f"stage-{st}.gltf"; d=json.loads(p.read_text())
        for m in d["materials"]:
            if m["name"]=="trim":
                m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
        p.write_text(json.dumps(d,separators=(",",":")))
    shutil.copyfile(HERE/"rounds"/"stage-3.gltf",HERE/"candidate.gltf")
