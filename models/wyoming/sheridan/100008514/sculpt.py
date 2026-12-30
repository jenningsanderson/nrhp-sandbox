#!/usr/bin/env python3
"""Stephen George Homestead, 86 Peno Rd, Sheridan (100008514).
Evidence: NPS Text/Photos NOT digitized. Substitute labelled evidence:
Sheridan Community Land Trust - 1881 log cabin, early-1900s Late Victorian
brick house (bricks baked on site), limestone English barn; substitute
photo of barn front viewed (stone gable front, diamond vent, central hay
door, split stable door with green Z-brace, small square windows, metal
roof). Complex of 4 contributing buildings.
Match: principal brick house = ce643583 v3 (17.4x16.0 m stepped plan,
Overture height 6.49 m, two-story massing); stone barn = cec98d0f v3
(17.5x11.4 m, NW of house). Top candidate e5cacd4a (38.6x10.7 m merged
long footprint S) is NOT modelled: identity (cabin+sheds merged) is not
defensibly separable, flagged as unmodelled complex member.
footprintProblem: barn Overture height 3.43 m understates the tall stone
barn in the photo; house roof form/porch typological (no house photo).
Anchor = house footprint ring vertex-mean. No arguments; no textures.
Stage 5 (HELD, pending re-judge): SCLT-hosted nomination form found
(2026-12-30) - only TWO contributing buildings (brick house + stone
barn) + 1 site; log cabin/garage/spring house are NOT contributing.
House is Gothic Revival, L-shaped gable roof, stone arch window lintels,
front door stone lintel over transom, late-20th-c. west addition where
screen porch was; barn 31x34 ft, front faces house, wooden addition
attached. Porch/dormer/chimneys/cornice removed; barn modelled at
9.45x10.36 m at east end of its footprint with low wooden addition
west; diamond vent + green Z-brace stable door on east gable front.
House fenestration/front orientation still provisional (no house photo)."""
FOOTPRINTS=[{'gersId':'ce643583-0aaa-4772-9f34-08fd1a39e9e1','version':3,'outline':[[-106.8971089,44.7749608],[-106.8971108,44.7750198],[-106.8972663,44.7750174],[-106.8972645,44.7749603],[-106.8973288,44.7749592],[-106.8973262,44.7748755],[-106.8972565,44.7748766],[-106.8972568,44.7748873],[-106.8971859,44.7748885],[-106.8971881,44.7749596],[-106.8971089,44.7749608]]},
{'gersId':'cec98d0f-bcc9-4162-98b3-6d0208a3a258','version':3,'outline':[[-106.89742,44.7750224],[-106.8974256,44.7751193],[-106.8976412,44.775113],[-106.8976356,44.7750161],[-106.89742,44.7750224]]}]
import sys
from pathlib import Path
REF="100008514"; NAME="George, Stephen, Homestead"; GERS="ce643583-0aaa-4772-9f34-08fd1a39e9e1"
EAVE=6.5; TOTAL=9.0
WALL=[0.58,0.30,0.22,1]; ROOF=[0.38,0.35,0.33,1]; ACCENT=[0.12,0.27,0.21,1]; TEXTURE="brick"
ANCHOR=(-106.89722928,44.7749405)
WKB="0103000000010000000b000000d69c723b6ab95ac04cd75dea31634640dbb86a436ab95ac051604bd9336346406393a1cf6cb95ac05d6a29c53363464028d714c86cb95ac063192ce6316346409270c6d56db95ac0feddf1dc3163464003b6deca6db95ac05f7cd11e2f634640e6e786a66cb95ac0c4b70b282f6346404507c9a76cb95ac0facacd812f634640abbb687e6bb95ac0f4c5de8b2f63464010f7a2876bb95ac052dc4ce031634640d69c723b6ab95ac04cd75dea31634640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(0)
# House u -7.9..9.5, v -7.2..8.8 (stepped). Barn centre offset (-23.8,+14.1),
# barn u -32.5..-15.1, v 8.4..19.8.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0.8,0.8)
    # Brick house: L-shaped gable roof (nomination). NE main block +
    # south wing = original; west part = late-20th-c. addition (lower).
    s.walls(-2.8,9.4,2.1,8.7,0,6.5)                       # house main (NE) block
    s.roof_gable(-2.8,9.4,2.1,8.7,6.5,9.0,axis="u",over=0.4)
    s.walls(-2.8,3.4,-7.1,2.1,0,5.6)                      # original south wing
    s.roof_gable(-2.8,3.4,-7.1,2.1,5.6,8.6,axis="v",over=0.4)
    s.walls(-7.8,-2.8,-7.1,2.1,0,3.1,mat="roof")          # west addition (weathered, provisional)
    s.roof_gable(-7.8,-2.8,-7.1,2.1,3.1,3.9,axis="u",over=0.3,gable="roof")
    s.B.c=s.T(-23.8,14.1)
    # Stone barn 31x34 ft (9.45x10.36 m) at east end of footprint,
    # front facing house; low wooden addition fills footprint west.
    s.walls(-25.6,-15.2,9.25,18.7,0,4.6,mat="trim")       # limestone barn (trim=stone)
    s.roof_gable(-25.6,-15.2,9.25,18.7,4.6,8.6,axis="u",over=0.4,mat="roof",gable="trim")
    s.walls(-32.4,-25.6,9.7,18.2,0,2.6,mat="roof")        # wooden addition (coop/stalls)
    s.roof_gable(-32.4,-25.6,9.7,18.2,2.6,4.2,axis="u",over=0.3,mat="roof",gable="roof")
    s.B.c=s.T(0.8,0.8)
    # House openings (provisional rhythm; stone arch lintels + front-door
    # transom/lintel are documented). No porch/dormer/chimney evidence.
    s.win(((-2.8,-7.1),(3.4,-7.1)),0.5,1.2,0.3,2.8,"door")
    for t in (0.16,0.84):
        s.win(((-2.8,-7.1),(3.4,-7.1)),t,1.0,1.2,2.9,"arch")
        s.win(((-2.8,-7.1),(3.4,-7.1)),t,1.0,3.8,5.3,"arch")
    s.win(((-2.8,-7.1),(3.4,-7.1)),0.5,1.0,3.8,5.3,"arch")
    for seg in (((9.4,2.1),(9.4,8.7)),((9.4,8.7),(-2.8,8.7)),((3.4,-7.1),(3.4,2.1))):
        for t in (0.3,0.7):
            s.win(seg,t,1.0,1.2,3.0,"arch"); s.win(seg,t,1.0,3.9,5.7,"arch")
    s.win(((-7.8,-7.1),(-2.8,-7.1)),0.5,1.6,1.0,2.4)      # addition window (provisional)
    # Barn EAST gable front (faces house) per photo + nomination:
    # diamond vent, hay door, split stable door with green Z-brace,
    # tall lower + square upper windows; 10 windows / 3 doors total.
    s.B.c=s.T(-23.8,14.1)
    seg=((-15.2,9.25),(-15.2,18.7))
    s.win(seg,0.5,1.6,0.2,2.6,"door")                  # split stable door
    for outline in ([(-.5,2.42),(.5,2.42),(.5,2.6),(-.5,2.6)],
                    [(-.5,1.32),(.34,2.42),(.5,2.42),(-.34,1.32)],
                    [(-.5,1.32),(.5,1.32),(.5,1.5),(-.5,1.5)]):  # green Z-brace
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,1.6,outline,"accent",0.12)
    s.win(seg,0.5,1.5,3.4,5.2,mat="wall")              # hay door (wood)
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,1.05,[(0,7.55),(.5,7.0),(0,6.45),(-.5,7.0)],"trim",0.06)
    s.B.poly(s.T(*seg[0]),s.T(*seg[1]),0.5,0.85,[(0,7.42),(.5,7.0),(0,6.58),(-.5,7.0)],"accent",0.1)
    for t in (0.18,0.82):
        s.win(seg,t,0.85,0.9,2.7); s.win(seg,t,0.85,3.7,4.9)
    for t in (0.3,0.75):                               # small side windows (photo)
        s.win(((-25.6,9.25),(-15.2,9.25)),t,0.75,2.0,3.2)
        s.win(((-15.2,18.7),(-25.6,18.7)),t,0.75,2.0,3.2)
    s.win(((-15.2,18.7),(-25.6,18.7)),0.52,1.0,0.2,2.4,"door")  # third door, north
    s.B.c=s.T(0.8,0.8)
    s.band(-2.8,9.4,2.1,8.7,0,0.6,mat="trim",off=0.06)       # stone foundation
    s.band(-2.8,3.4,-7.1,2.1,0,0.6,mat="trim",off=0.06)
    s.B.c=s.T(-23.8,14.1)
    s.box(-25.9,-15.0,13.82,14.12,8.55,8.72,"accent")        # barn ridge cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Red brick Gothic Revival house, L-gable asphalt roof, stone arch lintels; limestone barn 9.45x10.36 m, metal gable roof, diamond vent, green Z-brace door. House ridge 9.0 m; barn ridge 8.6 m.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage5 pending-rejudge; one-of-several complex, cabin noncontributing per nomination; see README"}))
