#!/usr/bin/env python3
"""Gen. James Mitchell Varnum House (71000016), East Greenwich, Kent County, RI.
Evidence: 1773 two-storey five-bay clapboard house, two interior brick chimneys through gable-on-hip roof, coursed granite ashlar foundation, faces east toward cove (Section 7).
Evidence: Central entrance panelled door, one-storey portico: pedimented design pushed forward on fluted Ionic pilasters + free-standing unfluted Ionic columns.
Evidence: 12/12 sash heavy molded sills, first-floor projecting capping cornices, elaborate modillioned main cornice not broken out; rear stair window segmental arch 20-light; lateral bay windows rear first floor.
Match: REASSIGNED: rejected top 4c6860b4 score 31.1 dist 8.9m named 'Dr. Eldredge House' (different documented mansion NW). Chosen 05bf22cb score 23.1 dist 16.9m <=25m flagged assumptive, 7.8x14.6m with 14.6m east front = five bays facing east as documented; 05f47cf6 south L-block rejected as neighbour/addition, 3261edcc small west block as outbuilding. Identity: assumptive, orientation/size convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="71000016"; NAME="Gen. James Mitchell Varnum House"; GERS="05bf22cb-2ac2-4ee6-92b3-03d939ca90e0"
ANG=0; EAVE=6.3; TOTAL=9.8
WALL=[0.93, 0.91, 0.86]; ROOF=[0.36, 0.34, 0.32]; ACCENT=[0.42, 0.31, 0.25]; TEXTURE="clapboard"
ANCHOR=(-71.451034575, 41.66368875)
FOOTPRINTS=[
 {'gersId': '05bf22cb-2ac2-4ee6-92b3-03d939ca90e0', 'version': 2, 'outline': [[-71.4509897, 41.6637547], [-71.4510838, 41.6637529], [-71.4510795, 41.6636228], [-71.4509853, 41.6636246], [-71.4509897, 41.6637547]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004d15e703dddc51c07c88fce9f5d444405930968ededc51c00510e3daf5d4444059198d7cdedc51c0a2708797f1d44440839e72f1dcdc51c019e9a0a6f1d444404d15e703dddc51c07c88fce9f5d44440",-71.451034575,41.66368875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u east depth, v north; east front u=3.9, 5 bays along v)
    s.walls(-3.9,3.9,-7.3,7.3,0,6.3)
    s.roof_hip(-3.9,3.9,-7.3,7.3,6.3,8.6,2.6)
    s.roof_gable(-1.6,1.6,-4.9,4.9,8.45,9.8,axis="v",over=0.12)
    # stage-2 identity/openings
    for v in (-5.8,-2.9,2.9,5.8):
        s.win(((3.9,-7.3),(3.9,7.3)),(v+7.3)/14.6,1.1,1.3,3.6); s.win(((3.9,-7.3),(3.9,7.3)),(v+7.3)/14.6,1.1,4.15,6.0)
    s.win(((3.9,-7.3),(3.9,7.3)),0.5,1.1,4.15,6.0)
    s.win(((3.9,-7.3),(3.9,7.3)),0.5,1.35,0.15,3.1,"door")
    for v in (-5.8,-2.9,0,2.9,5.8):
        s.win(((-3.9,-7.3),(-3.9,7.3)),(v+7.3)/14.6,1.05,1.3,3.6); s.win(((-3.9,-7.3),(-3.9,7.3)),(v+7.3)/14.6,1.05,4.15,6.0)
    s.win(((-3.9,-7.3),(-3.9,7.3)),0.5,1.15,3.4,5.6,"arch")
    for u in (-2.2,0.6):
        s.win(((-3.9,7.3),(3.9,7.3)),(u+3.9)/7.8,1.0,1.3,3.6); s.win(((-3.9,7.3),(3.9,7.3)),(u+3.9)/7.8,1.0,4.15,6.0)
        s.win(((-3.9,-7.3),(3.9,-7.3)),(u+3.9)/7.8,1.0,1.3,3.6); s.win(((-3.9,-7.3),(3.9,-7.3)),(u+3.9)/7.8,1.0,4.15,6.0)
    # portico east centre
    for v in (-1.35,1.35): s.column(5.05,v,0.3,3.75,r=0.16)
    s.box(3.85,5.35,-1.85,1.85,3.75,4.1,mat="trim"); s.roof_gable(3.85,5.45,-1.95,1.95,4.1,4.95,axis="u",over=0.1)
    s.steps(((3.9,-7.3),(3.9,7.3)),0.5,w=2.2,top=0.5,n=3)
    for v in (-4.2,4.2):
        s.box(-4.55,-3.9,v-1.0,v+1.0,0.7,3.7,mat="wall"); s.box(-4.65,-3.85,v-1.1,v+1.1,3.7,3.95,mat="roof")
        s.win(((-4.55,v-1.0),(-4.55,v+1.0)),0.5,1.3,1.1,3.4)
    s.chimney(0,-3.6,8.6,10.5,w=0.95,mat="wall"); s.chimney(0,3.6,8.6,10.5,w=0.95,mat="wall")
    # stage-3 materials/refinement
    s.band(-3.9,3.9,-7.3,7.3,0,0.8,mat="accent",off=0.08)
    s.band(-3.9,3.9,-7.3,7.3,6.0,6.3,mat="trim",off=0.12)
    s.brackets(((4.02,-7.1),(4.02,7.1)),6.0,n=19)
    for v in (-5.8,-2.9,0,2.9,5.8): s.box(3.88,4.06,v-0.7,v+0.7,3.6,3.82,mat="trim")
    for v in (-5.8,-2.9,2.9,5.8):
        for dv in (-0.82,0.82):
            s.box(3.9,4.02,v+dv-0.24,v+dv+0.24,1.3,3.6,mat="accent"); s.box(3.9,4.02,v+dv-0.24,v+dv+0.24,4.15,6.0,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3m/gable-on-hip ridge 9.8m from 2 storeys in nomination; Overture height 5.22m below eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
