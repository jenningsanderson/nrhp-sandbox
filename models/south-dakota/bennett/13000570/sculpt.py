#!/usr/bin/env python3
"""Inland Theater, Martin (13000570). Art Deco theater 1939, 80x31 ft, blond brick south facade, triangular marquee, central ticket booth, paired doors, poster boards, two tall 2nd-floor windows, vertical brick motifs, INLAND sign, stepped parapet; stucco rear with corner exit doors. Top candidate rejected (10x10 m, wrong form); named candidate 530ee137 accepted. No generic generator, no photo textures, no Mapillary needed. Held pending re-judge after stage-5 fix."""
FOOTPRINTS=[
 {'gersId': '530ee137-3054-4c4d-849d-ef46e5a6289f', 'version': 1, 'outline': [[-101.7358289, 43.17548], [-101.7359785, 43.1754798], [-101.7359754, 43.1752687], [-101.7358258, 43.1752698], [-101.7358289, 43.17548]]},
]
import math, sys
from pathlib import Path
REF="13000570"; NAME="Inland Theater"
GERS="530ee137-3054-4c4d-849d-ef46e5a6289f"
ANG=0; EAVE=7.0; TOTAL=9.8
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.72, 0.16, 0.14, 1]; ACCENT=[0.16, 0.28, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-101.73590215, 43.175374575)
WKB="01030000000100000005000000e83c19d2176f59c0118dee2076964540c90391451a6f59c0e70d411f76964540466a90381a6f59c097416b346f96454065a318c5176f59c0fd7ca53d6f964540e83c19d2176f59c0118dee2076964540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Footprint x -6.2..6.2 (E-W), y -11.7..11.65 (S-N); facade south y=-11.65.
    # Documented 31 ft (9.4 m) width centred in too-big footprint (placement
    # unverified, flagged); depth uses footprint. Stage 5: red-white-blue
    # sign boards / blade lettering per judge.
    s.prism([(-4.7,-11.65),(4.7,-11.65),(4.7,11.65),(-4.7,11.65)],0,EAVE,mat="wall")
    s.box(-4.7,4.7,-11.65,11.65,EAVE-0.25,EAVE,mat="wall")  # flat roof
    s.box(-4.85,4.85,-11.85,-11.55,EAVE,EAVE+0.55,"wall")   # south parapet
    s.box(-1.6,1.6,-11.85,-11.55,EAVE+0.55,EAVE+0.95,"wall") # raised centre parapet
    S=((4.7,-11.65),(-4.7,-11.65))
    # Ticket booth: protruding glazed front + sidelights, wood-covered base
    s.box(-0.85,0.85,-12.05,-11.65,0,1.05,"roof")  # wood base (was glass block)
    s.box(-0.55,0.55,-12.08,-11.98,1.05,2.55,"accent")  # booth glass (blue)
    for x in (-0.72,0.72):
        s.box(x-0.11,x+0.11,-12.08,-11.98,1.05,2.55,"trim")  # sidelights
    s.win(S,0.30,1.7,0.1,2.6,"door"); s.win(S,0.70,1.7,0.1,2.6,"door")  # paired doors
    for x in (-3.76,3.76):
        # Poster board: brick soldier-course surround, light board, clear of
        # the tall 6/6 window above it
        s.box(x-0.88,x+0.88,-11.80,-11.62,0.75,2.85,"wall")
        s.box(x-0.72,x+0.72,-11.86,-11.76,0.92,2.68,"trim")
        s.box(x-0.88,x+0.88,-11.84,-11.64,2.85,3.02,"wall")  # soldier course
        s.win(((x+0.48,-11.65),(x-0.48,-11.65)),0.5,0.95,4.1,6.4,"rect")
        # Vertical decorative brick motif (brick, not trim) framing window
        for mx in (x-0.72,x+0.72):
            s.box(mx-0.14,mx+0.14,-11.84,-11.62,3.02,EAVE+0.35,"wall")
        s.box(x-0.86,x+0.86,-11.84,-11.62,EAVE+0.18,EAVE+0.35,"wall")
    # Triangular marquee ~2.4 m south: white sign boards on both slanted
    # sides, red cap/fascia, blue neon panel on the flat tip
    s.prism([(-2.6,-11.65),(2.6,-11.65),(0.45,-14.05),(-0.45,-14.05)],2.85,3.45,mat="trim",cap="roof")
    s.box(-0.45,0.45,-14.14,-14.02,2.92,3.38,"accent")       # blue tip panel
    s.box(-2.7,2.7,-11.82,-11.60,3.45,3.68,"roof")       # red fascia at wall
    for x in (-2.2,2.2):  # support rods/brackets to facade
        s.box(x-0.05,x+0.05,-13.1,-11.7,3.45,3.58,"roof")
        s.box(x-0.05,x+0.05,-11.78,-11.68,3.45,4.7,"roof")
    # INLAND blade: thin in x, projecting south, red frame, white inset
    # panels on both faces with stacked blue letter blocks (I-N-L-A-N-D)
    s.box(-0.10,0.10,-12.95,-11.65,3.45,9.35,"roof")
    s.box(-0.34,0.34,-13.05,-11.60,9.35,TOTAL,"roof")    # blade cap
    s.box(-0.30,0.30,-13.0,-11.62,3.30,3.55,"trim")        # blade foot on marquee
    for sx in (-1,1):
        x0,x1=(0.10,0.15) if sx>0 else (-0.15,-0.10)
        s.box(x0,x1,-12.82,-11.78,3.68,9.18,"trim")        # white panel
        for i in range(6):  # letter blocks, varied widths per letterform
            z=8.62-i*0.84; w=(0.16,0.42,0.36,0.42,0.42,0.40)[i]
            lx0,lx1=(0.15,0.20) if sx>0 else (-0.20,-0.15)
            s.box(lx0,lx1,-12.30-w/2,-12.30+w/2,z-0.30,z+0.30,"accent")
    for z in (5.2,7.4):  # blade support brackets back to facade
        s.box(-0.05,0.05,-11.95,-11.65,z,z+0.10,"roof")
    # Stucco rear (light overlay) with corner exit doors, vs blond-brick front
    s.box(-4.7,4.7,11.58,11.86,0,EAVE,"trim")
    N=((-4.7,11.86),(4.7,11.86))
    s.win(N,0.08,1.0,0.1,2.4,"door"); s.win(N,0.92,1.0,0.1,2.4,"door")
    s.band(-4.7,4.7,-11.65,11.65,0,0.45,mat="trim",off=0.04)  # concrete foundation
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending re-judge after stage-5 fix.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":'too-big',
                "heldReason":'held pending re-judge after stage-5 sign/marquee fix; stage-3 mean 2.90; too-big footprint, placement unverified'}))
