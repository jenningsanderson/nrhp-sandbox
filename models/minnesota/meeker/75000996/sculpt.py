#!/usr/bin/env python3
"""Trinity Episcopal Church (75000996), 400 N. Sibley Ave., Litchfield.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Wooden board-and-batten Episcopal church: nave three 17ft bays 26ft wide ~54ft long, chancel two 10ft bays 18ft wide, north transept original, south transept + bell tower added matching, shed vestry north of chancel, parish school east now parish hall; steep 60deg roofs, dormers with bracketed hoods (4, one concealed by tower); paired trefoiled square-head side windows; large west window interlaced tracery, pointed triangular chancel window; horizontal sill band, weatherboard wainscot panels with crossed boards under windows. Photos viewed (large lancet detail).
MATCH: Named point-in-footprint score115 dist0 area620m2, margin96. Complex footprint merges church+parish hall; nave/chancel/transepts/tower modelled in western/central portion, parish hall as lower east block; internal subdivision inferred, identity_held complex.
Frame: u width 27.44m at 90.29deg, v depth 37.27m, front facade at +v, centre offset (0.7,0.36).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000996"; NAME='Trinity Episcopal Church'; GERS="d3b4696d-ebdb-44b0-aa2b-9247b226817a"
ANG=90.29; EAVE=4.6; TOTAL=9.5; W=27.44; D=37.27; CU=0.7; CV=0.36
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-94.5277083,45.1301207375)
FOOTPRINTS=[{'gersId': 'd3b4696d-ebdb-44b0-aa2b-9247b226817a', 'version': 2, 'outline': [[-94.5278055, 45.1301011], [-94.52795, 45.1301006], [-94.5279493, 45.1300021], [-94.5274748, 45.1300038], [-94.5274765, 45.130252], [-94.5276028, 45.1302516], [-94.5276019, 45.1301277], [-94.5278056, 45.130127], [-94.5278055, 45.1301011]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008849b890c7a157c039d62027a790464016fbcbeec9a157c05118ef22a79046408d5cdcebc9a157c0a6f4a7e8a3904640b4dda925c2a157c088adeaf6a3904640263acb2cc2a157c08a1ef818ac904640cbd1883ec4a157c037209d15ac904640ad73c23ac4a157c0e0e64306a890464052a92391c7a157c0cea96400a89046408849b890c7a157c039d62027a7904640",-94.5277083,45.1301207375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4,4,-6,14,0,EAVE); s.roof_gable(-4,4,-6,14,EAVE,TOTAL-1.2,axis='v',over=0.4)
    s.walls(-7,7,5,10.5,0,EAVE); s.roof_gable(-7,7,5,10.5,EAVE,8.2,axis='u',over=0.35)
    s.walls(-3.5,3.5,-16,-7,0,3.6); s.roof_gable(-3.5,3.5,-16,-7,3.6,6.4,axis='v',over=0.3)
    # Stage 2: openings/features
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(((4,-6),(4,14)),t,1.3,1.3,3.9,'gothic'); s.win(((-4,14),(-4,-6)),t,1.3,1.3,3.9,'gothic')
    s.win(((-4,14),(4,14)),0.5,2.6,1.0,5.6,'gothic'); s.win(((-4,14),(4,14)),0.5,1.2,0.2,2.8,'door')
    # Stage 3: materials/refinement
    s.box(3.2,7.2,9.8,13.8,0,8.6,mat='wall'); s.pyramid(5.2,11.8,2.3,2.3,8.6,11.2)
    s.win(((3.2,13.8),(7.2,13.8)),0.5,1.0,6.4,8.2,'gothic')
    for v in (-2,3,8): s.dormer(2.6,v,'E',5.6,w=1.0,h=1.3)
    s.band(-4,4,-6,14,1.15,1.35,mat='trim',off=0.07)
    s.steps(((-4,14),(4,14)),0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 9.5m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
