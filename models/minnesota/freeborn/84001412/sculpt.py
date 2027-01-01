#!/usr/bin/env python3
"""Albert Lea City Hall (84001412), 212 N. Broadway Ave., Albert Lea.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1903 Romanesque Revival city hall 44ft wide x ~123ft long, two stories on N Broadway (three exposed at rear slope), pressed brick, stone arches with granite columns, glazed enamel brick above 2nd-floor windows; original arch and stately bell tower removed 1956 (historic photo shows arched fire-hall openings, paired arched upper windows, corner tower - tower NOT modelled as removed).
MATCH: Point-in GERS 288ac0b5 score90 area1664m2 is merged with adjacent city-hall complex (documented footprint ~503m2); historic 13.4x37.5m strip modelled inside merged outline, footprintProblem too-big expected. Identity held.
Chosen GERS 288ac0b5-6e09-4944-9419-d3dde1579f06 v2 score 90.0 dist 0.0m area 1663.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 13.4m at 90deg, v depth 37.5m, front facade at +v, centre offset (-8,0.92).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001412"; NAME='Albert Lea City Hall'; GERS="288ac0b5-6e09-4944-9419-d3dde1579f06"
ANG=90; EAVE=9.2; TOTAL=11.0; W=13.4; D=37.5; CU=-8; CV=0.92
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-93.36910643,43.65034902)
FOOTPRINTS=[
 {'gersId': '288ac0b5-6e09-4944-9419-d3dde1579f06', 'version': 2, 'outline': [[-93.3693563, 43.6502061], [-93.3693564, 43.6501443], [-93.3688981, 43.6501439], [-93.3688978, 43.6502743], [-93.3688875, 43.6502743], [-93.3688874, 43.6503336], [-93.3689029, 43.6503337], [-93.3689027, 43.6504627], [-93.3688794, 43.6504627], [-93.3688793, 43.650596], [-93.3693506, 43.6505962], [-93.3693508, 43.6504014], [-93.3692914, 43.6504013], [-93.3692915, 43.6503876], [-93.3691029, 43.6503875], [-93.3691029, 43.6503353], [-93.3692888, 43.6503355], [-93.369289, 43.650206], [-93.3693563, 43.6502061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000095449b88a35757c0719417f439d345405fa40689a35757c02517aded37d345409ec3c6069c5757c0d21852ea37d345403fa484059c5757c0f3f631303cd34540ce1951da9b5757c0f3f631303cd3454004bae5d99b5757c0b7bea3213ed3454092b9e81a9c5757c04b7e7a223ed34540fef9111a9c5757c049e29b5c42d34540c2ca57b89b5757c049e29b5c42d34540f86aecb79b5757c04774cfba46d3454083f0b270a35757c071f37cbc46d3454018b08971a35757c0e522635a40d345406b6c6578a25757c050638c5940d3454036ccd078a25757c0aadc9fe63fd34540f616c5619f5757c0151dc9e53fd34540f616c5619f5757c09977e62f3ed34540ddb17d6da25757c0c2f693313ed345407171546ea25757c0dcd440f339d3454095449b88a35757c0719417f439d34540",-93.36910643,43.65034902)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.3,U1+0.3,V0-0.3,V1+0.3,EAVE,EAVE+0.45,mat='trim')
    s.box(U0+1.5,U1-1.5,V0+1.5,V1-1.5,EAVE+0.4,EAVE+0.9,mat='roof')
    # front (west, +v) arched fire-hall openings + paired upper arches
    for t in (0.22,0.5,0.78):
        s.win(F,t,2.7,0.1,4.1,'arch'); s.win(F,t,2.3,5.2,8.3,'arch')
    s.box(-2.0,2.0,V1,V1+0.22,8.55,9.15,mat='trim')  # date block, lettering not modelled
    for seg in (Lf,Rt):
        for t in (0.14,0.3,0.46,0.62,0.78,0.92):
            s.win(seg,t,1.3,1.4,3.9,'arch'); s.win(seg,t,1.3,5.4,8.1,'arch')
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.4,1.2,3.8); s.win(Bk,t,1.4,5.4,8.1)
    s.band(U0,U1,V0,V1,4.55,4.9,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 11.0m from nomination storeys/form + photo proportion; Overture height 9.386670112609863 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
