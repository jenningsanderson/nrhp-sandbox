#!/usr/bin/env python3
"""Carr, Daniel, House (92000156), Brier Hill Rd. N side, Haverhill.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (Photos 1-2 viewed:
looking N at S+E elevations; looking SE at W+N elevations). Ca.1820 2-1/2-story
five-bay-by-two-bay one-room-deep main house facing south, butt-end clapboards,
wood-shingle pedimented gable roof, stone foundation, central entrance with
pilaster surround/five-light transom/two granite steps, 12/12 sash with louvered
blinds, 12/8 attic sash in gables, second-floor windows framed into eave.
Behind (north): 1-1/2-story three-bay ell (ca.1812, brick chimney mid-ridge,
east porch under roofline, west screen porch flush with main west wall, gabled
dormer west roof, north gable 6/9 window + door to porch roof), 1-1/2-story west
wing (ca.1796, gable eave returns, south two 8/12 windows, west off-center door
+ salvaged arched six-pane gable window), one-story breezeway/shed to barn/garage
east. MATCH confident: top candidate 306f4025 score 90.0, dist 0.0m
point-in-footprint, area 210.4m2, Microsoft ML; margin over next (19.6, the
359.2m2 barn/garage footprint east, rejected as separate barn complex). Chosen
outline = main+ell+wing/porch merged L: u -5.12..6.29, v -11.20..10.92 with NW
notch; barn/breezeway east in separate footprint, not modelled. ML partition of
wing vs screen porch is simplified in outline; flagged. Anchor = footprint ring
vertex-mean, never NRHP point.
Frame: u ESE along south front (ANG -15.8deg), v NNE depth; front at v=-11.20.
Main u -5.12..6.29 x v -11.20..-2.90; ell u -1.17..6.29 x v -2.90..6.60;
north shed strip v 6.60..10.92; west wing/porch u -5.12..-1.17 x v -2.90..0.28.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000156"; NAME="Carr, Daniel, House"; GERS="306f4025-d33a-46c7-9874-b4ceb0e2aacd"
ANG=-15.8; EAVE=6.1; TOTAL=8.9; W=11.41; D=22.12
WALL=[0.93,0.92,0.88,1]; ROOF=[0.45,0.42,0.38,1]; ACCENT=[0.16,0.19,0.17,1]; TEXTURE="clapboard"
ANCHOR=(-72.00272136666666,44.10920095)
FOOTPRINTS=[
 {'gersId':'306f4025-d33a-46c7-9874-b4ceb0e2aacd','version':4,'outline':[[-72.0027816,44.1092159],[-72.0028212,44.1091161],[-72.0026848,44.1090882],[-72.0026084,44.1092805],[-72.0026977,44.1092988],[-72.0027345,44.1092062],[-72.0027816,44.1092159]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f541e0922d0052c0035a5fc9fa0d4640126ff8382e0052c0c97b3084f70d4640900cdefc2b0052c094b0259af60d4640792c6cbc2a0052c096cb46e7fc0d46409051f9322c0052c0fbbec980fd0d46408a0453cd2c0052c09ec20078fa0d4640f541e0922d0052c0035a5fc9fa0d4640",-72.00272136666666,44.10920095)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing: main house, ell, north shed strip, west wing/porch block
    s.walls(-5.12,6.29,-11.20,-2.90,0,EAVE)
    s.roof_gable(-5.12,6.29,-11.20,-2.90,EAVE,TOTAL,axis="u",over=0.35)
    s.walls(-1.17,6.29,-2.90,6.60,0,3.9)
    s.roof_gable(-1.17,6.29,-2.90,6.60,3.9,6.2,axis="v",over=0.3)
    s.walls(-1.17,6.29,6.60,10.92,0,3.0)
    s.roof_gable(-1.17,6.29,6.60,10.92,3.0,4.6,axis="v",over=0.25)
    s.walls(-5.12,-1.17,-2.90,0.28,0,3.2)
    s.roof_gable(-5.12,-1.17,-2.90,0.28,3.2,4.8,axis="u",over=0.3)
    # Openings: main five-bay south front, center door, window above
    F=((-5.12,-11.20),(6.29,-11.20)); Wd=11.41
    for u in (-3.62,-1.52,2.69,4.79):
        s.win(F,(u+5.12)/Wd,0.95,1.0,2.9); s.win(F,(u+5.12)/Wd,0.95,3.9,5.9)
    s.win(F,(0.59+5.12)/Wd,0.95,3.9,5.9)
    s.win(F,(0.59+5.12)/Wd,1.05,0.35,2.75,'door')
    E=((6.29,-11.20),(6.29,-2.90)); Wst=((-5.12,-2.90),(-5.12,-11.20))
    for t in (0.28,0.72):
        s.win(E,t,0.9,1.0,2.9); s.win(E,t,0.9,3.9,5.9)
        s.win(Wst,t,0.9,1.0,2.9); s.win(Wst,t,0.9,3.9,5.9)
    s.win(E,0.5,0.8,6.7,7.7); s.win(Wst,0.5,0.8,6.7,7.7)  # attic 12/8 gable sash
    # Ell: east porch windows, west windows + dormer, north shed door/window
    EE=((6.29,-2.90),(6.29,6.60)); EW=((-1.17,6.60),(-1.17,0.28))
    for t in (0.25,0.55,0.85): s.win(EE,t,0.9,1.0,2.7)
    for t in (0.3,0.7): s.win(EW,t,0.9,1.0,2.7)
    s.dormer(-1.17,3.4,'W',3.3,w=0.95,h=1.25,depth=1.2)
    N=((-1.17,10.92),(6.29,10.92))
    s.win(N,0.35,0.85,1.1,2.5); s.win(N,0.72,1.0,0.2,2.4,'door')
    s.win(N,0.55,0.75,3.5,4.25)  # north gable sash
    # West wing: south two windows, west door + arched gable window
    WS=((-5.12,-2.90),(-1.17,-2.90)); WW=((-5.12,0.28),(-5.12,-2.90))
    s.win(WS,0.3,0.85,0.9,2.5); s.win(WS,0.72,0.85,0.9,2.5)
    s.win(WW,0.42,1.0,0.2,2.35,'door'); s.win(WW,0.5,0.7,3.55,4.35,'arch')
    # Refinement: stone foundation, louvered blinds, entrance surround, chimney
    s.band(-5.12,6.29,-11.20,-2.90,0,0.45,mat='roof',off=0.05)
    s.band(-5.12,6.29,-11.20,-2.90,5.95,6.12,mat='trim',off=0.08)  # eave fascia
    for u in (-3.62,-1.52,0.59,2.69,4.79):
        for h0,h1 in ((1.0,2.9),(3.9,5.9)):
            if u==0.59 and h0<3: continue
            s.box(u-0.72,u-0.50,-11.30,-11.20,h0,h1,mat='accent')
            s.box(u+0.50,u+0.72,-11.30,-11.20,h0,h1,mat='accent')
    s.box(-0.15,0.02,-11.38,-11.20,0.35,3.25,mat='trim')  # pilasters
    s.box(1.16,1.33,-11.38,-11.20,0.35,3.25,mat='trim')
    s.box(-0.25,1.43,-11.42,-11.20,3.25,3.45,mat='trim')  # entablature cap
    s.box(0.05,1.13,-11.30,-11.20,2.78,3.18,mat='accent')  # five-light transom
    s.steps(F,(0.59+5.12)/Wd,w=1.7,top=0.35,n=2)  # two granite steps
    s.chimney(2.56,1.85,5.2,7.3,w=0.95,mat='roof')  # ell brick chimney, mid-ridge
    s.box(5.55,6.45,-2.2,5.6,2.85,3.05,mat='roof')  # ell east porch roof under eave
    for v in (-1.8,1.6,5.2): s.column(6.32,v,0,2.85,0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.1m/total 8.9m: 2-1/2 stories, second-floor windows into eave, photo roof pitch over 8.3m depth; ell eave 3.9/ridge 6.2, wing 3.2/4.8. No Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
