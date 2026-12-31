#!/usr/bin/env python3
"""Keil, Max, Building (700 N. Market St., Wilmington).
Evidence: 700 N Market (nomination; NPS point layer swaps 700/712 between 85000152/53): two mid-late-19c 4-story Italianate buildings combined, 1938 Art Moderne facade, described 3-story single-bay, rectangular brick; Market plate-glass display, black terra-cotta foundation curving to central recessed doorway; floors 2-3 peach terra-cotta tile, large central rectangular window (corrugated fiberglass), curved metal canopy milk-glass below; flat roof parapet. 7th St stucco grey (terra-cotta ~1/4), 1st + most 2nd windows bricked, 3rd 2/2 double-hung lug sills segmental arches, bracketed cornice. Photo p1 corner: blank tiled Market front with 700 numerals, long 7th side shopfronts.
MATCH: DISTINCT from 85000153 (712). REASSIGNED by nomination address/parcel: named 9a95758d score58.9 (in 85000153 candidate list) dist0.2 to that point, 441m2; 12.3m front=40ft, 35.5m depth=114.8ft, parcel .11ac. Top-for-this-ref d36ae1ac is at 712 area (point layer swapped) rejected; Braunstein 405e012d 652m2 overlapping merged rejected. Identity confident on dims+name+corner.
Frame u at -28 deg (depth ESE from Market/Poplar), v NE along front; anchor = footprint ring vertex-mean, never NRHP point. Bespoke, explicit dims."""
import sys
from pathlib import Path
REF="85000152"; NAME='Keil, Max, Building'; GERS="9a95758d-63b7-4734-9927-9ce19799cafe"
ANG=-28; EAVE=11.6; TOTAL=12.2
# Stage-5 palette: WALL=peach terra-cotta tile (Market front only, ashlar tile grid);
# ROOF colour repurposed as grey stucco overlay (7th St/north/rear), roof slab in dark accent
WALL=[0.88, 0.72, 0.58, 1]; ROOF=[0.58, 0.57, 0.54, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-75.5494291, 39.7426437)
FOOTPRINTS=[{'gersId': '9a95758d-63b7-4734-9927-9ce19799cafe', 'version': 1, 'outline': [[-75.5492147, 39.7426193], [-75.549577, 39.7427674], [-75.5496449, 39.7426696], [-75.5492798, 39.7425185], [-75.5492147, 39.7426193]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000e0be695526e352c0707033260edf4340906802452ce352c079c48d0013df4340727acd612de352c0e0dd25cc0fdf43409e56766627e352c06616a1d80adf4340e0be695526e352c0707033260edf4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-17.7,17.8,-6.2,6.2,0,11.6)
    s.box(-17.7,17.8,-6.2,6.2,11.6,11.9,mat='accent')  # flat roof field, dark
def openings(s):
    F=((-17.7,-6.2),(-17.7,6.2))  # Market 12.4m
    s.win(F,0.5,2.0,0.1,3.8,"door")
    for t in (0.2,0.8): s.win(F,t,3.6,0.6,3.9)  # plate glass
    s.win(F,0.5,3.4,6.2,10.6)  # large central upper window
    S=((-17.7,-6.2),(17.8,-6.2))  # 7th St
    for i in range(6): s.win(S,(i+0.5)/6,3.4,0.6,3.9)
    for i in range(7): s.win(S,(i+0.5)/7,1.15,8.6,10.8,"arch")  # 3rd floor segmental
    s.win(S,0.93,1.15,5.2,7.4)  # sole unbricked 2nd window
    # north elevation: no regular windows (unevidenced, stage-5 removal); grey stucco in refine
def refine(s):
    # Grey stucco overlay: Seventh St beyond the terra-cotta quarter at the Market
    # corner (u -17.7..-8.8 stays peach tile), plus full north and rear elevations.
    s.seg((-8.8,-6.2),(17.8,-6.2),0,11.6,mat='roof',off=0.03)   # 7th St grey stucco (~3/4)
    s.seg((17.8,6.2),(-17.7,6.2),0,11.6,mat='roof',off=0.03)    # north grey stucco
    s.seg((17.8,-6.2),(17.8,6.2),0,11.6,mat='roof',off=0.03)    # rear grey stucco
    s.band(-17.7,17.8,-6.2,6.2,0,0.6,mat='accent',off=0.08)  # black terra-cotta base
    s.band(-17.7,17.8,-6.2,6.2,11.25,11.6,mat='trim',off=0.14)  # parapet/bracketed cornice line
    s.brackets(((-17.7,-6.2),(17.8,-6.2)),11.25,n=14)  # bracketed cornice, 7th St
    s.box(-18.5,-17.6,-3.2,3.2,4.55,4.95,mat='trim')  # curved canopy (straight approx), milk glass
    # stage-5: invented facade edge bands removed; peach tile only on Market front

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.6 total 12.2 m from nomination storeys/photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
