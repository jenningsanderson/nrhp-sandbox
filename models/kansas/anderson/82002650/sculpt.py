#!/usr/bin/env python3
"""Shelley-Tipton House (82002650), 812 W. 4th St., Garnett.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Two-story Italianate
wood-frame house, ~40 ft square, lap siding, dressed-stone foundation, low
hipped asphalt roof with central cupola (metal roof, louvered shutters),
three-bay north facade with projecting central bay and double entrance doors,
single-story full-front porch with jig-saw work/scrolled brackets/chamfered
posts, arched-head windows with hood moldings (front 4/4), east bay window,
bracketed/dentil cornice, west chimney, simpler rear porch. Outbuildings
(milkhouse/garage south) not modelled - matched building only.
MATCH: named candidate 716dd33c v1 score 58.8, dist 6.2 m, area 122.5 m2,
name-sim 1.00, span 10.3x13.6 m, hipped roof_shape. Anchor = ring vertex-mean.
Frame: u east, v north, front facade north (+v). No procedural generator."""
import sys
from pathlib import Path
REF="82002650"; NAME="Shelley-Tipton House"; GERS="716dd33c-ff05-4c9f-ad1c-139ec1cb1bd6"
ANG=0.0; EAVE=6.8; TOTAL=11.8; W=10.2; D=11.0
WALL=[0.93,0.90,0.82,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.18,0.20,0.22,1]; TEXTURE="clapboard"
ANCHOR=(-95.25661107,38.28072667)
FOOTPRINTS=[{'gersId':'716dd33c-ff05-4c9f-ad1c-139ec1cb1bd6','version':1,'outline':[[-95.256549,38.2806553],[-95.2565471,38.2807626],[-95.2565826,38.280763],[-95.2565823,38.2807775],[-95.2566247,38.2807779],[-95.256625,38.2807632],[-95.2566637,38.2807636],[-95.2566651,38.2806738],[-95.2566355,38.2806736],[-95.2566357,38.2806562],[-95.256549,38.2806553]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000094347f4c6bd057c07b794b83ec2343408e1887446bd057c050786407f023434040ee6cd96bd057c0a376bf0af0234340e1ce2ad86bd057c0f0f96184f02343402276018a6cd057c043f8bc87f02343408195438b6cd057c0cdf56c0cf02343408164952d6dd057c020f4c70ff023434093a174336dd057c00aec7b1eed23434087df4db76cd057c0e06cce1ced2343401c9f24b86cd057c0b735d88aec23434094347f4c6bd057c07b794b83ec234340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((-5.1,5.5),(5.1,5.5)); Bk=((5.1,-5.5),(-5.1,-5.5))
Lf=((-5.1,-5.5),(-5.1,5.5)); Rt=((5.1,5.5),(5.1,-5.5))
CB=((-1.8,6.15),(1.8,6.15))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing
    s.walls(-5.1,5.1,-5.5,5.5,0,EAVE)
    s.walls(-1.8,1.8,5.5,6.15,0,EAVE)  # projecting central bay
    s.roof_hip(-5.1,5.1,-5.5,5.5,EAVE,8.6,inset=3.2,over=0.45)
    s.walls(-1.15,1.15,-1.15,1.15,8.3,10.5)  # cupola
    s.pyramid(0,0,1.45,1.45,10.5,TOTAL)
    s.box(5.1,5.95,-1.3,1.3,0,3.4,mat='wall')  # east bay window
    s.roof_hip(5.1,5.95,-1.3,1.3,3.4,3.95,inset=0.4,over=0.15)
    # STAGE2 openings
    s.win(CB,0.5,1.7,0.8,3.1,'door')
    s.win(CB,0.5,1.1,4.2,6.2,'arch')
    for t in (0.17,0.83):
        s.win(F,t,1.0,1.3,3.3,'arch'); s.win(F,t,1.0,4.2,6.2,'arch')
    for seg in (Lf,Rt):
        for t in (0.2,0.8):
            s.win(seg,t,0.95,1.3,3.3,'arch'); s.win(seg,t,0.95,4.2,6.2,'arch')
    s.win(Rt,0.5,1.3,1.2,3.2,'arch')  # east bay window light (approx on wall line)
    for t in (0.25,0.75):
        s.win(Bk,t,0.95,1.3,3.3,'arch'); s.win(Bk,t,0.95,4.2,6.2,'arch')
    s.win(Bk,0.5,1.1,0.8,3.0,'door')
    for seg in (((-1.15,1.15),(1.15,1.15)),((1.15,-1.15),(-1.15,-1.15)),
                ((-1.15,-1.15),(-1.15,1.15)),((1.15,1.15),(1.15,-1.15))):
        s.win(seg,0.5,0.85,8.7,10.2,'arch')  # cupola louvered openings
    # STAGE3 refinement
    s.band(-5.1,5.1,-5.5,5.5,0,0.8,mat='trim',off=0.09)  # stone foundation
    s.band(-5.1,5.1,-5.5,5.5,6.45,EAVE,mat='trim',off=0.1)  # dentil cornice
    s.brackets(F,6.45,n=10); s.brackets(Bk,6.45,n=10)
    # full-front porch
    s.box(-5.3,5.3,5.5,7.4,0,0.75,mat='trim')
    for u in (-5.0,-3.35,-1.7,1.7,3.35,5.0): s.column(u,7.15,0.75,3.55,0.13)
    s.box(-5.5,5.5,5.4,7.6,3.55,3.8,mat='roof')
    s.brackets(((-5.3,7.35),(5.3,7.35)),3.55,n=12)
    s.rail(((-5.1,7.3),(-1.1,7.3)),0.85,1.7,n=10)
    s.rail(((1.1,7.3),(5.1,7.3)),0.85,1.7,n=10)
    s.steps(((-5.1,7.4),(5.1,7.4)),0.5,w=2.2,top=0.75,n=4)
    # rear porch, simpler
    s.box(-4.2,4.2,-7.0,-5.5,0,0.7,mat='trim')
    for u in (-4.0,-1.35,1.35,4.0): s.column(u,-6.8,0.7,3.4,0.12)
    s.box(-4.4,4.4,-7.2,-5.4,3.4,3.62,mat='roof')
    s.chimney(-5.1,0.8,5.5,9.2,0.8)  # west chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/hip 8.6m/cupola total 11.8m from two-story form + photo proportion; ~40ft square documented.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
