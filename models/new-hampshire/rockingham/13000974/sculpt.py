#!/usr/bin/env python3
"""Beach Club, The (13000974), 2450 Ocean Blvd., Rye, NH.
Evidence: Text+photos in Text PDF: clubhouse = 1.5-story 5-bay wood-frame c.1882 west (white, blue-gray trim, Queen Anne scalloped gable shingles, cross-gable dormer over entry, shed porch) + 1.5-story 2-bay stone-walled 1899 east (uncoursed beach stone, large tapering front chimney, shed dormer, Tudor east gable cantilevered pediment/scrolled vergeboards/brackets) side-gable asphalt roof exposed eaves + 1930s 1-story north addition five-sided end (Bubble Room). South Locker west with 4 parallel end gables adjoining.
MATCH: REJECTED tranche top by distance from offset NPS point (199-290m, unnamed). Reassigned 3f804bc5: centroid ~18m from nomination lat/lon 42.978179,-70.765359, area645 ML+OSM merged clubhouse+South Locker west tail; clubhouse modelled east/central, locker as low secondary massing flagged. identity_held merged.
Identity: assumptive identity_held: merged footprint incl. South Locker. Frame u at 0deg from east, explicit dimensions rooted in Overture footprint 3f804bc5-05a1-4731-bb99-d8f54759f3a7 v2 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="13000974"; NAME="Beach Club, The"; GERS="3f804bc5-05a1-4731-bb99-d8f54759f3a7"
ANG=0; EAVE=4.8; TOTAL=7.6
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.56, 0.51, 0.44, 1]; TEXTURE="clapboard"  # accent=uncoursed beach stone (stage5)
ANCHOR=(-70.765189114,42.978054218)
FOOTPRINTS=[{'gersId': '3f804bc5-05a1-4731-bb99-d8f54759f3a7', 'version': 2, 'outline': [[-70.7655726, 42.9780418], [-70.7655883, 42.9779514], [-70.7652727, 42.9779221], [-70.7652756, 42.9779055], [-70.7650712, 42.9778865], [-70.7650424, 42.9780521], [-70.7650483, 42.9780526], [-70.7650377, 42.9781134], [-70.7650437, 42.9781269], [-70.7650564, 42.9781377], [-70.7650739, 42.978144], [-70.7650933, 42.9781448], [-70.7651096, 42.9781408], [-70.7651231, 42.978133], [-70.765132, 42.9781222], [-70.7651428, 42.9780603], [-70.7651645, 42.9780624], [-70.765165, 42.9780596], [-70.7652543, 42.9780679], [-70.7652622, 42.9780225], [-70.7653146, 42.9780274], [-70.7653163, 42.9780179], [-70.7655726, 42.9780418]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000aded3724ffb051c07c8f4479307d4540d1ac1166ffb051c0e909f0822d7d454062c1583afab051c090c4268d2c7d4540509b8246fab051c00d8ae6012c7d454022c731edf6b051c0965984622b7d45406a036674f6b051c05ea4abcf307d45401117258df6b051c04662ddd3307d4540406daf60f6b051c0c263e4d1327d4540b2e0d979f6b051c03f6b2343337d45401d661eaff6b051c0093ebc9d337d45407ce184f8f6b051c0aa6395d2337d4540e178e349f7b051c051604bd9337d4540c376418ef7b051c00f71bdb7337d454081fae0c6f7b051c0b6114f76337d4540e04735ecf7b051c0ec3eb61b337d454046b18119f8b051c00b027514317d4540dae38574f8b051c040b91226317d4540cec29e76f8b051c0f9c4950e317d4540e5e72bedf9b051c03ae23554317d45405c774e0efab051c047205ed72f7d4540af8916eafab051c0c4cb7800307d454020e637f1fab051c088b3c7b02f7d4540aded3724ffb051c07c8f4479307d4540",-70.765189114,42.978054218)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8,3,-15,-3,0,4.5)
    s.roof_gable(-8,3,-15,-3,4.5,7.2,axis='u',over=0.35)
    s.walls(3,12,-16,-3,0,4.8,mat='accent')  # stone-walled east section
    s.roof_gable(3,12,-16,-3,4.8,7.6,axis='u',over=0.4)
    # Bubble Room: five-sided (chamfered) north addition
    s.prism([(4,-3),(12,-3),(12,4.5),(10,8),(6,8),(4,4.5)],0,3.6)
    s.roof_hip(4.4,11.6,-2.6,7.6,3.6,5.7,2.4,over=0.3)
    # South Locker: separated by a clear gap and lowered so it no longer reads as a full west wing of the clubhouse
    s.walls(-29,-11.5,-12.5,-4,0,2.6)
    s.roof_gable(-29,-11.5,-12.5,-4,2.6,4.0,axis='u',over=0.3)
    # Openings/features
    F=((-8,-15),(3,-15))
    s.win(F,0.5,1.3,0.2,2.8,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,1.0,1.1,3.2,mat='roof')
    for t in (0.25,0.75): s.win(((3,-16),(12,-16)),t,1.05,1.1,3.3,mat='roof')
    s.win(((12,-16),(12,-3)),0.5,1.2,1.2,3.4,mat='roof'); s.win(((12,-16),(12,-3)),0.5,0.9,5.2,6.6,mat='roof')
    for t in (0.3,0.5,0.7): s.win(((10,8),(6,8)),t,1.0,1.1,3.0,mat='roof')
    for t in (0.14,0.38,0.62,0.86): s.win(((-29,-12.5),(-11.5,-12.5)),t,0.8,0.9,2.3,mat='roof')
    s.dormer(-2.5,-13.8,'S',4.7,w=1.5,h=1.4,depth=1.8)  # cross-gable dormer over entry
    s.dormer(9.5,-14.6,'S',5.0,w=1.6,h=0.9,depth=1.4)  # shed-like dormer, stone section
    # Materials/refinement
    # tapering uncoursed-stone front chimney (stone tone, not trim blue-grey)
    s.box(5.4,8.0,-17.1,-15.8,0,5.6,mat='accent')
    s.box(5.9,7.5,-16.9,-15.9,5.6,8.4,mat='accent')
    # Tudor east gable: cantilevered pediment + brackets/vergeboard suggestion
    s.box(12.0,12.75,-11.5,-7.5,5.9,6.25,mat='trim')
    s.brackets(((12.55,-11.3),(12.55,-7.7)),5.9,n=5)
    s.box(-4.2,-0.8,-16.2,-15,3.0,3.3,mat='roof')
    for u in (-26.5,-22,-17.5,-13.5):  # locker's 4 parallel end gables, kept low
        s.roof_gable(u-1.6,u+1.6,-12.5,-4,2.7,4.15,axis='v',over=0.12)
    s.band(3,12,-16,-3,4.45,4.8,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.6m from nomination/web form + photo proportion; Overture height 6.147918224334717 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
