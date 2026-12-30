#!/usr/bin/env python3
"""Morelli House (861 E. Bridger Ave., Las Vegas).
Evidence: Morelli House (1959, relocated 2001 to 861 E Bridger Ave). NPS Text Section 7 read; Photos PDF not digitized (placeholder), text-only label. Essentially rectangular, long and low, flat roof with crushed white rock, widely overhanging eaves on exposed redwood beams, pale gray stucco + painted redwood vertical battens, decorative open-work cement block screens with clerestory/gallery above on front, rear floor-to-ceiling glass bank + sliding door, small master-bedroom ell, redwood double entry doors (robin's-egg blue), concrete patio rear.
MATCH: REASSIGNED assumptive: top 2cdf24be (2733 m2, named 'eat.') and 8865ca67 (Bargain Motel) rejected as neighbouring commercial blocks; chosen 7da751d6, 171 m2, 17.8x11.4 m, 24.0 m from NRHP point (<=25 m), size/form convergent with long low rectangular house. Anchor unverified.
Frame u at -11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11001086"; NAME='Morelli House'; GERS="7da751d6-945b-4612-863d-e6d709cfad5b"
ANG=-11; EAVE=3.3; TOTAL=3.9
WALL=[0.78, 0.78, 0.76, 1]; ROOF=[0.92, 0.9, 0.86, 1]; ACCENT=[0.45, 0.3, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-115.13869734999999, 36.16713276666667)
FOOTPRINTS=[
 {'gersId': '7da751d6-945b-4612-863d-e6d709cfad5b', 'version': 4, 'outline': [[-115.1387851, 36.167104], [-115.1385919, 36.1670723], [-115.1385665, 36.1671729], [-115.1387211, 36.1671983], [-115.1387404, 36.1671214], [-115.1387791, 36.1671277], [-115.1387851, 36.167104]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000046be6dae1c85cc0f183f3a963154240647f8fb0dec85cc0a44808a0621542408e740646dec85cc08423edeb65154240f8f076cee0c85cc03139ffc06615424093286a1fe1c85cc01abbe93b6415424092f7bbc1e1c85cc0bbe0c27064154240046be6dae1c85cc0f183f3a963154240",-115.13869734999999,36.16713276666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-7.2,10.7,-4.8,6.8,0,0.35,mat='trim')
    s.walls(-7.0,10.5,-4.6,4.4,0.35,3.3)
    s.walls(6.0,10.5,4.4,6.6,0.35,3.3)  # master bedroom ell, rear
    s.box(-7.9,11.4,-5.5,5.3,3.3,3.65,mat='roof')  # wide flat roof, white rock
    s.box(5.4,11.2,4.2,7.3,3.3,3.6,mat='roof')
    W((-7.0,-4.6),(10.5,-4.6),[0.1,0.26,0.74,0.9],2.2,0.7,2.5)  # screen-block panels (accent)
    W((-7.0,-4.6),(10.5,-4.6),[0.1,0.26,0.5,0.74,0.9],2.0,2.65,3.25)  # clerestory/gallery
    W((-7.0,-4.6),(10.5,-4.6),[0.5],1.9,0.35,2.65,'door')  # double entry doors (blue paint: see README palette note)
    W((-7.0,4.4),(6.0,4.4),[0.14,0.32,0.5,0.68,0.86],2.35,0.35,3.2)  # rear floor-to-ceiling glass bank
    W((10.5,-4.6),(10.5,6.6),[0.3,0.65],1.4,1.0,2.7)
    W((-7.0,4.4),(-7.0,-4.6),[0.4,0.75],1.2,1.0,2.7)
    s.brackets(((-7.6,-5.2),(11.1,-5.2)),3.3,n=12)  # exposed redwood beam ends
    s.brackets(((11.1,5.0),(-7.6,5.0)),3.3,n=12)
    s.box(-7.0,6.0,4.4,6.4,0,0.18,mat='trim')  # rear concrete patio
    s.band(-7.0,10.5,-4.6,4.4,3.05,3.3,mat='accent',off=0.05)

    # Stage-5 fix: open-work screens, clerestory/gallery, battens/beams, rear glass.
    # Cement screens project as pale panels with a regular accent lattice;
    # clerestory mullions and vertical redwood battens break the horizontality.
    for u in (-5.25,-2.45,6.45,9.25):
        s.box(u-1.15,u+1.15,-4.88,-4.58,0.55,2.6,mat='trim')
        for du in (-0.75,-0.25,0.25,0.75):
            s.box(u+du-0.045,u+du+0.045,-4.94,-4.86,0.6,2.55,mat='accent')
        for h in (1.05,1.55,2.05):
            s.box(u-1.1,u+1.1,-4.94,-4.86,h-0.045,h+0.045,mat='accent')
    for u in (-6.4,-3.9,-1.2,1.75,4.4,7.6,10.1):
        s.box(u-0.07,u+0.07,-4.72,-4.55,0.35,3.3,mat='accent')  # vertical battens
    for u in (-5.25,-2.45,1.75,6.45,9.25):
        s.box(u-0.05,u+0.05,-4.72,-4.55,2.6,3.3,mat='trim')  # clerestory mullions
    s.box(0.55,2.95,-4.78,-4.6,2.7,3.25,mat='trim')  # leaded-glass panel above doors
    for u in (-6.5,-3.5,-0.5,2.5,5.5,8.5):
        s.box(u-0.11,u+0.11,-5.55,-4.4,3.02,3.3,mat='accent')  # exposed beam ends, front
        s.box(u-0.11,u+0.11,4.3,5.35,3.02,3.3,mat='accent')  # beam ends, rear
    for u in (-5.2,-2.85,-0.5,1.85,4.2):
        s.box(u-0.06,u+0.06,4.32,4.52,0.35,3.2,mat='trim')  # rear glass mullions
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.3 m, flat roof/parapet 3.9 m (one story, gallery clerestory); Overture height 4.38 m broadly consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
