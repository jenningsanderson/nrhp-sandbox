#!/usr/bin/env python3
"""Point Farm (US 301 South, Kirkwood).
Evidence: NPS Text + Photos viewed in cache-NC17. "L"-shaped, two-story, five-bay, gable roof brick building with a three-bay gable roof wing to the rear. Corbelled caps terminate the two interior end chimneys... common bond... two-over-two sash... shuttered... central entrance, four panel door, three-light transom and side lights, broken pediment... one-story aluminum siding addition to the rear. Photos 15-16 + sketch map: main bar + rear ell at west end.
MATCH: Top candidate, exact name, 1.7 m, but 410.8 m2 merged/oversize: main+ell+one-story rear addition in one L polygon; subdivided per sketch map/photos, anchor unverified.
Frame u at -14.9 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Stage-5 fix (NF13): merged footprint re-subdivided at photographed scale, not filled - main 13.0 m for five bays (~2.6 m spacing), smaller ell/addition, flat broken-pediment surround; kept anchored on footprint. Uncertainties: subdivision inferred; anchor unverified."""
import math, sys
from pathlib import Path
REF="82002331"; NAME='Point Farm'; GERS="fed1e185-5a53-446f-b79a-a8a0dcd76e67"
ANG=-14.9; EAVE=6.2; TOTAL=9.8
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.7024203, 39.55498408333333)
FOOTPRINTS=[
 {'gersId': 'fed1e185-5a53-446f-b79a-a8a0dcd76e67', 'version': 2, 'outline': [[-75.7024976, 39.5551178], [-75.7025678, 39.5549162], [-75.702489, 39.5548999], [-75.7024633, 39.5549737], [-75.7022743, 39.5549346], [-75.7022298, 39.5550623], [-75.7024976, 39.5551178]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000002f617eb8f5ec52c0b7369e190ec74340400eefdef6ec52c0a382797e07c743402f336c94f5ec52c0df86bdf506c74340fa08a128f5ec52c0efd1d16009c7434090d4e70ff2ec52c09d35d31808c74340b4514255f1ec52c00cdf0c480cc743402f617eb8f5ec52c0b7369e190ec74340",-75.7024203,39.55498408333333)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: photographed scale inside merged footprint (do not fill polygon).
    s.walls(-4.5,8.5,1.5,10.0,0,6.2)  # main block 13.0x8.5, five bays @2.6 m, facade v=10
    s.roof_gable(-4.5,8.5,1.5,10.0,6.2,9.2,axis="u",over=0.4)
    s.walls(-4.5,1.3,-6.5,1.5,0,5.8)  # three-bay rear ell at west end, 5.8x8.0
    s.roof_gable(-4.5,1.3,-6.5,1.5,5.8,8.4,axis="v",over=0.35)
    s.walls(1.3,8.5,-2.0,1.5,0,3.0)  # one-story rear addition, aluminium siding, 7.2x3.5
    s.roof_shed_v(1.3,8.5,-2.0,1.5,2.8,3.4,over=0.2)
def openings(s):
    for t in (0.10,0.30,0.70,0.90):  # facade bays, centres 2.6 m apart
        s.win(((-4.5,10.0),(8.5,10.0)),t,0.95,3.8,5.8); s.win(((-4.5,10.0),(8.5,10.0)),t,0.95,1.0,3.1)
    s.win(((-4.5,10.0),(8.5,10.0)),0.5,0.95,3.8,5.8)
    s.win(((-4.5,10.0),(8.5,10.0)),0.5,1.3,0.1,3.0,"door")  # centre door + sidelights
    for seg in (((8.5,10.0),(8.5,1.5)),((-4.5,1.5),(-4.5,10.0))):  # gable ends
        s.win(seg,0.5,0.9,3.8,5.8); s.win(seg,0.5,0.9,1.0,3.1)
    for t in (0.25,0.55,0.85):  # rear main upper, over addition roof (Photo 16)
        s.win(((8.5,1.5),(1.3,1.5)),t,0.9,3.8,5.8)
    for t in (0.2,0.5,0.8):  # ell east face, three bays
        s.win(((1.3,-6.5),(1.3,1.5)),t,0.9,3.6,5.5)
    s.win(((1.3,-6.5),(1.3,1.5)),0.15,0.9,1.0,3.0)
    for t in (0.25,0.55,0.85):  # ell west face
        s.win(((-4.5,1.5),(-4.5,-6.5)),t,0.9,3.6,5.5); s.win(((-4.5,1.5),(-4.5,-6.5)),t,0.9,1.0,3.0)
    s.win(((-4.5,-6.5),(1.3,-6.5)),0.5,0.9,3.6,5.5); s.win(((-4.5,-6.5),(1.3,-6.5)),0.5,0.9,1.0,3.0)
    for t in (0.18,0.5,0.82):  # rear addition sliding doors/windows, Photo 16
        s.win(((8.5,-2.0),(1.3,-2.0)),t,1.4,0.4,2.5)
    s.win(((8.5,-2.0),(8.5,1.5)),0.5,1.0,0.6,2.4)
def refine(s):
    s.chimney(-3.6,5.75,7.8,9.8,0.95); s.chimney(7.6,5.75,7.8,9.8,0.95)  # interior-end, corbelled
    s.chimney(-1.6,-5.6,7.0,9.0,0.85)  # ell chimney
    s.band(-4.5,8.5,1.5,10.0,5.9,6.2,mat="trim",off=0.08)
    # Flat broken-pediment entrance surround (Photo 15): flush pilasters, no porch/columns.
    for u0,u1 in ((1.02,1.30),(2.70,2.98)): s.box(u0,u1,10.0,10.14,0.1,3.25,mat="trim")
    s.box(0.95,3.05,10.0,10.16,3.25,3.48,mat="trim")  # entablature
    for pts in (((1.05,3.48),(1.85,3.48),(1.85,3.88)),((2.95,3.48),(2.15,3.48),(2.15,3.88))):
        s.B.g.triangle("trim",*[P(s.T(u,10.15),h) for u,h in pts])  # two raking segments, centre break
    s.box(1.92,2.08,10.02,10.14,3.48,3.78,mat="trim")  # central urn pedestal in the break
    s.cone(2.0,10.08,0.10,3.78,3.98,mat="trim")
    s.box(1.1,2.9,10.0,10.45,0,0.18,mat="trim")
    s.steps(((-4.5,10.0),(8.5,10.0)),0.5,w=1.8,top=0.3,n=2)
    # Paneled shutters flanking facade windows, both floors (all windows shuttered)
    for u in (-3.2,-0.6,4.6,7.2):
        for du in (-0.72,0.72):
            s.box(u+du-0.18,u+du+0.18,10.0,10.07,1.0,3.1,mat="accent")
            s.box(u+du-0.18,u+du+0.18,10.0,10.07,3.8,5.8,mat="accent")
    for du in (-0.72,0.72): s.box(2.0+du-0.18,2.0+du+0.18,10.0,10.07,3.8,5.8,mat="accent")

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.2/ridge 9.3 m, chimneys 9.8 m from Photos 15-16 (two-story brick); Overture height 4.50 m not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
