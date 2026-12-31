#!/usr/bin/env python3
"""Bartlett--Cushman House (14000844), 82 Portsmouth Ave., Stratham, NH.
Evidence: Text+photos in Text PDF: 1827 Federal 2-story 5-bay facade west to Portsmouth Ave, 2 bays deep, clapboard granite foundation, cornerboards/watertable/cornice moldings, hip asphalt roof, 2 interior brick ridge chimneys, 2 c.1850 barrel dormers front slope, center entry 6-panel door sidelights elliptical louvered fan pilasters/entablature, 2/2 sash molded surrounds blinds, N/S shallow hipped vestibules, S c.1850 2-story 3-sided bay, E rear 2-story hip wing narrower + slender chimney.
MATCH: REJECTED top 07a803a3 score90 point-in-footprint area2004 name 'BMW of Stratham' - wrong identity/oversize commercial footprint at offset UTM point. Reassigned 198e9f07 from state file at NRHP-list coordinate 43.0122,-70.9172 SE corner Portsmouth/Bunker Hill, area250 messy ML outline incl. wing/trees; house extant town-owned per nomination/search. identity_held.
Identity: assumptive identity_held: reassigned, messy ML outline. Frame u at 90deg from east, explicit dimensions rooted in Overture footprint 198e9f07-63cd-4688-b1f8-332550827b1b v2 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="14000844"; NAME="Bartlett--Cushman House"; GERS="198e9f07-63cd-4688-b1f8-332550827b1b"
ANG=90; EAVE=7.0; TOTAL=9.9
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.48, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.917147100,43.012163124)
FOOTPRINTS=[{'gersId': '198e9f07-63cd-4688-b1f8-332550827b1b', 'version': 2, 'outline': [[-70.9172818, 43.0122837], [-70.9173207, 43.0121783], [-70.9172018, 43.0121549], [-70.9171947, 43.012174], [-70.9171518, 43.0121656], [-70.917161, 43.0121406], [-70.9171328, 43.0121351], [-70.9171423, 43.0121092], [-70.9171512, 43.0120853], [-70.9170396, 43.0120633], [-70.9170212, 43.0121131], [-70.9170954, 43.0121277], [-70.9170862, 43.0121526], [-70.9171074, 43.0121568], [-70.9170813, 43.0122277], [-70.9171686, 43.0122449], [-70.9171629, 43.0122603], [-70.9172818, 43.0122837]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000d30db9beb4ba51c00ee3248392814540689ce161b5ba51c0461cfc0e8f81454045b52d6fb3ba51c03afeb04a8e81454021246651b3ba51c046eee9ea8e814540ec9d769db2ba51c0701173a48e814540aa0a0dc4b2ba51c017fabbd28d814540b185c54db2ba51c01dd198a48d814540ce119e75b2ba51c088fd54cb8c8145402e5ff29ab2ba51c09521d8028c814540c3c8dcc6b0ba51c0ad7d4b4a8b81454046efaf79b0ba51c0352d0cec8c814540f893e7b0b1ba51c0177085668d8145403a27518ab1ba51c0dbc765378e814540db7a3ce3b1ba51c04636a15a8e8145407cd1c375b1ba51c07acd61ad90814540c27aede3b2ba51c07a85aa3d91814540b02605ccb2ba51c003c5d9be91814540d30db9beb4ba51c00ee3248392814540",-70.917147100,43.012163124)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,6,-4,5,0,7.0)
    s.roof_hip(-6,6,-4,5,7.0,9.9,3.2,over=0.4)
    s.walls(-3,3,-10,-4,0,6.0)
    s.roof_hip(-3,3,-10,-4,6.0,8.5,2.0,over=0.35)
    s.walls(-7.6,-5.6,0,4,0,6.2)
    s.roof_hip(-7.6,-5.6,0,4,6.2,7.1,0.8,over=0.25)
    s.walls(-1.2,1.2,5,6.2,0,3.2); s.roof_hip(-1.2,1.2,5,6.2,3.2,4.0,0.5,over=0.2)
    s.walls(6,7.2,-1.2,1.2,0,3.2); s.roof_hip(6,7.2,-1.2,1.2,3.2,4.0,0.5,over=0.2)
    # Openings/features
    F=((-6,5),(6,5))
    s.win(F,0.5,1.35,0.2,3.1,'door')
    s.win(F,0.5,1.5,3.25,3.9,'disc')
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,1.0,1.1,3.3); s.win(F,t,1.0,4.3,6.4)
    s.win(F,0.5,1.0,4.3,6.4)
    for seg in (((6,5),(6,-4)),((-6,-4),(-6,5))):
        for t in (0.28,0.72): s.win(seg,t,0.95,1.1,3.2); s.win(seg,t,0.95,4.3,6.3)
    for h0,h1 in ((1.0,3.0),(3.8,5.8)): s.win(((-7.6,4),(-5.6,4)),0.5,1.1,h0,h1,'arch')
    s.dormer(-3,3.6,'W',7.3,w=1.1,h=1.2,depth=1.4)
    s.dormer(3,3.6,'W',7.3,w=1.1,h=1.2,depth=1.4)
    # Materials/refinement
    s.band(-6,6,-4,5,6.6,7.0,mat='trim',off=0.1)
    s.band(-6,6,-4,5,0,0.6,mat='accent',off=0.07)
    s.chimney(-3.5,0.5,8.2,10.8,w=0.95,mat='accent'); s.chimney(3.5,0.5,8.2,10.8,w=0.95,mat='accent')
    s.chimney(0,-7,7.2,9.3,w=0.75,mat='accent')
    s.steps(F,0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.9m from nomination/web form + photo proportion; Overture height 6.29814338684082 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
