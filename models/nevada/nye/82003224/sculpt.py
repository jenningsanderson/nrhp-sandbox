#!/usr/bin/env python3
"""Butler, Jim, Mining Company Stone Row Houses (314 Everett Ave., Tonopah).
Evidence: 1904 two single-story independent stone duplex row houses, square plan, four rooms divided by party wall, frame door on Everett elevations, paired symmetrical openings, pyramidal roofs with flat deck, cornice moulding, transoms over doors; east cottage frame addition doubling it, west cottage vacant (1980 west-cottage photo viewed). Matched footprint modelled as one cottage unit; second cottage/addition flagged not separately modelled.
MATCH: Nearest 23.5 m assumptive, 125 m2 irregular; Humbug Flats 749 m2 rejected as merged complex.
Frame u at 54.83 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.75..7.22 m, V -5.55..3.7 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003224"; NAME='Butler, Jim, Mining Company Stone Row Houses'; GERS="188497fd-d422-4567-9ad9-ff03dc718fc7"
ANG=54.83; EAVE=3.5; TOTAL=5.7
U0,U1,V0,V1=-6.75,7.22,-5.55,3.7
WALL=[0.62, 0.56, 0.48, 1]; ROOF=[0.35, 0.3, 0.27, 1]; ACCENT=[0.44, 0.38, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-117.23095766666665, 38.066394583333334)
FOOTPRINTS=[
 {'gersId': '188497fd-d422-4567-9ad9-ff03dc718fc7', 'version': 2, 'outline': [[-117.2308554, 38.0664198], [-117.2309447, 38.066469], [-117.2309964, 38.0664109], [-117.2309786, 38.066401], [-117.2310212, 38.0663531], [-117.2309497, 38.0663137], [-117.2308554, 38.0664198]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b846ba55c64e5dc04767aa7180084340cf6b47ccc74e5dc05299620e8208434099df1fa5c84e5dc089cc012780084340db44775ac84e5dc0fab5f5d37f084340b1ab240dc94e5dc07e3e25427e084340582140e1c74e5dc06d63a2f77c084340b846ba55c64e5dc04767aa7180084340",-117.23095766666665,38.066394583333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    pass  # stage-5: two cottages below replace single-unit massing
    # stage 2: openings / identity features
    pass  # stage-5 openings below
    # stage 3: materials / refinement
    pass

    # stage 5 fix: BOTH independent stone duplex cottages + east frame addition,
    # placed within the partial trace (placement inferred, footprint still partial)
    for _a,_b in [(U0,-0.35),(0.45,U1)]:
        _c=(_a+_b)/2
        s.box(_a,_b,V0,1.9,0,0.45,mat='accent'); s.walls(_a,_b,V0,1.9,0.45,3.5)
        s.pyramid(_c,(V0+1.9)/2,(_b-_a)/2+0.35,(1.9-V0)/2+0.35,3.5,5.45)
        s.box(_c-1.35,_c+1.35,-3.15,-0.5,5.32,5.55,mat='roof')
        s.rail(((_c-1.35,-3.15),(_c+1.35,-3.15)),5.55,5.7,n=7)
        s.band(_a,_b,V0,1.9,3.24,3.5,mat='trim',off=0.13)
        for _t in [0.30,0.70]: s.win(((_a,V0),(_b,V0)),_t,1.05,0.05,2.6,'door')
        for _t in [0.08,0.5,0.92]: s.win(((_a,V0),(_b,V0)),_t,0.95,1.1,2.7,mat='roof')
        s.win(((_b,1.9),(_a,1.9)),0.5,1.0,1.1,2.7,mat='roof')
    s.walls(2.2,U1,1.9,3.65,0,2.75,mat='accent'); s.roof_shed_v(2.2,U1,1.9,3.65,3.15,2.75)
    s.win(((2.2,3.65),(U1,3.65)),0.35,1.0,0.95,2.35,mat='roof')
    s.win(((2.2,3.65),(U1,3.65)),0.75,1.0,0.05,2.35,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story truncated pyramid; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
