#!/usr/bin/env python3
"""Richard Hayes House (86000283), 184 Gonic Rd. Rochester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1787 vernacular Federal, unusual original L-shape 2.5-story, two nearly identical 5-bay center-entry facades west and south; each wing ~40x20ft gable asphalt roof, ridges intersect SW corner half-hipped look, boxed cornice, large parged fireplace chimney each ridge (west larger tapering), clapboard corner boards, cut granite foundation, 2/2 sash architrave surrounds; west entry sidelights tapering pilasters partial entablature blind fan, granite steps; south entry similar; east gable 2 bays square attic windows, picture window SE; shed-roof single-story rear protrusion c1940; garage/shed minor noncontributing not modelled.
MATCH: REJECTED top c5076c56 37m2 9.7x3.9m (garage/shed) dist9.3m. Reassigned 383b48ee 139m2 12-vertex L-plan dist16.4m height7.5m matching L-shaped 40x20ft wings; assumptive identity_held (<=25m, size/shape convergence).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -26.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000283'; NAME='Richard Hayes House'; GERS='383b48ee-3bc0-478f-8c0c-e24811428de5'
ANG=-26.0; EAVE=5.6; TOTAL=9.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.5, 0.42, 0.36, 1]; TEXTURE='clapboard'
ANCHOR=(-70.97873568181818, 43.26083999090909)
FOOTPRINTS=[
 {'gersId': '383b48ee-3bc0-478f-8c0c-e24811428de5', 'version': 2, 'outline': [[-70.9787585, 43.2608755], [-70.97879, 43.2608867], [-70.9788549, 43.2607896], [-70.9787063, 43.2607365], [-70.9786723, 43.2607876], [-70.978725, 43.2608063], [-70.9786953, 43.260851], [-70.9786929, 43.2608546], [-70.9787324, 43.2608689], [-70.9787201, 43.2608872], [-70.9787448, 43.260896], [-70.9787585, 43.2608755]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000a60bb1faa3be51c0f0694e5e64a14540b8e9cf7ea4be51c00e3b42bc64a14540e1c1058fa5be51c08791b98d61a14540e8b8bf1fa3be51c0cf2f4ad05fa1454012802491a2be51c0e699f27c61a14540c4b12e6ea3be51c09e8bd01962a14540ee8f9cf1a2be51c08010c99063a14540f4948be7a2be51c06e01fcae63a145404762388da3be51c09105f12664a14540065ca159a3be51c0f6f873c064a1454053c83ac1a3be51c020d4450a65a14540a60bb1faa3be51c0f0694e5e64a14540',-70.97873568181818,43.26083999090909)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD): west facade regularised from six irregular
    # upper bays to the documented five-bay centre-entry facade (same
    # rhythm as south facade); entry surrounds added at both entries
    # (sidelights, tapering pilasters, partial entablature, blind fan).
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-7.2,-1.1,0,5.6); s.roof_gable(-6.1,6.1,-7.2,-1.1,5.6,8.3,axis='u',over=0.35)
    s.walls(-6.1,0.1,-1.1,5.1,0,5.6); s.roof_gable(-6.1,0.1,-1.1,5.1,5.6,8.3,axis='v',over=0.35)
    s.walls(0.1,3.4,-1.1,2.6,0,2.9); s.roof_shed_u(0.1,3.4,-1.1,2.6,3.3,2.7,over=0.2)
    F=((-6.1,-7.2),(6.1,-7.2)); Lf=((-6.1,5.1),(-6.1,-7.2))
    # south facade: 5 regular bays, centre entry, centre upper window
    s.win(F,0.5,1.2,0.15,2.6,'door')
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,0.95,1.0,2.8)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,0.95,3.6,5.25)
    # west facade: 5 regular bays, centre entry (t=0.5, v=-1.05)
    s.win(Lf,0.5,1.2,0.15,2.6,'door')
    for t in (0.1,0.3,0.7,0.9): s.win(Lf,t,0.95,1.0,2.8)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(Lf,t,0.95,3.6,5.25)
    # entry surrounds: sidelights + blind fan + pilasters + entablature
    for dt in (-0.045,0.045):
        s.win(F,0.5+dt,0.32,0.4,2.45); s.win(Lf,0.5+dt,0.32,0.4,2.45)
    s.win(F,0.5,1.0,2.68,3.15,'disc'); s.win(Lf,0.5,1.0,2.68,3.15,'disc')
    for uu in (-0.95,0.95): s.box(uu-0.11,uu+0.11,-7.42,-7.18,0.15,2.65,mat='trim')
    for vv in (-2.0,-0.1): s.box(-6.34,-6.1,vv-0.11,vv+0.11,0.15,2.65,mat='trim')
    s.box(-1.05,1.05,-7.45,-7.18,2.65,3.05,mat='trim')
    s.box(-6.35,-6.08,-2.1,0.0,2.65,3.05,mat='trim')
    for t in (0.32,0.68): s.win(((6.1,-7.2),(6.1,-1.1)),t,0.85,3.6,5.25); s.win(((6.1,-7.2),(6.1,-1.1)),t,0.8,6.3,7.3)
    s.win(((6.1,-7.2),(6.1,-1.1)),0.5,1.7,1.0,2.7)  # SE picture window
    s.band(-6.1,6.1,-7.2,-1.1,5.25,5.6,mat='trim',off=0.09); s.band(-6.1,0.1,-1.1,5.1,5.25,5.6,mat='trim',off=0.09)  # boxed cornice
    s.band(-6.1,6.1,-7.2,-1.1,0,0.5,mat='accent',off=0.05)  # cut granite foundation
    for uu,vv in ((-6.1,-7.2),(6.1,-7.2),(-6.1,5.1)):  # corner boards
        s.box(uu-0.09,uu+0.09,vv-0.09,vv+0.09,0,5.6,mat='trim')
    s.chimney(1.8,-4.15,7.2,9.0,1.0,mat='accent'); s.chimney(-3.0,2.6,7.2,8.9,0.9,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.35,n=2); s.steps(Lf,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.3m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
