#!/usr/bin/env python3
"""St. Anthony's Roman Catholic Church (W. Ninth and N. DuPont Sts., Wilmington).
Evidence: NPS Text Section 7 + Photos viewed. 1926 Italian Romanesque, uncoursed rusticated ashlar light-brown stone, set diagonally; single-story shrine/chapel bays full length of east/west walls with circular windows, five arched clerestory stained windows above; rose windows north+south; ornate south entrance portico (St Zeno model) on two columns, bronze doors, terra-cotta reliefs; medium-pitch brick-red tile gable roof, bracketed cornice, stone cross; west bell tower over baptistry, pilaster corners, double-arched belfry, three vertically arranged windows on N/S/W, red tile tent roof, metal cross (Photos 1-2).
MATCH: REASSIGNED: top candidate cb4df6d5 is 'Saint Anthony of Padua School' (2306 m2, point-in-footprint) - wrong building; chosen 2nd candidate b9bf7ca3 'Saint Anthony of Padua Roman Catholic Church', score 49.9, dist 11.3 m, 1344 m2, matching name/use/dimensions. Anchor = footprint ring vertex-mean, unverified.
Frame u at -53.0 deg from east, v 90 deg CCW. No procedural generator;
explicit dimensions from evidence above. Uncertainties: Tower placed on SW flank near entrance per Photo 1/footprint bulge; portico relief/statue not modelled in detail; aisle widths regularised."""
import math, sys
from pathlib import Path
REF="84000851"; NAME="St. Anthony's Roman Catholic Church"; GERS="b9bf7ca3-8e1d-4342-ba0e-9c0fa8d851e2"
ANG=-53.0; EAVE=11.0; TOTAL=33.5
WALL=[0.58, 0.47, 0.36, 1]; ROOF=[0.55, 0.3, 0.24, 1]; ACCENT=[0.16, 0.2, 0.28, 1]; TEXTURE="ashlar"
ANCHOR=(-75.56676386666668, 39.75264069166666)
FOOTPRINTS=[
 {'gersId': 'b9bf7ca3-8e1d-4342-ba0e-9c0fa8d851e2', 'version': 1, 'outline': [[-75.5669039, 39.7526668], [-75.5667956, 39.7524001], [-75.5665591, 39.7524519], [-75.5665813, 39.75252], [-75.5665593, 39.7525233], [-75.5665793, 39.7525728], [-75.5665974, 39.752569], [-75.5667201, 39.7529446], [-75.5669966, 39.7528875], [-75.5669438, 39.7527515], [-75.5669805, 39.7527414], [-75.5669495, 39.7526594], [-75.5669039, 39.7526668]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000649e4b2748e452c07a64bd6257e0434012610d6146e452c0ea807fa54ee043401470198142e452c01228075850e043409c8136de42e452c0ffca4a9352e04340a82ff08142e452c02f7df9ae52e04340cc05d3d542e452c0f9ed354e54e04340eabfbd2143e452c0e17d552e54e0434018df612445e452c09359187d60e043405d7c1bac49e452c09a081b9e5ee04340e1eaa5ce48e452c0ea4141295ae04340103e946849e452c031ac87d459e04340f33e8ee648e452c07403aa2457e04340649e4b2748e452c07a64bd6257e04340",-75.56676386666668,39.75264069166666)
T,_th=uv_transform(ANG)

def massing(s):
    # stage-5: documented 75ft/22.9m total width: nave 16m + 3.45m aisles;
    # tower flank flush within that width, low tile cap (walls to 31.3, cap to 33.5).
    s.walls(-28,25,-8,8,0,11); s.roof_gable(-28,25,-8,8,11,13.7,axis="u",over=0.4)
    s.walls(-26,23,8,11.45,0,5); s.roof_shed_v(-26,23,8,11.45,6.2,5.0)
    s.walls(-26,23,-11.45,-8,0,5); s.roof_shed_v(-26,23,-11.45,-8,5.0,6.2)
    s.walls(25,27.5,-9,9,0,11); s.roof_gable(25,27.5,-9,9,11,13.9,axis="u",over=0.3)  # entrance facade
    s.walls(18,23,-11.45,-6.45,0,31.3)  # bell tower, west flank
    s.pyramid(20.5,-8.95,2.7,2.7,31.3,33.5,mat="roof")  # low red tile cap
    s.roof_gable(27.5,30.4,-3.2,3.2,6.4,8.2,axis="u",over=0.25)  # portico hood
def openings(s):
    s.win(((27.5,-6),(27.5,6)),0.5,4.4,8.4,12.8,"disc")  # south rose, raised clear of portico
    s.win(((-28,-6),(-28,6)),0.5,4.2,8.2,12.4,"disc")  # north rose
    s.win(((27.5,-2.5),(27.5,2.5)),0.5,3.4,0.15,4.6,"door")
    for v in (-6.2,6.2): s.win(((27.5,v-1.2),(27.5,v+1.2)),0.5,1.6,0.15,3.6,"door")
    for v in (-8,8):
        for u in (-20,-10,0,10,19): s.win(((u-1.2,v),(u+1.2,v)),0.5,1.4,6.8,10.4,"arch")  # clerestory
    for v in (-11.45,11.45):
        for u in (-20,-10,0,10,19): s.win(((u-1.4,v),(u+1.4,v)),0.5,1.7,1.8,3.9,"disc")  # shrine circular windows
    for seg in [((18,-11.45),(23,-11.45)),((23,-6.45),(18,-6.45)),((18,-6.45),(18,-11.45)),((23,-11.45),(23,-6.45))]:
        for t in (0.32,0.68): s.win(seg,t,0.9,27.4,30.7,"arch")  # double-arched belfry
    for h0 in (6,12,18): s.win(((18,-11.45),(23,-11.45)),0.5,0.9,h0,h0+2.4,"arch")  # tower windows
    s.win(((27.5,-2.2),(27.5,2.2)),0.5,3.4,3.9,7.3,"arch")  # arched portico relief field
def refine(s):
    s.column(30.0,-2.6,0,6.4,0.34); s.column(30.0,2.6,0,6.4,0.34)  # portico columns
    s.band(-28,25,-8,8,10.65,11.0,mat="trim",off=0.12)  # bracketed cornice
    s.band(18,23,-11.45,-6.45,31.0,31.35,mat="trim",off=0.14)
    for v in (-9,9): s.box(27.3,27.75,v-0.4,v+0.4,0,11,mat="wall")  # corner pilasters
    s.box(26.9,27.15,-0.12,0.12,13.9,14.9,mat="trim"); s.box(26.95,27.1,-0.55,0.55,14.35,14.6,mat="trim")  # facade cross
    s.box(20.38,20.62,-9.07,-8.83,33.5,34.3,mat="trim")  # tower cross (above stated total, finial)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nomination: church ~187 ft long x 75 ft wide x 45 ft tall (57x22.9x13.7 m), bell tower 110 ft = 33.5 m total; nave eave 11.0 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
