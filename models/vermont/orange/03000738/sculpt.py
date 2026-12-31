#!/usr/bin/env python3
"""Brock Hill Schoolhouse (03000738), Newbury, Orange County, VT.
Evidence: 1850 one-room Greek Revival schoolhouse 20ft6x24ft6, 2x2 bay, central entrance east gable end, wood frame/weatherboard painted white, front gable medium pitch, wide undecorated trim, cornice returns (Sec.7). Panel door with large single light; two windows each on south/west/north. 1864 combination woodshed/privy 20ft north, faces south, second contributing building (CB=2). Photos viewed: school+woodshed from road, side, woodshed gable.
Match: assumptive nearest 17.3m score 22.7 (<34), size 63m2 vs documented 47m2 inflated, on North Rd east-facing; woodshed candidate 10569032 (25.2m, 21m2, north) taken as extra footprint for CB2; larger 96bbc9b5 (87m) rejected.
Footprint problem: assumptive identity (score<34); outline inflated over documented 20.5x24.5ft; woodshed footprint separate GERS included.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 109.1 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='03000738'; NAME='Brock Hill Schoolhouse'; GERS='954d4bc8-8f6b-485b-bccf-b1d645f4317e'
ANG=109.1; EAVE=3.4; TOTAL=6.4
WALL=[0.94, 0.93, 0.9]; ROOF=[0.84, 0.8, 0.7]; ACCENT=[0.25, 0.25, 0.26]; TEXTURE='clapboard'
ANCHOR=(-72.1408556, 44.0999945)
FOOTPRINTS=[
 {'gersId': '954d4bc8-8f6b-485b-bccf-b1d645f4317e', 'version': 1, 'outline': [[-72.1408931, 44.099951], [-72.1407881, 44.099978], [-72.1408181, 44.100038], [-72.1409231, 44.100011], [-72.1408931, 44.099951]]},
 {'gersId': '10569032-2c82-409d-9632-94788a575ce2', 'version': 1, 'outline': [[-72.1408811, 44.100079], [-72.1408311, 44.100093], [-72.1408531, 44.100134], [-72.1409021, 44.100121], [-72.1408811, 44.100079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000da2e7e64040952c0eb19c231cb0c46409f4a17ac020952c0e5284014cc0c4640d58beb29030952c0ba2d910bce0c46400f7052e2040952c0c11e1329cd0c4640da2e7e64040952c0eb19c231cb0c4640',-72.1408556,44.0999945)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.15,3.15,-3.75,3.75,0,3.4)
    s.roof_gable(-3.15,3.15,-3.75,3.75,3.4,5.8,axis="v")
    s.walls(4.6,8.2,-4.6,-1.4,0,2.6)
    s.roof_gable(4.6,8.2,-4.6,-1.4,2.6,4.6,axis="u")
    s.win(((-3.15,-3.75),(3.15,-3.75)),0.5,0.95,0.1,2.25,"door")
    for x in (-3.15,3.15):
        for v in (-1.8,1.8): s.win(((x,-3.75),(x,3.75)),(v+3.75)/7.5,0.95,1.05,2.55)
    for u in (-1.6,1.6): s.win(((-3.15,3.75),(3.15,3.75)),(u+3.15)/6.3,0.95,1.05,2.55)
    s.win(((4.6,-4.6),(8.2,-4.6)),0.3,0.9,0.1,2.05,"door")   # hallway/privy door (left)
    s.win(((4.6,-4.6),(8.2,-4.6)),0.72,0.9,0.1,2.05,"door")  # woodshed door (right)
    s.win(((8.2,-4.6),(8.2,-1.4)),0.5,0.55,1.35,1.95)  # small privy opening, no sash

    s.band(-3.15,3.15,-3.75,3.75,0,0.35,mat="accent",off=0.05)
    s.band(-3.15,3.15,-3.75,3.75,3.12,3.4,mat="trim",off=0.1)
    s.chimney(0,2.2,4.9,6.4,w=0.55,mat="accent")
    s.band(4.6,8.2,-4.6,-1.4,2.38,2.6,mat="trim",off=0.08)

    # --- stage-5 fix: white cedar roof (above), 2/2 rhythm, woodshed/privy split ---
    for x in (-3.15,3.15):  # 2/2 muntin cross + trim on south/north windows
        o=0.1 if x>0 else -0.1
        for v in (-1.8,1.8):
            s.box(x+o-0.05,x+o+0.05,v-0.48,v+0.48,1.78,1.84,mat="trim"); s.box(x+o-0.05,x+o+0.05,v-0.03,v+0.03,1.05,2.55,mat="trim")
            s.box(x+o-0.07,x+o+0.07,v-0.62,v+0.62,2.55,2.72,mat="trim"); s.box(x+o-0.07,x+o+0.07,v-0.62,v+0.62,0.92,1.06,mat="trim")
    for u in (-1.6,1.6):  # west 2/2 pair
        s.box(u-0.48,u+0.48,3.82,3.9,1.78,1.84,mat="trim"); s.box(u-0.03,u+0.03,3.82,3.9,1.05,2.55,mat="trim")
    s.box(-3.3,3.3,-3.92,-3.75,3.18,3.42,mat="trim"); s.box(-3.3,3.3,3.75,3.92,3.18,3.42,mat="trim")  # cornice returns/frieze
    s.box(-0.72,0.72,-3.92,-3.75,2.28,2.48,mat="trim")  # door head trim; large single light below
    s.win(((-3.15,-3.75),(3.15,-3.75)),0.5,0.62,1.35,2.2)
    s.box(-0.75,0.75,-4.35,-3.75,0,0.18,mat="accent")  # concrete step
    s.column(1.15,-4.25,0,6.1,r=0.05); s.cone(1.15,-4.25,0.11,6.1,6.45,mat="trim",seg=6)  # wooden flagpole, east
    # woodshed/privy: privy lean-to volumes on north side + shed roofs, distinct from woodshed gable
    for u0 in (4.75,6.65):
        s.walls(u0,u0+1.35,-1.4,-0.15,0,2.15); s.roof_shed_v(u0,u0+1.35,-1.4,-0.15,2.5,2.15,mat="accent")
        s.win(((u0,-0.15),(u0+1.35,-0.15)),0.5,0.45,1.3,1.85)  # small privy opening
    s.box(6.35,6.5,-4.72,-4.6,0.1,2.2,mat="trim")  # division between the two south doors
    s.band(4.6,8.2,-4.6,-1.4,0,0.32,mat="accent",off=0.05)  # fieldstone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m, ridge 5.8m (Overture height 5.8m), chimney 6.4m; woodshed eave 2.6m ridge 4.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
