#!/usr/bin/env python3
"""City and County Building, 19th St and Carey Ave, Cheyenne (78002828).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-31 (south/front facade looking NE, east and
north facades looking SW, courtroom/door interiors). Three-story
rectangular Classic Revival building 1917-19, 81x127 ft, composite
construction: rusticated limestone base with arched first-floor windows
in relief, brick veneer from top of base to roofline, pediments at the
entrances, twelve Ionic columns (eight on the south facade, four on the
east) with distinct bases, large-volute capitals, slender slightly
tapered smooth shafts, flat reinforced-concrete slab roof. A single-story
1957 annex at the southwest corner is explicitly NOT part of the historic
building in the nomination and is not modelled.
Match: wyoming-matches.json top candidate f75458e8 v1 named "Historic
County Courthouse" (OSM, 957.7 m2, score 90, point-in-footprint);
outline 38.8x24.9 m in local frame vs documented 127x81 ft
(38.7x24.7 m) -- exact. footprintProblem: none.
Local frame u ENE along the south front (26.5 deg), v NW to rear; south
front v=-12.5, east end u=+19.4. Origin = footprint ring vertex-mean,
never NRHP point. Stages 1 massing, 2 openings/features, 3 materials;
candidate.gltf == rounds/stage-3.gltf. No generic generator, no photo
textures, no Mapillary. Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': 'f75458e8-3f0d-44d4-b140-864897c24437', 'version': 1, 'outline': [[-104.8186451, 41.1352479], [-104.8190555, 41.1350944], [-104.8189267, 41.1348944], [-104.818511, 41.1350479], [-104.8186451, 41.1352479]]}]
import sys
from pathlib import Path
REF="78002828"; NAME="City and County Building"
GERS="f75458e8-3f0d-44d4-b140-864897c24437"
ANG=26.5; EAVE=14.6; TOTAL=15.6
WALL=[0.55,0.32,0.24,1]; ROOF=[0.35,0.34,0.33,1]; ACCENT=[0.16,0.20,0.24,1]
TEXTURE="brick"
ANCHOR=(-104.8187846, 41.1350712)
WKB="01030000000100000005000000f6e16aae64345ac025ad9dcd4f914440f986c2676b345ac0b6eff6c54a9144408f94884b69345ac0ef343e3844914440a41af67b62345ac05ef2e43f49914440f6e16aae64345ac025ad9dcd4f914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
BLK=(-19.4,19.4,-12.5,12.4)  # outline 38.8 x 24.9 m = documented 127x81 ft
SOUTH_BAYS=[-17.5+4.375*i for i in range(9)]   # 9 bays, 8 Ionic columns between
EAST_BAYS=[-9.0+4.5*i for i in range(5)]       # 5 bays, 4 Ionic columns between

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Stage 1 massing: three-story rectangular block, flat slab roof,
    # entrance pediment blocks south and east. (1957 SW annex excluded.)
    s.prism([(BLK[0],BLK[2]),(BLK[1],BLK[2]),(BLK[1],BLK[3]),(BLK[0],BLK[3])],
            0,EAVE,mat="wall")
    s.box(BLK[0]-0.3,BLK[1]+0.3,BLK[2]-0.3,BLK[3]+0.3,EAVE,EAVE+0.45,"roof")
    s.box(-2.6,2.6,BLK[2]-0.55,BLK[2]+0.4,0,4.3,"wall")   # south entrance bay
    s.box(BLK[1]-0.4,BLK[1]+0.55,-2.6,2.6,0,4.3,"wall")   # east entrance bay
    if stage<2: return s
    # Stage 2 openings/features: arched ground floor in the rusticated
    # base, tall paired upper windows, frieze lights, Ionic columns.
    def winS(u,v,w,h0,h1,kind="rect"):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
    def winN(u,v,w,h0,h1,kind="rect"):
        s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
    def winE(u,v,w,h0,h1,kind="rect"):
        s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
    def winW(u,v,w,h0,h1,kind="rect"):
        s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
    # South front (ground windows sit proud of the stage-3 base band).
    for u in SOUTH_BAYS:
        if abs(u)>0.1:
            winS(u,BLK[2]-0.22,1.7,0.95,3.35,"arch")
        winS(u,BLK[2],1.85,5.1,8.3); winS(u,BLK[2],1.85,9.5,12.5)
        winS(u,BLK[2],1.1,13.15,13.95)
    # Eight Ionic columns between the south bays, base to entablature.
    for i in range(8):
        u=-15.3+4.375*i
        s.column(u,BLK[2]-0.42,3.9,13.0,r=0.34,mat="trim")
        s.box(u-0.5,u+0.5,BLK[2]-0.75,BLK[2]-0.1,3.55,3.95,"trim")
        s.box(u-0.52,u+0.52,BLK[2]-0.78,BLK[2]-0.08,12.95,13.4,"trim")
    # East end: five bays, four Ionic columns.
    for v in EAST_BAYS:
        if abs(v)>0.1:
            winE(BLK[1]+0.22,v,1.7,0.95,3.35,"arch")
        winE(BLK[1],v,1.85,5.1,8.3); winE(BLK[1],v,1.85,9.5,12.5)
        winE(BLK[1],v,1.1,13.15,13.95)
    for i in range(4):
        v=-6.75+4.5*i
        s.column(BLK[1]+0.42,v,3.9,13.0,r=0.34,mat="trim")
        s.box(BLK[1]+0.1,BLK[1]+0.75,v-0.5,v+0.5,3.55,3.95,"trim")
        s.box(BLK[1]+0.08,BLK[1]+0.78,v-0.52,v+0.52,12.95,13.4,"trim")
    # North and west faces: same window rhythm, no columns (photos).
    for u in SOUTH_BAYS:
        winN(u,BLK[3]+0.22,1.7,0.95,3.35,"arch")
        winN(u,BLK[3],1.85,5.1,8.3); winN(u,BLK[3],1.85,9.5,12.5)
        winN(u,BLK[3],1.1,13.15,13.95)
    for v in EAST_BAYS:
        winW(BLK[0]-0.22,v,1.7,0.95,3.35,"arch")
        winW(BLK[0],v,1.85,5.1,8.3); winW(BLK[0],v,1.85,9.5,12.5)
        winW(BLK[0],v,1.1,13.15,13.95)
    # Entrances with steps (pediments finished stage 3).
    s.win(((1.1,BLK[2]-0.55),(-1.1,BLK[2]-0.55)),0.5,2.0,0.35,3.5,"door")
    s.steps(((1.7,BLK[2]-0.65),(-1.7,BLK[2]-0.65)),0.5,w=3.0,top=0.35,n=2)
    s.win(((BLK[1]+0.55,1.1),(BLK[1]+0.55,-1.1)),0.5,2.0,0.35,3.5,"door")
    s.steps(((BLK[1]+0.65,1.7),(BLK[1]+0.65,-1.7)),0.5,w=3.0,top=0.35,n=2)
    # Circular seal on the north parapet (east/north photo).
    winN(0.0,BLK[3],1.15,14.0,15.15,"disc")
    if stage<3: return s
    # Stage 3 materials/refinement: rusticated limestone base, string
    # courses, bracketed cornice/entablature, entrance pediments.
    s.band(BLK[0],BLK[1],BLK[2],BLK[3],0,3.6,mat="trim",off=0.14)
    for h in (0.6,1.2,1.8,2.4,3.0):  # rustication joints, behind window trim
        s.band(BLK[0],BLK[1],BLK[2],BLK[3],h,h+0.07,mat="wall",off=0.155)
    s.band(BLK[0],BLK[1],BLK[2],BLK[3],3.6,3.95,mat="trim",off=0.22)
    s.band(BLK[0],BLK[1],BLK[2],BLK[3],8.55,8.9,mat="trim",off=0.16)
    s.band(BLK[0],BLK[1],BLK[2],BLK[3],13.95,EAVE,mat="trim",off=0.34)
    s.brackets(((BLK[1],BLK[2]-0.3),(BLK[0],BLK[2]-0.3)),13.95,n=22)
    s.brackets(((BLK[1]+0.3,BLK[3]),(BLK[1]+0.3,BLK[2])),13.95,n=14)
    # Entrance pediments: entablature slab + triangular gable cap.
    s.box(-3.0,3.0,BLK[2]-0.85,BLK[2]+0.2,4.3,4.7,"trim")
    s.roof_gable(-3.0,3.0,BLK[2]-0.85,BLK[2]+0.2,4.7,5.9,axis="v",over=0.12,gable="trim")
    s.box(BLK[1]-0.2,BLK[1]+0.85,-3.0,3.0,4.3,4.7,"trim")
    s.roof_gable(BLK[1]-0.2,BLK[1]+0.85,-3.0,3.0,4.7,5.9,axis="u",over=0.12,gable="trim")
    # Corner pilaster strips.
    for u in (BLK[0],BLK[1]):
        for v in (BLK[2],BLK[3]):
            s.box(u-0.42,u+0.42,v-0.42,v+0.42,3.95,13.95,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented 81x127 ft three-story Classic Revival, flat slab roof; eave/parapet 14.6-15.6 m estimated from photos (no documented height); 1957 SW annex excluded per nomination; pending judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,
            extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
