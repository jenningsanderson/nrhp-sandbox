#!/usr/bin/env python3
"""Faith Hall, St. Michael's Mission, Ethete (71000886) -- stage-5 fix.
Evidence read/seen: cached NPS nomination Section 7 + Photos (photo 1 and
sheet viewed 2026-12-30). Nomination is the St. Michael's Mission district
(14 contributing buildings around an oval; log church west, other buildings
of field rock / washed river stone; gymnasium added 1926). It gives no
building-specific description, dimensions or opening count for Faith Hall,
and its group-captioned photos do not identify which oval building Faith
Hall is. Stage-3 judge (2.5, HELD): identity provisional / complex-partial
is the largest discrepancy; invented mirrored symmetry and trim compounded
it. Stage 5 therefore does NOT claim a confirmed identity: FOOTPRINTS and
anchor are unchanged, the model stays one provisional hall of the district,
and every undocumented element the judge named is removed -- mirrored
far-side and gable-end openings (photo 1's two-window gable end may be a
different building), gable vents, chimney, door hood/posts, steps, corner
stones and pale bands. Only the photographed-type elevation is kept, as an
explicitly partial reading of photo 1's cropped right-foreground stone
building: three broader arched windows with light sash and one offset plain
door with light surround; the rest of that elevation and all other
elevations are left blank rather than invented. Stone is darkened toward
the photographed field-rock/river-stone. Local frame u along long axis
(20.6 deg from east) / v across; origin = footprint ring vertex-mean,
never the NRHP point. No arguments; writes candidate.gltf beside itself.
No generic generator, no photo textures, no Mapillary.
Status HELD, stage-5 PENDING-REJUDGE."""
FOOTPRINTS=[
 {'gersId': '68c55f36-efb9-4ef3-9065-45fef792f9b6', 'version': 2, 'outline': [[-108.7730596, 43.0251648], [-108.7730144, 43.0250775], [-108.7727993, 43.025137], [-108.7728445, 43.0252244], [-108.7730596, 43.0251648]]},
]
import sys
from pathlib import Path
REF="71000886"; NAME="Faith Hall"
GERS="68c55f36-efb9-4ef3-9065-45fef792f9b6"
ANG=20.6; EAVE=4.2; TOTAL=6.3
# Dark field-rock / washed-river-stone (nomination material, photo tone);
# accent is the light sash/glass tone of photo 1, not near-black.
WALL=[0.30, 0.25, 0.20, 1]; ROOF=[0.26, 0.24, 0.22, 1]
ACCENT=[0.55, 0.58, 0.60, 1]; TEXTURE="stone"
ANCHOR=(-108.7729294,43.0251509)
WKB="01030000000100000005000000f7f6f8ce79315bc05481a4993883454092d5631179315bc0c72e51bd35834540caf7318b75315bc0b47570b0378345402f19c74876315bc0d6879a8d3a834540f7f6f8ce79315bc05481a49938834540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint in local u/v: 18.7 m long (u) x 10.3 m wide (v), centred on anchor
U0,U1,V0,V1=-9.35,9.35,-5.17,5.17

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing only as far as the provisional footprint supports it:
    # one-story stone hall prism, low gable roof. Heights are estimates.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # Partial photographed elevation (V0 long side) only. Photo 1 is cropped
    # and group-captioned, so this is a partial reading, not a rhythm:
    # offset plain door, three broader arched light-sashed windows at
    # irregular spacing. No keystones, hood, steps or trim bands.
    seg=((U0,V0),(U1,V0)); a,b=s.T(*seg[0]),s.T(*seg[1]); L=U1-U0
    for u in (-5.8, 0.2, 7.6):
        s.B.arch(a,b,(u-U0)/L,1.45,1.05,3.45,"accent",keystone=False)
    # Plain door, light surround only: no transom/glazed panel invented.
    td=(3.4-U0)/L
    s.B.poly(a,b,td,1.34,[(-.5,0.1),(.5,0.1),(.5,2.83),(-.5,2.83)],"trim",0.055)
    s.B.poly(a,b,td,1.1,[(-.5,0.15),(.5,0.15),(.5,2.75),(-.5,2.75)],"roof",0.075)
    # All other elevations blank: undocumented, and the two-window gable
    # end in photo 1 may belong to a different oval building.
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights estimated from nomination photo proportions and Overture height 4.0 m; identity provisional, see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,
        extras={"held":True,"heldReason":"complex-partial district, identity provisional; stage-5 pending-rejudge"}))
