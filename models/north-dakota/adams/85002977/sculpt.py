#!/usr/bin/env python3
"""Adams County Courthouse (85002977), Hettinger, Adams County, ND.
Evidence: Three stories+basement, repressed Hebron brick, white limestone foundation, flat roof (1928-29, Ira Rush).
Evidence: Wide central portion set back from and elevated above side bays; base / dark-brick main floor / upper two floors / projecting stone cornice.
Evidence: Frieze 'ADAMS COUNTY COURT HOUSE' with four-petal medallions; main bay paired 1/1 sash, fanlights above upper courtroom windows; stone sills/spandrels/door frame.
Evidence: Photo from south: five central bays, arched top-floor windows, lower side wings, dark ground floor, centre entry.
Match: Chosen cdfeaeee score115 point-in-footprint, name-sim 1.00; 29.0x18.8m rectangle. Rejected f1d0b9b1 (25m) etc. as neighbours.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="85002977"; NAME="Adams County Courthouse"; GERS="cdfeaeee-a3ea-490e-b38f-89cb22948df1"
ANG=0; EAVE=12.2; TOTAL=13.0
WALL=[0.72, 0.55, 0.42]; ROOF=[0.25, 0.23, 0.22]; ACCENT=[0.3, 0.2, 0.16]; TEXTURE="brick"
ANCHOR=(-102.63489154999999, 46.00158245)
FOOTPRINTS=[
 {'gersId': 'cdfeaeee-a3ea-490e-b38f-89cb22948df1', 'version': 2, 'outline': [[-102.6347044, 46.0016679], [-102.6350793, 46.0016672], [-102.6350787, 46.001497], [-102.6347038, 46.0014977], [-102.6347044, 46.0016679]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000262834ff9ea859c0fcf95ba73600474076f7a523a5a859c0eabc7ca136004740b7b82121a5a859c06405bf0d3100474067e9affc9ea859c076429e1331004740262834ff9ea859c0fcf95ba736004740",-102.63489154999999,46.00158245)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-9,9,-8.2,9.4,0,12.2); s.walls(-14.5,-9,-9.4,9.4,0,11.0); s.walls(9,14.5,-9.4,9.4,0,11.0)
    s.box(-9.2,9.2,-8.4,9.6,12.2,12.55,mat="roof"); s.box(-14.7,-8.8,-9.6,9.6,11.0,11.3,mat="roof"); s.box(8.8,14.7,-9.6,9.6,11.0,11.3,mat="roof")
    s.band(-9,9,-8.2,9.4,0,3.1,mat="accent",off=0.05); s.band(-14.5,-9,-9.4,9.4,0,3.1,mat="accent",off=0.05); s.band(9,14.5,-9.4,9.4,0,3.1,mat="accent",off=0.05)
    s.band(-9,9,-8.2,9.4,11.55,12.2,mat="trim",off=0.12)

    for u in (-7.2,-3.6,3.6,7.2):
        s.win(((-9,-8.2),(9,-8.2)),(u+9)/18,1.7,1.15,2.85); s.win(((-9,-8.2),(9,-8.2)),(u+9)/18,1.7,4.15,6.65)
    for u in (-7.2,-3.6,0,3.6,7.2):
        s.win(((-9,-8.2),(9,-8.2)),(u+9)/18,1.75,7.75,11.05,"arch")
        s.win(((-9,9.4),(9,9.4)),(u+9)/18,1.6,4.15,6.65); s.win(((-9,9.4),(9,9.4)),(u+9)/18,1.6,7.9,10.6)
    s.win(((-9,-8.2),(9,-8.2)),0.5,1.7,4.15,6.65)
    s.win(((-9,-8.2),(9,-8.2)),0.5,1.9,0.15,3.0,"door")
    for sx in (-11.75,11.75):
        seg=((-14.5,-9.4),(-9,-9.4)) if sx<0 else ((9,-9.4),(14.5,-9.4))
        for h0,h1 in ((1.3,2.7),(4.4,6.4),(8.0,10.2)): s.win(seg,0.5,0.95,h0,h1)
    for x in (-14.5,14.5):
        for v in (-6,-3,0,3,6):
            for h0,h1 in ((1.2,2.8),(4.2,6.6),(7.9,10.4)): s.win(((x,-9.4),(x,9.4)),(v+9.4)/18.8,1.25,h0,h1)

    s.band(-9,9,-8.2,9.4,3.1,3.45,mat="trim",off=0.09); s.band(-9,9,-8.2,9.4,6.95,7.3,mat="trim",off=0.09)
    s.box(-3.4,3.4,-8.45,-8.15,11.62,12.12,mat="accent")
    for u in (-6.2,-5.0,5.0,6.2): s.win(((-9,-8.2),(9,-8.2)),(u+9)/18,0.55,11.55,12.15,"disc")
    s.box(-1.25,1.25,-8.5,-8.1,0,3.35,mat="trim"); s.win(((-9,-8.2),(9,-8.2)),0.5,1.7,0.15,3.0,"door")
    s.steps(((-9,-8.2),(9,-8.2)),0.5,w=2.6,top=0.45,n=3)
    s.box(5.8,7.4,5.5,7.1,12.55,13.35,mat="wall")
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    for u in (-7.2,-3.6,0,3.6,7.2):                         # fanlight emphasis over arched bays
        s.box(u-0.85,u+0.85,-8.42,-8.2,10.95,11.2,mat="trim")
    for u in (-9,-5.4,-1.8,1.8,5.4,9):                      # stone piers between bays
        s.box(u-0.26,u+0.26,-8.48,-8.2,3.45,11.55,mat="trim")
    s.band(-14.5,14.5,-9.4,9.4,0,0.75,mat="trim",off=0.1)   # white limestone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.2m/central 13.0m from 3 stories+basement in photo; Overture height 6.35m rejected as ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
