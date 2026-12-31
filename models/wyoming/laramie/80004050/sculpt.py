#!/usr/bin/env python3
"""Whipple-Lacey House, 300 E. 17th St., Cheyenne (80004050).
Evidence read/seen: NPS nomination Section 7 + Photos in shared Wyoming
NPS cache (fetched 2026-12-31; south front, south+west, west face,
chimney-breast detail; interiors not modelled). 2-1/2 story red-brick
house trimmed with cut stone, faces south, asymmetrical: large west
wing running south-to-north faced with a two-story bay window on the
front, central main entrance, east front windows under a front gable;
bracketed eaves/cornices, sharply peaked roofs, pierced/coffered
chimney pent on the west wall with a stained-glass window incorporated
into the double flue and diagonally placed stacks, single-story bay
window facing west. Text describes the original shallow front porch,
trefoil balcony and three-story tower-cupola in the past tense; the
1980 nomination photos show none of them, so the nomination-era
building is modelled without porch/cupola (recorded, not restored).
Match: top candidate 7eedf027 v1 named "Whipple-Lacey House"
(OSM, 236.9 m2, dist 2.7 m, score 62.3, name-sim 1.00); outline
18.2x19.0 m L-plan (front block + rear west wing) tracks the plan.
footprintProblem: none. Local frame ANG=26 (Cheyenne grid): u NE along
the south front, v NW; front v=-10.2, west u=-8.5.
Stages 1 massing/roofs, 2 openings/features, 3 stone trim/brackets.
No generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '7eedf027-7004-40bd-98ed-ff863f239b0a', 'version': 1, 'outline': [[-104.8124777, 41.1352093], [-104.8125061, 41.1351986], [-104.8124378, 41.1350966], [-104.8122465, 41.1351692], [-104.8122903, 41.1352342], [-104.8123323, 41.1352181], [-104.8123508, 41.1352455], [-104.8124133, 41.1352217], [-104.8124538, 41.1352819], [-104.8125118, 41.1352602], [-104.8124777, 41.1352093]]}]
REF="80004050"; NAME="Whipple-Lacey House"
GERS="7eedf027-7004-40bd-98ed-ff863f239b0a"
WALL=[0.55,0.28,0.22,1]; ROOF=[0.25,0.23,0.22,1]; ACCENT=[0.20,0.22,0.25,1]
TEXTURE="brick"; ANG=26; EAVE=7.8; TOTAL=11.6
ANCHOR=(-104.812402, 41.1352135)
WKB="0103000000010000000b000000ad8e77a2ff335ac0baced0894e9144403bd3951900345ac085bb0e304e91444030421dfbfe335ac080666bd84a9144409772bed8fb335ac097b66e394d914440ea567490fc335ac07e26b15a4f914440017f9d40fd335ac0e4a9a2d34e91444049b8358efd335ac031b77bb94f91444078955a94fe335ac0d29ad5f14e914440b320393eff335ac0d11ed4ea509144404d277e3100345ac0a7b9cb3450914440ad8e77a2ff335ac0baced0894e914440"
NOTE="Stage-5 fix: steepened intersecting gables, full east front gable at front plane, projecting canted bay with dark cap, chimney pent attached to west wall with coffered panel/stone-surround stained glass/diagonal corbelled stacks, bracketed front eaves; held pending re-judge."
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
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    seg=((u-w/2,v),(u+w/2,v)) if face in "SN" else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
MAIN=(-8.5,9.5,-10.2,2.3); REAR=(-6.0,-0.5,2.3,8.7)
BAY=[(-8.3,-10.7),(-4.3,-10.7),(-3.7,-9.2),(-3.7,-6.8),(-8.5,-6.8),(-8.5,-9.2)]
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0.5,-1.0)
    # Stage 1 massing: front block, rear west wing, two-story front bay,
    # intersecting steep gables, bay pyramid cap, east front gable.
    for (u0,u1,v0,v1) in (MAIN,REAR):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
    s.prism(BAY,0,EAVE,mat="wall")
    if stage>=5:  # sharply peaked intersecting gables (photo 1)
        s.roof_gable(*MAIN,EAVE,12.05,axis="u",over=0.45)
        s.roof_gable(-8.5,-3.9,-6.6,2.3,EAVE,12.25,axis="v",over=0.4)
        s.roof_gable(*REAR,EAVE,11.85,axis="v",over=0.4)
        # projecting canted bay, smaller dark metal-clad pyramid cap
        s.pyramid(-6.3,-8.8,1.9,1.75,EAVE,9.6,mat="trim")
        s.cone(-6.3,-8.8,0.2,9.65,10.25,mat="trim",seg=8)
        # full east front gable brought to the front wall plane
        s.box(2.6,8.6,-10.25,-6.7,EAVE,9.35,"wall")
        s.roof_gable(2.6,8.6,-10.25,-6.7,9.35,12.0,axis="v",over=0.35)
    else:
        s.roof_gable(*MAIN,EAVE,11.2,axis="u",over=0.45)
        s.roof_gable(-8.5,-3.9,-6.6,2.3,EAVE,11.4,axis="v",over=0.4)
        s.roof_gable(*REAR,EAVE,11.0,axis="v",over=0.4)
        s.pyramid(-6.3,-8.8,2.35,2.15,EAVE,10.45,mat="trim")
        s.cone(-6.3,-8.8,0.22,10.3,10.9,mat="trim",seg=8)
        s.box(2.6,8.6,-10.25,-8.4,EAVE,9.1,"wall")
        s.roof_gable(2.6,8.6,-10.25,-8.4,9.1,10.7,axis="v",over=0.35)
    # Single-story west bay (dining room) and west chimney pent mass.
    s.box(-9.4,-8.5,-1.2,2.4,0,3.7,"wall")
    s.roof_shed_u(-9.4,-8.5,-1.2,2.4,3.7,4.3,over=0.25)
    if stage>=5:  # pent attached to rear wing west wall (u=-6)
        s.box(-7.15,-5.9,4.45,6.55,0,9.9,"wall")
    else:
        s.box(-9.35,-8.3,4.45,6.55,0,9.9,"wall")
    if stage<2: return s
    # Stage 2 openings: bay windows both floors, central entry with
    # steps/transom, pointed upper window, east front 3x2, gable window.
    for h0,h1 in ((1.0,3.5),(4.7,7.1)):
        win(s,-6.3,-10.7,1.15,h0,h1)
        win(s,-7.9,-10.35,0.75,h0,h1); win(s,-4.7,-10.35,0.75,h0,h1)
        for u in (3.2,5.6,8.0): win(s,u,-10.2,0.95,h0,h1)
    win(s,-1.8,-10.2,1.5,0.45,3.3,kind="door")
    s.steps(((-0.6,-10.5),(-3.0,-10.5)),0.5,w=2.2,top=0.45,n=3)
    s.box(-2.75,-0.85,-10.38,-10.12,3.45,3.95,"trim")  # inscribed transom panel, no lettering
    win(s,-1.8,-10.2,0.95,4.7,7.2,kind="arch")
    win(s,5.6,-10.25,0.9,8.15 if stage>=5 else 8.0,9.95 if stage>=5 else 9.6,kind="arch")
    # West face: windows, west-bay windows, stained-glass chimney window.
    for v in (-4.5,-0.0,3.4,7.6):
        win(s,-8.5 if v<2.3 else -6.0,v,0.9,4.7,7.0,face="W")
    for v in (-0.4,1.6): win(s,-9.4,v,0.95,1.0,3.1,face="W")
    if stage>=5:
        win(s,-7.15,5.5,0.95,2.2,5.6,kind="arch",face="W")
        for du in (-0.55,0.55):  # diagonal stacks, corbelled pots
            s.chimney(-6.55+du,5.5+du,9.7,11.35,w=0.58,mat="wall")
            s.box(-6.55+du-0.42,-6.55+du+0.42,5.5+du-0.42,5.5+du+0.42,10.95,11.2,"trim")
            s.cyl(-6.55+du,5.5+du,0.22,11.3,11.75,mat="trim",seg=8)
    else:
        win(s,-9.35,5.5,0.95,2.2,5.6,kind="arch",face="W")
        for du in (-0.45,0.45):
            s.chimney(-8.85+du,5.5+du,9.7,11.3,w=0.55,mat="wall")
    # East and rear faces (regular tall windows; rear less documented).
    for v in (-7.5,-3.5,0.5):
        win(s,9.5,v,0.9,1.0,3.5,face="E"); win(s,9.5,v,0.9,4.7,7.0,face="E")
    for u in (-4.8,-1.8,2.0,5.5,8.0):
        v=8.7 if u<0 else 2.3
        win(s,u,v,0.9,1.0,3.5,face="N"); win(s,u,v,0.9,4.7,7.0,face="N")
    s.chimney(6.5,-3.0,10.2,11.6,w=0.85,mat="wall")
    s.chimney(-3.2,6.0,10.0,11.4,w=0.8,mat="wall")
    if stage<3: return s
    # Stage 3 materials: cut-stone base/sill bands, bracketed cornice,
    # stone window caps on the front, corner quoin strips.
    for rect in (MAIN,REAR):
        s.band(*rect,0,0.85,mat="trim",off=0.13)
        s.band(*rect,3.95,4.25,mat="trim",off=0.10)
        s.band(*rect,EAVE-0.5,EAVE,mat="trim",off=0.24)
    s.brackets(((9.5,-10.45),(-3.7,-10.45)),EAVE-0.5,n=12)
    s.brackets(((-8.75,2.3),(-8.75,-10.2)),EAVE-0.5,n=10)
    for u in (-6.3,-1.8,3.2,5.6,8.0):
        for h in (3.55,7.15):
            s.box(u-0.75,u+0.75,-10.42,-10.1,h,h+0.28,"trim")
    for (u,v) in ((-8.5,-10.2),(9.5,-10.2),(9.5,2.3),(-6.0,8.7)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,0,EAVE,"trim")
    if stage<5:
        # Coffered pent panel above the stained-glass window.
        s.box(-9.5,-9.28,4.85,6.15,6.0,8.6,"trim")
        s.box(-9.58,-9.42,5.1,5.9,6.4,8.2,"wall")
        return s
    # Stage 5: real coffered panel (stone frame, recessed coffers),
    # stone surround + pointed head on stained glass, pierced flue
    # slots, bay floor bands, bracketed eaves all round the front.
    s.box(-7.32,-7.14,4.8,6.2,5.95,8.75,"trim")
    for v0 in (4.98,5.52):
        for h0 in (6.18,6.95,7.72):
            s.box(-7.38,-7.3,v0,v0+0.42,h0,h0+0.58,"wall")
    win(s,-7.22,5.5,1.3,2.0,5.95,kind="arch",mat="trim",face="W")
    win(s,-7.26,5.5,0.95,2.2,5.6,kind="arch",face="W")
    s.box(-7.3,-7.16,5.28,5.72,5.95,6.55,"trim")       # pointed stone head
    for v in (4.72,6.28):                              # pierced flue slots
        s.box(-7.24,-7.12,v-0.11,v+0.11,3.2,5.4,"accent")
    s.box(-8.45,-4.15,-10.82,-10.62,3.72,4.02,"trim")  # bay floor band
    s.box(-8.45,-4.15,-10.82,-10.62,7.45,EAVE,"trim")  # bay cap band
    s.brackets(((9.5,-10.5),(-3.7,-10.5)),EAVE-0.18,n=16)
    s.brackets(((9.65,-10.2),(9.65,2.3)),EAVE-0.18,n=10)
    s.brackets(((-8.75,2.3),(-8.75,-10.2)),EAVE-0.18,n=12)
    s.brackets(((2.75,-10.45),(8.45,-10.45)),8.62,n=8)  # east gable eaves
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
