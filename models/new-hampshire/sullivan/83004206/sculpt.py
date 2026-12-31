#!/usr/bin/env python3
"""Acworth Silsby Library (83004206), Intersection of Cold Pond and Lynn Hill Rds., Acworth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1.5-story brick in red mortar, hipped Vermont sea-green slate roof, T plan; front block 40x18ft 3 bays, centre projecting pavilion, semicircular arch recessed double doors + fanlight, 5 granite steps between buttresses, corbelled cornice, brick gable with granite tablet + finial, paired 1/1 windows with coloured-glass transoms flanking and on sides; rear wing 25x24ft, four narrow windows each side, pair at rear; fieldstone foundation, granite water table; chimney through wing ridge. Photo 1 viewed.
MATCH: confident by name convergence: exact name 'Acworth Silsby Library' class library, 39.8m, 152.5m2 T-plan outline matching 40x18ft front + 25x24ft wing; score 25.2 only because NRHP point offset. Rejected nearer 24.2m/326m2 unnamed rectangle (wrong size/plan) and Acworth Town Hall 199.9m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.4m at 90.0deg, v depth 14.5m (see build() for front side).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004206"; NAME='Acworth Silsby Library'; GERS="3fb8d484-2d9f-4230-8218-99602cfcbee0"
ANG=90.0; EAVE=4.6; TOTAL=7.4; W=13.4; D=14.5
WALL=[0.52, 0.27, 0.22, 1]; ROOF=[0.3, 0.42, 0.36, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-72.29249238888889,43.21818338888889)
FOOTPRINTS=[
 {'gersId': '3fb8d484-2d9f-4230-8218-99602cfcbee0', 'version': 1, 'outline': [[-72.2924846, 43.218242], [-72.2925727, 43.2182411], [-72.2925717, 43.2181879], [-72.2925703, 43.21812], [-72.2924809, 43.2181209], [-72.2924815, 43.2181487], [-72.2923921, 43.2181497], [-72.2923936, 43.2182206], [-72.2924841, 43.2182196], [-72.2924846, 43.218242]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000005ae55311b81252c08b4e965aef9b4540f48cd882b91252c050920953ef9b45400ccfa67eb91252c00371c394ed9b4540fa91c778b91252c0404d2d5beb9b4540190dcf01b81252c07c09ba62eb9b4540d74b5304b81252c01c15ee4bec9b4540f6c65a8db61252c0ec905154ec9b4540d263a593b61252c0212812a7ee9b454066063b0fb81252c050acae9eee9b45405ae55311b81252c08b4e965aef9b4540",-72.29249238888889,43.21818338888889)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.7,6.7,1.8,7.25,0,4.6)  # front block (u=N-S), facade +v west
    s.roof_hip(-6.7,6.7,1.8,7.25,4.6,7.0,2.2,over=0.35)
    s.walls(-3.8,3.8,-7.25,1.8,0,4.6)  # rear stack wing
    s.roof_hip(-3.8,3.8,-7.25,1.8,4.6,7.4,2.6,over=0.35)
    s.walls(-1.9,1.9,7.25,7.85,0,4.6)  # projecting centre pavilion
    s.roof_gable(-1.9,1.9,5.4,7.85,4.6,6.9,axis='v',over=0.2)  # pavilion gable/tablet zone
    F=((6.7,7.25),(-6.7,7.25)); PF=((1.9,7.85),(-1.9,7.85))
    for u in (-4.9,-3.7,3.7,4.9): s.win(F,(6.7-u)/13.4,0.95,1.25,3.9)  # paired sash + transom read
    s.win(PF,0.5,1.75,0.55,3.55,'arch')  # recessed arched double doorway + fanlight
    for seg in (((-6.7,7.25),(-6.7,1.8)),((6.7,1.8),(6.7,7.25))):
        for t in (0.38,0.62): s.win(seg,t,0.9,1.25,3.8)
    for seg in (((-3.8,1.8),(-3.8,-7.25)),((3.8,-7.25),(3.8,1.8))):
        for t in (0.16,0.39,0.61,0.84): s.win(seg,t,0.7,1.3,3.7)  # four narrow wing windows
    Bk=((-3.8,-7.25),(3.8,-7.25))
    for t in (0.42,0.58): s.win(Bk,t,0.9,1.3,3.8)
    s.band(-6.7,6.7,1.8,7.25,4.25,4.6,mat='accent',off=0.1)  # corbelled cornice
    s.band(-3.8,3.8,-7.25,1.8,4.25,4.6,mat='accent',off=0.1)
    s.band(-6.7,6.7,1.8,7.25,0,0.75,mat='trim',off=0.08)  # fieldstone/granite water table
    s.box(-1.35,1.35,7.8,7.95,4.85,5.75,mat='trim')  # granite name tablet (lettering not modelled)
    s.box(-0.75,0.75,7.8,7.95,3.95,4.35,mat='trim')  # 1891 date block
    s.chimney(0,-5.6,6.4,8.3,0.8,mat='wall')
    s.steps(PF,0.5,w=2.3,top=0.65,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 7.4m from 1.5-story form, 40x18ft front block + Photo 1.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
