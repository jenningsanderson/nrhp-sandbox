#!/usr/bin/env python3
""" Elmwood (N of Union off U.S. 219, Union).
Evidence: Section7+photo: c.1835 brick Flemish bond, almost square, 3 floors (12ft ceilings), low inconspicuous roof with captain's walk, 6/6 windows, formal entrance sidelights/fanlight, wide veranda 2-story balcony Chinese Chippendale railings, 4 huge plastered brick columns, pediment/fanlight over veranda, wide eaves carved cornice, chimneys in thick walls, 1910 2-story porch east/north. Footprint 423m2 complex incl porches - flag merged porch trace; model square main + veranda.
MATCH: Top candidate score 90.0, dist 0.0m, area 423.0m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: merged porch/complex footprint.
Frame u at 18 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="76001942"; NAME='Elmwood'; GERS="794d9137-6c7c-4222-b75c-4a4f06cf3d8e"
ANG=18; EAVE=9.6; TOTAL=11.4
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.4, 0.42, 0.44, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-80.53959261818181, 37.595721700000006)
FOOTPRINTS=[
 {'gersId': '794d9137-6c7c-4222-b75c-4a4f06cf3d8e', 'version': 4, 'outline': [[-80.5397069, 37.5956603], [-80.5396246, 37.5956817], [-80.5395817, 37.5955781], [-80.53948, 37.5956045], [-80.5395325, 37.5957312], [-80.5394753, 37.595746], [-80.5395111, 37.5958324], [-80.5395658, 37.5958181], [-80.5395738, 37.5958373], [-80.5397602, 37.5957888], [-80.5397069, 37.5956603]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003c3bcf8e8a2254c04503c2983ecc42407e479e35892254c0b029464c3fcc424049c1ae81882254c05edb36e73bcc424026361fd7862254c0db6cacc43ccc424044a852b3872254c07a9a82eb40cc4240fd9f68c3862254c0855ca96741cc42400e959059872254c0d7f26f3c44cc42409142fe3e882254c0b4ee7ac443cc4240d2318c60882254c0549e8a6544cc4240adab5d6e8b2254c05ba9b1ce42cc42403c3bcf8e8a2254c04503c2983ecc4240",-80.53959261818181,37.595721700000006)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-9.07,7.98,-10.53,6.77,0,9.6)
    s.roof_hip(-9.07,7.98,-10.53,6.77,9.6,11.0,inset=5.46,over=0.35)
    s.box(-6.68,5.59,-13.13,-10.53,0,0.35,mat='trim')  # porch deck
    s.box(-6.88,5.79,-13.13,-10.33,4.2,4.55,mat='trim')  # portico entablature
    s.box(-6.68,5.59,-13.13,-10.53,4.2,4.42,mat='trim')  # balcony deck
    # --- openings/features ---
    W(((7.98,-10.53),(-9.07,-10.53)),[0.1, 0.3, 0.7, 0.9],1.05,1.0,3.6)  # front bays story 1
    W(((-9.07,6.77),(7.98,6.77)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.6)  # rear bays
    W(((7.98,6.77),(7.98,-10.53)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.6)  # side bays
    W(((-9.07,-10.53),(-9.07,6.77)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.6)  # side bays
    W(((7.98,-10.53),(-9.07,-10.53)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,7.0)  # front bays story 2
    W(((-9.07,6.77),(7.98,6.77)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)  # rear bays
    W(((7.98,6.77),(7.98,-10.53)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)  # side bays
    W(((-9.07,-10.53),(-9.07,6.77)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)  # side bays
    W(((7.98,-10.53),(-9.07,-10.53)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,7.8,9.2)  # front bays story 3
    W(((-9.07,6.77),(7.98,6.77)),[0.125, 0.375, 0.625, 0.875],1.05,7.8,9.2)  # rear bays
    W(((7.98,6.77),(7.98,-10.53)),[0.125, 0.375, 0.625, 0.875],1.05,7.8,9.2)  # side bays
    W(((-9.07,-10.53),(-9.07,6.77)),[0.125, 0.375, 0.625, 0.875],1.05,7.8,9.2)  # side bays
    W(((7.98,-10.53),(-9.07,-10.53)),[0.5],1.8,0.25,2.7,'door')  # main entrance
    s.column(-6.68,-12.88,0.35,4.2,r=0.14,mat='trim')  # porch/portico column
    s.column(-2.59,-12.88,0.35,4.2,r=0.14,mat='trim')  # porch/portico column
    s.column(1.5,-12.88,0.35,4.2,r=0.14,mat='trim')  # porch/portico column
    s.column(5.59,-12.88,0.35,4.2,r=0.14,mat='trim')  # porch/portico column
    s.column(-6.68,-12.88,4.2,7.77,r=0.13,mat='trim')  # upper veranda column
    s.column(-2.59,-12.88,4.2,7.77,r=0.13,mat='trim')  # upper veranda column
    s.column(1.5,-12.88,4.2,7.77,r=0.13,mat='trim')  # upper veranda column
    s.column(5.59,-12.88,4.2,7.77,r=0.13,mat='trim')  # upper veranda column
    s.rail(((-6.68,-12.93),(5.59,-12.93)),4.42,5.35,n=13)  # balcony railing
    s.steps(((5.59,-13.13),(-6.68,-13.13)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-6.83,-1.88,8.8,12.0,w=0.85,mat='wall')
    s.chimney(5.74,-1.88,8.8,12.0,w=0.85,mat='wall')
    # --- materials/refinement ---
    s.rail(((-3.15,-0.18),(2.06,-0.18)),10.85,11.75,n=9)  # captain's walk rail
    s.box(-3.25,2.16,-3.68,-0.08,10.75,10.95,mat='trim')  # captain's walk deck
    s.band(-9.07,7.98,-10.53,6.77,9.18,9.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-9.07,7.98,-10.53,6.77,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-9.07,7.98,-10.53,6.77,4.1,4.38,mat='trim',off=0.05)  # floor band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 floors x ~3.6m ceilings (Section7 12ft) + low roof/captain walk.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
