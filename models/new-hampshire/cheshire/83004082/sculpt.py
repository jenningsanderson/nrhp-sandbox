#!/usr/bin/env python3
"""Strongman, Henry, House (83004082), Peterborough Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. Henry Strongman House c.1770s: simple white clapboard Cape Cod type, central chimney, asymmetric facade, small late-1700s openings (2/2 sash replacing small panes), taller proportions than usual Cape; long boarded ell-shed attached behind, gable lower than house; 1-1/2-story barn-carriage shed NE with vertical boarding not modelled as attached. Photo: long cape facade, door left-of-centre, central brick chimney, gable end right with attic window.
MATCH: ASSUMPTIVE identity_held/merged: nearest f679acae 321.9m2 dist28.9m score11.1, next 130m rejected; 32.3x10.1m rectangle is far longer than cape alone - read as merged house+ell(+barn line), house+ell modelled in NW 22m of outline, SE remainder left empty, placement within outline unverified. 25-50m band: isolation + Peterborough Rd frontage. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -54.2deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004082"; NAME='Strongman, Henry, House'; GERS="f679acae-0492-43fc-993d-aed0ccf9224d"
ANG=-54.2; EAVE=3.9; TOTAL=6.9
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.5, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0310904,42.9049255)
FOOTPRINTS=[
 {'gersId': 'f679acae-0492-43fc-993d-aed0ccf9224d', 'version': 4, 'outline': [[-72.0311553, 42.9050704], [-72.0312565, 42.9050174], [-72.0310256, 42.9047807], [-72.0309244, 42.9048336], [-72.0311553, 42.9050704]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000036a6cc72fe0152c0f049cc58d97345406552431b000252c0cda7339cd7734540af55cc52fc0152c0a8469edacf73454080a955aafa0152c036296096d173454036a6cc72fe0152c0f049cc58d9734540",-72.0310904,42.9049255)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: ell-shed moved BEHIND Cape (+v, documented) instead of inline; Cape shifted to front of merged outline.
    # Merged 32m outline placement remains unverified; SE remainder left empty honestly (see README).
    s.walls(-16,-2,-4.8,2.8,0,3.9)  # Cape, front at -v
    s.roof_gable(-16,-2,-4.8,2.8,3.9,6.9,axis='u')
    s.walls(-12,-4,2.8,7.2,0,2.7,mat='trim')  # long boarded ell-shed behind house, lower gable
    s.roof_gable(-12,-4,2.8,7.2,2.7,4.7,axis='u')
    F=((-16,-4.8),(-2,-4.8)); Bk=((-2,2.8),(-16,2.8))
    for u in (-14.8,-13.2,-8.5,-6.3,-3.6): s.win(F,(u+16)/14,0.8,1.0,2.8)
    s.win(F,(-11+16)/14,1.05,0.15,2.7,'door')  # asymmetric facade door
    for t in (0.12,0.88): s.win(Bk,t,0.8,1.0,2.8)  # rear windows clear of ell junction
    for t in (0.35,0.7): s.win(((-2,-4.8),(-2,2.8)),t,0.8,1.0,2.8)
    s.win(((-2,-4.8),(-2,2.8)),0.5,0.65,4.6,5.8)  # east gable attic window (now free of ell)
    s.win(((-16,2.8),(-16,-4.8)),0.5,0.65,4.6,5.8)
    for u in (-10.5,-8,-5.5): s.win(((-4,7.2),(-12,7.2)),( -4-u)/8,0.75,0.9,2.3)  # ell rear windows
    s.win(((-4,2.8),(-4,7.2)),0.5,0.9,0.15,2.3,'door')  # ell east door
    for v in (4.2,6.2): s.box(-12.06,-11.94,v-0.05,v+0.05,0,2.7,mat='accent')  # board joints, ell west end
    s.chimney(-9.5,-1.0,5.6,7.5,w=1.05,mat='accent')  # central chimney
    s.band(-16,-2,-4.8,2.8,0,0.45,mat='accent',off=0.05)
    s.steps(((-16,-4.8),(-2,-4.8)),(-11+16)/14,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.9m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
