#!/usr/bin/env python3
"""Bishop House, 818 E. Second St., Casper (01000270). Evidence read/seen:
NPS nomination Section 7 + Photos (1998: south front with '818' on column,
east side, north/rear appendage + bulkhead, non-contributing garage),
fetched to shared Wyoming NPS cache 2026-12-30. 1907 two-and-one-half-story
brick Four Square, documented 36 ft square with rectangular rear (north)
appendage, hipped shingle roof, iron widow's walk, centered south attic
dormer, full-width south porch + upper balcony on four tapered Tuscan
columns and two pilasters, white trim/keystones, common-bond brick,
concrete foundation. South: centered entry with Palladian pediment,
sidelights, beveled leaded transom, radiating voussoirs/triple keystones,
flanking double-hung windows with leaded transoms; second story repeats,
French door to balcony over entry. East: three first-story, two second-story
windows. West near-mirror; one-story NE kitchen/sun-porch appendage
(glass-enclosed, column detail repeated), rear door. North: fewer/smaller
windows, bulkhead cellar door. Match: wyoming-matches.json had NO candidates
(NRHP point lat 42.488 is ~40 km south of Casper, apparently corrupt);
named 'Bishop House' footprint found in local Overture extract
overture-wy-00039.json at 818 E. Second St. position, but main rectangle
12.9x16.5 m vs documented 11.0 m square + porch/appendage, i.e. merged/
too-big (see README). Local frame u east / v north; origin = footprint ring
vertex-mean, never the NRHP point. No arguments; writes candidate.gltf
beside itself and copies it to rounds/stage-5.gltf (stages 1-3 in rounds/
are the earlier judged rounds and are not rewritten). Stage 5 (judge fix,
mean 3.1 HELD): main block shrunk to the documented 11.0x11.0 m square
inside the too-big footprint (porch strip kept south, appendage kept
north and extended south to meet the shrunk north wall), openings/dormer/
widow's walk re-spaced, brick texture carries the dark-red colour (no
near-white texture wash), trim whitened, entry pediment/sidelights/transom/
keystones strengthened, Tuscan columns tapered in stacked segments, dormer
cap hipped into the roof. No generic generator, no photo textures, no
Mapillary. Held, pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': '923d9fec-33f3-4d72-a0be-4af44a0c970e', 'version': 2, 'outline': [[-106.314711, 42.8490814], [-106.3147585, 42.8490818], [-106.3147607, 42.8489353], [-106.3146058, 42.848934], [-106.3146036, 42.8490791], [-106.3146232, 42.8490793], [-106.3146225, 42.849125], [-106.3147103, 42.8491258], [-106.314711, 42.8490814]]},
]
import math, sys
from pathlib import Path
REF="01000270"; NAME="Bishop House"
GERS="923d9fec-33f3-4d72-a0be-4af44a0c970e"
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.45,0.24,0.18,1]; ROOF=[0.16,0.15,0.15,1]; ACCENT=[0.10,0.11,0.13,1]; TEXTURE="brick"
ANCHOR=(-106.3146745,42.8490552)
WKB="01030000000100000009000000412c9b3924945ac02a5206b3ae6c4540d5e8d50025945ac07d5061b6ae6c45403a24100a25945ac0c1f572e9a96c454071885d8022945ac0323b8bdea96c45400c4d237722945ac0ca1bbb9fae6c454006a458c922945ac0f49a68a1ae6c45407d0569c622945ac0a69bc420b06c4540b88dab3624945ac04d987a27b06c4540412c9b3924945ac02a5206b3ae6c4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Footprint local metres: main rect x -7.1..5.83, y -13.49..2.96 (south porch
# strip y -13.49..-10.9 merged in), north appendage x -2.95..4.28, y 2.68..7.86.
X0,X1,Y0,Y1=-7.1,5.83,-10.9,2.96          # main house block (porch excluded)
CX=(X0+X1)/2                               # -0.635, entry/dormer centreline
SOUTH=((X0,Y0),(X1,Y0)); NORTH=((X1,Y1),(X0,Y1))
EAST=((X1,Y0),(X1,Y1)); WEST=((X0,Y1),(X0,Y0))
APP=(-2.95,4.28,2.68,7.86)                 # one-story rear appendage

def build(stage=5):
    # Stage 5: shrink main block to documented 36 ft (11.0 m) square,
    # centred on the old centreline; south wall 1.0 m north of stage-3 wall
    # (porch strip south kept), north wall at Y1=1.1, appendage extended
    # south to meet it (its footprint north/east/west edges kept).
    X0,X1,Y0,Y1,CX,SOUTH,NORTH,EAST,WEST,APP = (
        globals()["X0"],globals()["X1"],globals()["Y0"],globals()["Y1"],
        globals()["CX"],globals()["SOUTH"],globals()["NORTH"],
        globals()["EAST"],globals()["WEST"],globals()["APP"])
    if stage>=5:
        CX=-0.635; X0,X1=CX-5.5,CX+5.5; Y0,Y1=-9.9,1.1
        SOUTH=((X0,Y0),(X1,Y0)); NORTH=((X1,Y1),(X0,Y1))
        EAST=((X1,Y0),(X1,Y1)); WEST=((X0,Y1),(X0,Y0))
        APP=(-2.95,4.28,0.8,7.86)
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: main block, hip roof, rear appendage, porch deck.
    s.prism([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)],0,EAVE,mat="wall")
    s.roof_hip(X0,X1,Y0,Y1,EAVE,10.2,inset=4.6 if stage<5 else 4.3,over=0.45)
    ax0,ax1,ay0,ay1=APP
    s.prism([(ax0,ay0),(ax1,ay0),(ax1,ay1),(ax0,ay1)],0,3.3,mat="wall")
    s.roof_hip(ax0,ax1,ay0,ay1,3.3,4.9,inset=2.6,over=0.3)
    s.box(X0-0.35,X1+0.35,-13.49,Y0,0,0.55,"trim")        # concrete porch deck
    s.box(X0-0.5,X1+0.5,-13.65,Y0+0.1,3.55,3.85,"trim")   # balcony/porch roof slab
    if stage<2: return s
    # Stage 2 openings/features. South facade (t west->east).
    s.win(SOUTH,0.5,1.9,0.55,3.15,"door")                 # entry + sidelights
    s.win(SOUTH,0.5,1.9,3.15,3.5,"rect")                  # leaded transom/pediment zone
    for t in (0.17,0.83):                                 # flanking windows + transoms
        s.win(SOUTH,t,1.35,1.15,3.15,"rect"); s.win(SOUTH,t,1.35,3.15,3.45,"rect")
    for t in (0.17,0.83):                                 # second-story windows
        s.win(SOUTH,t,1.25,4.35,6.55,"rect")
    s.win(SOUTH,0.5,1.35,3.85,6.55,"door")                # French door to balcony
    # East side: three first-story, two second-story (photo + text).
    for t in (0.22,0.52,0.82): s.win(EAST,t,1.15,1.15,3.15,"rect")
    for t in (0.32,0.72): s.win(EAST,t,1.15,4.35,6.55,"rect")
    # West side near-mirror.
    for t in (0.18,0.48,0.78): s.win(WEST,t,1.15,1.15,3.15,"rect")
    for t in (0.28,0.68): s.win(WEST,t,1.15,4.35,6.55,"rect")
    # North: fewer, smaller windows.
    for t in (0.25,0.75): s.win(NORTH,t,0.95,4.6,6.4,"rect")
    s.win(NORTH,0.15,0.95,1.4,3.0,"rect")
    # Appendage: kitchen windows west/north, glass sun porch east end, rear door.
    s.win(((ax0,ay1),(ax0,ay0)),0.5,1.0,1.2,2.7,"rect")
    s.win(((ax1,ay0),(ax1,ay1)),0.35,1.6,0.9,2.9,"rect")  # sun-porch glazing
    s.win(((ax1,ay0),(ax1,ay1)),0.75,1.0,1.2,2.7,"rect")
    s.win(((ax1,ay1),(ax0,ay1)),0.3,1.05,0.2,2.6,"door")  # rear door
    s.win(((ax1,ay1),(ax0,ay1)),0.72,1.0,1.3,2.7,"rect")
    # Porch: four tapered Tuscan columns + two pilasters, steps, railings.
    for u in (X0+0.15,CX-2.6,CX+2.6,X1-0.15):
        if stage>=5:  # real taper: stacked segments narrowing upward
            for r,h0,h1 in ((0.28,0.55,1.55),(0.245,1.55,2.55),(0.21,2.55,3.55)):
                s.cyl(u,-13.15,r,h0,h1,mat="trim")
        else:
            s.column(u,-13.15,0.55,3.55,r=0.24,mat="trim")
    for u in (X0+0.15,X1-0.15):                            # pilasters at house wall
        s.box(u-0.22,u+0.22,Y0-0.35,Y0,0.55,3.55,"trim")
    s.steps(((CX-1.4,-13.49),(CX+1.4,-13.49)),0.5,w=2.6,top=0.55,n=3)
    s.rail(((X0-0.3,-13.4),(CX-1.5,-13.4)),0.55,1.45,n=14)   # porch railing W
    s.rail(((CX+1.5,-13.4),(X1+0.3,-13.4)),0.55,1.45,n=14)   # porch railing E
    s.rail(((X0-0.35,-13.5),(X1+0.35,-13.5)),3.85,4.75,n=30) # balcony railing
    for u in (X0-0.3,CX-2.6,CX+2.6,X1+0.3):                # balcony posts
        s.box(u-0.09,u+0.09,-13.59,-13.41,3.85,4.95,"trim")
    # Centered south attic dormer (three lights, flat/hip cap in photo).
    if stage>=5:  # narrower, hipped cap integrated with main hip
        s.box(CX-1.6,CX+1.6,Y0+0.7,Y0+3.0,7.55,9.5,"wall")
        s.roof_hip(CX-1.6,CX+1.6,Y0+0.7,Y0+3.0,9.5,10.1,inset=1.15,over=0.18)
        for du in (-1.0,0,1.0):
            s.win(((CX+du-0.42,Y0+0.68),(CX+du+0.42,Y0+0.68)),0.5,0.8,7.85,9.3,"rect")
        s.box(CX-1.72,CX+1.72,Y0+0.52,Y0+0.72,7.42,7.62,"trim")  # dormer sill band
    else:
        s.box(CX-1.85,CX+1.85,Y0+0.7,Y0+3.1,7.55,9.55,"wall")
        s.box(CX-2.05,CX+2.05,Y0+0.5,Y0+3.3,9.55,9.85,"roof")
        for du in (-1.15,0,1.15):
            s.win(((CX+du-0.45,Y0+0.68),(CX+du+0.45,Y0+0.68)),0.5,0.85,7.85,9.35,"rect")
    # Chimneys on east/west roof slopes (photos), brick (wall) material.
    if stage>=5:
        s.chimney(CX+3.1,-3.1,8.2,10.7,w=0.85,mat="wall")
        s.chimney(CX-3.1,-5.7,8.2,10.7,w=0.85,mat="wall")
    else:
        s.chimney(X1-1.1,-2.0,8.2,10.7,w=0.85,mat="wall")
        s.chimney(X0+1.1,-5.5,8.2,10.7,w=0.85,mat="wall")
    # Iron widow's walk: railed platform at ridge (re-centred stage 5).
    ww = (CX-1.35,CX+1.35,-5.9,-2.9) if stage>=5 else (CX-1.7,CX+1.7,-5.6,-2.4)
    s.box(ww[0],ww[1],ww[2],ww[3],10.05,10.2,"accent")
    for a,b in [((ww[0],ww[2]),(ww[1],ww[2])),((ww[1],ww[2]),(ww[1],ww[3])),
                ((ww[1],ww[3]),(ww[0],ww[3])),((ww[0],ww[3]),(ww[0],ww[2]))]:
        s.rail((a,b),10.2,10.95,n=8)
    # Bulkhead cellar door, north of appendage (photo).
    s.box(0.6,3.4,ay1,ay1+1.7,0,0.25,"trim")
    s.roof_shed_v(0.6,3.4,ay1,ay1+1.7,1.05,0.25,over=0.05,mat="trim")
    if stage<3: return s
    # Stage 3 materials/refinement: white trim bands, keystone ticks, foundation.
    s.band(X0,X1,Y0,Y1,6.72,7.0,mat="trim",off=0.14)       # eave cornice
    s.band(X0,X1,Y0,Y1,0,0.55,mat="trim",off=0.05)         # concrete foundation
    s.band(ax0,ax1,ay0,ay1,3.05,3.3,mat="trim",off=0.1)    # appendage cornice
    s.band(ax0,ax1,ay0,ay1,0,0.5,mat="trim",off=0.05)
    for t in (0.17,0.5,0.83):                              # south keystone ticks, both floors
        u=X0+(X1-X0)*t
        for z in (3.5,6.6):
            s.box(u-0.11,u+0.11,Y0-0.16,Y0,z,z+0.42,"trim")
            s.box(u-0.85,u-0.63,Y0-0.14,Y0,z-0.05,z+0.3,"trim")
            s.box(u+0.63,u+0.85,Y0-0.14,Y0,z-0.05,z+0.3,"trim")
    s.box(CX-1.25,CX+1.25,Y0-0.22,Y0,3.5,3.78,"trim")      # entry pediment band
    for u in (X0+0.15,CX-2.6,CX+2.6,X1-0.15):              # column capitals/bases
        s.box(u-0.32,u+0.32,-13.47,-12.83,3.3,3.55,"trim")
        s.box(u-0.32,u+0.32,-13.47,-12.83,0.55,0.8,"trim")
    if stage<5: return s
    # Stage 5 entry composition, legible at render scale: pediment with
    # triangular cap, sidelight strips, transom band, voussoir/keystone
    # ticks over entry + flanking windows on both south floors, lug sills.
    s.box(CX-1.5,CX+1.5,Y0-0.3,Y0,3.5,3.72,"trim")         # pediment entablature
    s.roof_gable(CX-1.5,CX+1.5,Y0-0.3,Y0+0.05,3.72,4.08,axis="v",over=0.04,mat="trim",gable="trim")
    for du in (-0.98,0.98):                                # sidelight frames
        s.box(CX+du-0.09,CX+du+0.09,Y0-0.14,Y0,0.55,3.15,"trim")
    s.box(CX-1.05,CX+1.05,Y0-0.16,Y0,3.12,3.28,"trim")     # transom head band
    for t in (0.17,0.5,0.83):
        u=X0+(X1-X0)*t
        for z in (3.55,6.62):                              # triple keystones, larger
            s.box(u-0.14,u+0.14,Y0-0.2,Y0,z,z+0.5,"trim")
            for du in (-0.72,0.72):
                s.box(u+du-0.11,u+du+0.11,Y0-0.17,Y0,z-0.08,z+0.34,"trim")
        for z in (1.02,4.22):                              # lug sills, south
            s.box(u-0.8,u+0.8,Y0-0.18,Y0,z,z+0.13,"trim")
    for seg,ts in ((EAST,(0.22,0.52,0.82)),(WEST,(0.18,0.48,0.78))):
        for t in ts:                                       # lug sills, sides
            v=Y0+(Y1-Y0)*t if seg is EAST else Y1-(Y1-Y0)*t
            x=X1 if seg is EAST else X0
            s.box(min(x,x+0.18) if seg is EAST else x-0.18,
                  max(x,x+0.18) if seg is EAST else x,v-0.7,v+0.7,1.02,1.15,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated: eave 7.0 m, hip ridge 10.2 m, widow's walk 10.6 m; documented 36 ft square + rear appendage; named footprint merged/too-big (see README).")
if __name__=="__main__":
    # Stage 5 only: candidate.gltf beside this script, copied byte-identical
    # to rounds/stage-5.gltf. Earlier rounds are not rewritten. No
    # texture_from_stage wash: the brick texture itself carries the dark-red
    # wall colour so brick/chimneys read red in render and glTF alike.
    import json, shutil
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big",
                "heldReason":"stage-5 judge fix; named footprint too-big vs documented 36ft square, main block shrunk to 11.0m square inside it; pending independent re-judge"}))
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim":  # white-painted trim/columns/keystones
            m["pbrMetallicRoughness"]["baseColorFactor"]=[0.96,0.95,0.92,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    (HERE/"rounds").mkdir(exist_ok=True)
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
