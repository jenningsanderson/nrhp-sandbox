#!/usr/bin/env python3
"""Cheyenne Flour Milling Company, 810-814 W. 23rd St., Cheyenne (03001024).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; WSW side, SE front/SW side, south front, front/side).
Original one-story flat-roof brick warehouse 40x32 ft (north) plus
two-story flat-roof 1927 addition 70x32 ft on south fronting W. 23rd St,
stepped brick parapet, dark-brick watertable/story band/cornice on south
facade, centered wood garage door flanked by pairs of 6-over-6 windows,
identical second-story windows, painted signboard above, basement
windows; west freight bays (middle sealed) and loading dock, east freight
bays under shed canopy with six barred second-story windows; one-story
cement-block east addition 38x14 ft connecting to small one-story brick
office 16x14 ft with chimney, parapet and multi-light window banks;
original north component with indented corbeled panels, sealed west bays,
three east garage bays.
Match: top candidate c393ac1c v2 named Cheyenne Flour Milling Company,
468.0 m2; L-shaped outline west strip 11.7x32.8 m plus east strip
16.8x4.9 m matches documented 32 ft width, 110 ft length and east
additions. footprintProblem none. ANG=26: u NE, v NW; south front v=-12.6.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': 'c393ac1c-42b1-46c4-9647-5e0eeabe6480', 'version': 2, 'outline': [[-104.8271107, 41.136508], [-104.8272366, 41.136462], [-104.8270648, 41.1361956], [-104.8267581, 41.1363077], [-104.8267834, 41.1363471], [-104.8269643, 41.1362809], [-104.8271107, 41.136508]]}]
REF="03001024"; NAME='Cheyenne Flour Milling Company'
GERS="c393ac1c-42b1-46c4-9647-5e0eeabe6480"
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.2, 0.22, 0.25, 1]
TEXTURE="brick"
ANCHOR=(-104.8269863, 41.1363502)
WKB="01030000000100000007000000fdaab761ef345ac039d219187991444079c3c771f1345ac0c9923996779144400feb32a1ee345ac0f7ed7fdb6e914440004dce9ae9345ac0b4d8dc87729144400bf8eb04ea345ac0c5b35fd27391444069ddabfbec345ac0e4480ca771914440fdaab761ef345ac039d2191879914440"
ANG=26
NOTE='Two-story 1927 south portion plus one-story north original and east additions; eave 7.6 m estimated from photos, parapet/chimney 8.2 m; pending judge (see README).'

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)


EAVE=7.6; TOTAL=8.2
TWO=(-13.4,-1.7,-12.6,8.7); ONE=(-13.4,-1.7,8.7,20.3)
CEMENT=(-1.7,9.9,-12.6,-7.7); OFFICE=(9.9,15.1,-12.6,-7.7)
def build(stage=3):
    s=sculptor(-7.5,0)
    # Stage 1 massing: two-story south, one-story north, east cement
    # block and brick office additions, flat roofs, office chimney.
    s.prism([(TWO[0],TWO[2]),(TWO[1],TWO[2]),(TWO[1],TWO[3]),(TWO[0],TWO[3])],0,EAVE,mat="wall",cap="roof")
    s.prism([(ONE[0],ONE[2]),(ONE[1],ONE[2]),(ONE[1],ONE[3]),(ONE[0],ONE[3])],0,4.6,mat="wall",cap="roof")
    s.prism([(CEMENT[0],CEMENT[2]),(CEMENT[1],CEMENT[2]),(CEMENT[1],CEMENT[3]),(CEMENT[0],CEMENT[3])],0,3.4,mat="trim",cap="roof")
    s.prism([(OFFICE[0],OFFICE[2]),(OFFICE[1],OFFICE[2]),(OFFICE[1],OFFICE[3]),(OFFICE[0],OFFICE[3])],0,3.8,mat="wall",cap="roof")
    s.chimney(13.8,-8.6,3.4,5.2,w=0.7,mat="wall")
    if stage<2: return s
    # Stage 2 openings: south facade garage door + paired 6/6 windows,
    # west/east freight bays, north panels, east addition windows/doors.
    win(s,-7.55,-12.6,3.0,0.1,3.2,"door",face="S")
    for u in (-11.8,-9.9,-5.2,-3.3):
        win(s,u,-12.6,1.1,1.4,3.1,face="S"); win(s,u,-12.6,1.1,4.6,6.4,face="S")
    for u in (-11.0,-4.2):
        win(s,u,-12.6,0.9,0.3,1.1,face="S")
    for v in (-9,-3,3,7):
        win(s,-13.4,v,2.6,0.2,3.2,"door" if v in (-9,7) else "rect",mat="accent" if v in (-9,7) else "trim",face="W")
    for v in (11.5,15,18.5):
        win(s,-13.4,v,2.4,0.4,3.4,face="W")
        win(s,-1.7,v,2.4,0.2,3.4,"door",face="E")
    for v in (-5,0,5):
        win(s,-1.7,v,2.6,0.2,3.2,"door",face="E")
    for v in (-10,-7,-4,-1,2,5):
        win(s,-1.7,v,1.0,4.8,6.5,face="E")
    s.box(-1.7,0.4,-6.5,6.5,3.35,3.55,"roof")  # east shed canopy
    s.box(-15.2,-13.4,-10,1,0,0.9,"trim")      # west loading dock
    for u in (-10.5,-4.5):
        win(s,u,20.3,2.6,0.6,3.8,face="N")
    for u in (1,4,7):
        win(s,u,-12.6,1.6,1.5,2.5,face="S")
    win(s,7.5,-7.7,2.4,0.2,2.9,"door",face="N"); win(s,2,-7.7,1.0,0.2,2.4,"door",face="N")
    for v in (-11.5,-10,-8.5):
        win(s,15.1,v,1.0,1.3,2.9,face="E")
    for u in (11,12.5,14):
        win(s,u,-7.7,1.0,1.3,2.9,face="N")
    win(s,12.5,-12.6,0.9,1.4,2.6,face="S")
    if stage<3: return s
    # Stage 3 materials: dark-brick south bands, stepped parapet,
    # signboard panels (lettering abstracted), corbeled panel frames.
    for h0,h1 in ((0,0.8),(3.5,3.95),(7.0,7.6)):
        s.box(-13.5,-1.6,-12.78,-12.55,h0,h1,"accent")
    for u0,u1,h in ((-13.4,-9.5,7.9),(-9.5,-5.6,8.2),(-5.6,-1.7,7.9)):
        s.box(u0,u1,-12.75,-12.45,7.6,h,"wall")
    s.box(-12.6,-2.5,-12.72,-12.58,6.55,7.0,"trim")   # south signboard
    for v in (-8,-1,6):
        s.box(-13.55,-13.4,v-2.2,v+2.2,4.6,6.6,"accent")  # west painted signs
    for rect,h in ((TWO,EAVE),(ONE,4.6),(OFFICE,3.8)):
        s.band(*rect,h-0.45,h,mat="wall",off=0.12)
    for v in (11.5,15,18.5):
        s.box(-13.52,-13.38,v-1.5,v+1.5,3.7,4.15,"trim")
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
