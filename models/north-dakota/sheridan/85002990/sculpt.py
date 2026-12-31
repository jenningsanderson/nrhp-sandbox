#!/usr/bin/env python3
"""Sheridan County Courthouse (85002990), McClusky, Sheridan County, ND.
Evidence: 1938-40 Art Deco/Moderne, four floors, 52x88ft steel-reinforced concrete, flat slab roof, decorative parapet and lintel pattern, five-bay composition, middle three bays extend slightly beyond front/roof planes.
Evidence: Frieze 'SHERIDAN COUNTY COURT HOUSE'; spandrels simple vertical lines; no visible alterations at nomination.
Evidence: Photo from west: three floors above grade, paired windows per bay, centre double doors, plain concrete.
Match: Chosen 3419abbb score90 point-in-footprint; 15.1x26.6m = documented 52x88ft (15.8x26.8m).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 90 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="85002990"; NAME="Sheridan County Courthouse"; GERS="3419abbb-7e42-44b7-a0bb-39980759e4a7"
ANG=90; EAVE=12.5; TOTAL=13.2
WALL=[0.72, 0.68, 0.6]; ROOF=[0.4, 0.38, 0.36]; ACCENT=[0.15, 0.17, 0.2]; TEXTURE="ashlar"
ANCHOR=(-100.4405871, 47.4844557)
FOOTPRINTS=[
 {'gersId': '3419abbb-7e42-44b7-a0bb-39980759e4a7', 'version': 2, 'outline': [[-100.4404865, 47.4845758], [-100.4406877, 47.4845758], [-100.4406877, 47.4843356], [-100.4404865, 47.4843356], [-100.4404865, 47.4845758]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000017f549ee301c59c06eb76e9406be4740f7cf2e3a341c59c06eb76e9406be4740f7cf2e3a341c59c0ef247db5febd474017f549ee301c59c0ef247db5febd474017f549ee301c59c06eb76e9406be4740",-100.4405871,47.4844557)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-13.28,13.28,-7.57,7.15,0,12.5); s.walls(-8.0,8.0,7.15,7.57,0,12.9)
    s.box(-13.5,13.5,-7.8,7.8,12.5,12.85,mat="roof")
    s.band(-13.28,13.28,-7.57,7.57,11.7,12.5,mat="trim",off=0.1)
    s.band(-13.28,13.28,-7.57,7.57,0,0.8,mat="accent",off=0.05)

    for bu in (-10.6,-5.3,0,5.3,10.6):
        for du in (-1.15,1.15):
            if bu==0 and du<0: continue
            for h0,h1 in ((1.5,3.9),(5.1,7.5),(8.7,11.1)):
                if bu==0 and h0<2: continue
                s.win(((-13.28,7.57),(13.28,7.57)),(bu+du+13.28)/26.56,1.15,h0,h1)
    s.win(((-13.28,7.57),(13.28,7.57)),0.5,2.3,0.15,3.6,"door")
    for bu in (-10.6,-5.3,0,5.3,10.6):
        for h0,h1 in ((1.5,3.9),(5.1,7.5),(8.7,11.1)): s.win(((13.28,-7.57),(-13.28,-7.57)),(13.28-bu)/26.56,1.4,h0,h1)
    for x in (-13.28,13.28):
        for v in (-4.5,0,4.5):
            for h0,h1 in ((1.5,3.9),(5.1,7.5),(8.7,11.1)): s.win(((x,-7.57),(x,7.57)),(v+7.57)/15.14,1.25,h0,h1)

    s.box(-4.2,4.2,7.5,7.72,11.85,12.4,mat="accent")
    for bu in (-10.6,-5.3,0,5.3,10.6):
        s.box(bu-1.9,bu+1.9,7.52,7.68,4.15,4.95,mat="trim"); s.box(bu-1.9,bu+1.9,7.52,7.68,7.75,8.55,mat="trim")
    s.steps(((-13.28,7.57),(13.28,7.57)),0.5,w=3.0,top=0.4,n=3)
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for bu in (-13.28,-7.95,-2.65,2.65,7.95,13.28):         # west facade piers
        s.box(bu-0.32,bu+0.32,7.5,7.82,0.8,11.7,mat="trim")
    for bu in (-10.6,-5.3,0,5.3,10.6):                      # spandrel vertical lines
        for dx in (-1.5,-0.5,0.5,1.5):
            s.box(bu+dx-0.09,bu+dx+0.09,7.6,7.76,4.15,4.95,mat="accent")
            s.box(bu+dx-0.09,bu+dx+0.09,7.6,7.76,7.75,8.55,mat="accent")
    s.box(-6.5,6.5,7.55,7.78,11.8,12.45,mat="trim")          # frieze lettering band
    s.box(-6.1,6.1,7.7,7.84,11.98,12.28,mat="accent")
    for bu in (-10.6,-5.3,0,5.3,10.6):                      # east long elevation paired grid
        for du in (-1.15,1.15):
            for h0,h1 in ((1.5,3.9),(5.1,7.5),(8.7,11.1)):
                s.win(((13.28,-7.57),(-13.28,-7.57)),(13.28-(bu+du))/26.56,1.15,h0,h1)
        s.box(bu-1.9,bu+1.9,-7.68,-7.52,4.15,4.95,mat="trim")
        s.box(bu-1.9,bu+1.9,-7.68,-7.52,7.75,8.55,mat="trim")
    for bu in (-13.28,-7.95,-2.65,2.65,7.95,13.28):
        s.box(bu-0.32,bu+0.32,-7.82,-7.5,0.8,11.7,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 12.5-13.2m, 3 floors+raised basement in photo; Overture height 8.52m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
