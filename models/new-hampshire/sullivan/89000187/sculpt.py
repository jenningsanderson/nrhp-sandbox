#!/usr/bin/env python3
"""South Congregational Church (89000187), 58 S. Main St., Newport.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. 1823 Federal brick church, granite foundation slate roof, west facade 5 bays blind arcades white imposts, 6 bays sides, triple-portal pavilion pedimented, 6-panel doors pilasters fanlights granite steps, 12/12 windows blinds, flushboard pediments ovoid window, guttae/bracket cornice; four-stage tower: clapboard base circular openings, open arched belfry balustrade urns, octagonal drum louvered arches, smaller octagonal drum oval panels, bulbous roof copper ball/spindle weathervane, Revere bell. Rear/south 1.5-story brick chapel addition perpendicular + 1987 1-story addition. Parsonage north separate contributing building not modelled. Photos 1/3 viewed.
MATCH: Chosen 38a32e27 score41.2 dist23.8m name-sim 1.00 'South Congregational Church' area880.7m2 church+additions; confident. Rejected 9920255d 218.6m2 north = parsonage, 7617a6fb/4232da0f fragments/other buildings.
Frame: u at 0.0deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000187"; NAME="South Congregational Church"; GERS="38a32e27-9bce-47a0-9213-6daad100c5e2"
ANG=0.0; EAVE=9.5; TOTAL=30.0
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.94, 0.93, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-72.1700582,43.3609178)
FOOTPRINTS=[{'gersId': '38a32e27-9bce-47a0-9213-6daad100c5e2', 'version': 3, 'outline': [[-72.1700099, 43.3609784], [-72.1700565, 43.3610715], [-72.1702097, 43.361031], [-72.1701633, 43.3609384], [-72.1703796, 43.3608812], [-72.1703053, 43.3607329], [-72.1699934, 43.3608155], [-72.169983, 43.3607948], [-72.1698111, 43.3608403], [-72.1698801, 43.360978], [-72.1699453, 43.3609607], [-72.1699607, 43.3609915], [-72.1700099, 43.3609784]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000c21f3471e10a52c0fd474b8a34ae4540397ea834e20a52c04302469737ae454091bd39b7e40a52c0cceb884336ae4540af1e9cf4e30a52c06fefbf3a33ae4540f579d67fe70a52c0e1deeb5a31ae454078753348e60a52c0ae0be47e2cae45404b62ff2be10a52c0e831ca332fae454010786000e10a52c08f4825862eae4540dc3f602fde0a52c017cad30330ae4540706fc850df0a52c0aa49f08634ae4540f8664062e00a52c015d2d0f533ae4540bd06d8a2e00a52c026512ff834ae4540c21f3471e10a52c0fd474b8a34ae4540",-72.1700582,43.3609178)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11,13,-3,14,0,9.5); s.roof_gable(-11,13,-3,14,9.5,13.8,axis='u',over=.45)
    s.walls(-13.2,-11,0.5,10.5,0,7.6); s.roof_gable(-13.2,-11,0.5,10.5,7.6,9.8,axis='u',over=.35)
    s.walls(0,16,-13,-3,0,5.2); s.roof_gable(0,16,-13,-3,5.2,7.8,axis='v',over=.35)
    s.walls(-20,0,-16,-6,0,4.6); s.roof_shed_v(-20,0,-16,-6,4.6,5.6,over=.3)
    s.box(-12.2,-6.8,2.8,8.2,9.0,16.0,mat='trim')
    F=((-13.2,0.5),(-13.2,10.5))
    for t in (.22,.5,.78):
        s.win(F,t,1.25,0,3.4,'door'); s.win(F,t,1.1,3.55,4.6,'arch'); s.win(F,t,1.0,5.6,8.2,'arch')
    for seg in (((-11,14),(13,14)),((13,-3),(-11,-3))):
        for t in (.12,.28,.44,.6,.76,.9):
            s.win(seg,t,1.05,1.2,4.2); s.win(seg,t,1.05,5.4,8.4,'arch')
    s.win(((-13.2,0.5),(-13.2,10.5)),.5,.9,8.15,9.0,'disc')
    # Stage 5: west-facade blind arcades flanking pavilion, brick recess + white imposts (was plain)
    for seg in (((-11,-3),(-11,0.5)),((-11,14),(-11,10.5))): s.win(seg,.5,1.6,1.0,5.2,'arch',mat='wall')
    for v in (-2.1,-0.4,11.4,13.1): s.box(-11.18,-10.94,v-.18,v+.18,4.05,4.38,mat='trim')
    # side 6-bay blind-arcade rhythm: pilasters between bays + impost string course
    for u in (-10.8,-6.2,-2.36,1.48,5.32,8.92,12.8): s.box(u-.18,u+.18,13.94,14.16,0.8,8.9,mat='trim')
    for u in (-10.8,-6.2,-2.36): s.box(u-.18,u+.18,-3.16,-2.94,0.8,8.9,mat='trim')  # south, west of chapel
    s.band(-11,13,-3,14,4.55,4.85,mat='trim',off=.1)
    for t in (.25,.5,.75): s.win(((0,-13),(16,-13)),t,.95,1.0,3.4)
    for seg in (((16,-13),(16,-3)),((0,-3),(0,-13))):
        for t in (.35,.65): s.win(seg,t,.9,1.0,3.4)  # chapel ends, regular
    for t in (.2,.4,.6,.8): s.win(((-20,-16),(0,-16)),t,1.1,1.0,3.2)  # 1987 addition, regular row
    s.win(((-20,-16),(0,-16)),.5,1.0,0,2.6,'door')
    s.band(0,16,-13,-3,4.9,5.2,mat='trim',off=.08); s.band(-20,0,-16,-6,4.3,4.6,mat='trim',off=.08)  # addition eave lines tidied
    s.box(-12.6,-6.4,2.4,8.6,15.8,16.4,mat='trim')
    s.box(-11.9,-7.1,3.1,7.9,16.4,20.6,mat='trim')
    for seg in (((-11.9,3.1),(-11.9,7.9)),((-7.1,7.9),(-7.1,3.1)),((-11.9,7.9),(-7.1,7.9)),((-7.1,3.1),(-11.9,3.1))):
        s.win(seg,.5,1.7,17.2,20.0,'arch')
    s.box(-12.4,-6.6,2.6,8.4,20.6,21.2,mat='trim'); s.rail(((-12.4,2.6),(-12.4,8.4)),21.2,21.9,n=9)
    s.cyl(-9.5,5.5,2.25,21.2,24.6,mat='trim',seg=8)
    s.cyl(-9.5,5.5,1.65,24.6,27.4,mat='trim',seg=8)
    s.cone(-9.5,5.5,1.95,27.4,29.6,mat='roof',seg=8); s.cyl(-9.5,5.5,.09,29.6,30.6,mat='accent',seg=6)
    for u,v in ((-12.3,2.7),(-12.3,8.3),(-6.7,2.7),(-6.7,8.3)): s.cyl(u,v,.28,16.4,17.3,mat='trim',seg=8)
    s.band(-11,13,-3,14,8.9,9.5,mat='trim',off=.12); s.brackets(((-11,14.45),(13,14.45)),9.4,n=14)
    s.steps(F,.5,w=5.5,top=.7,n=4); s.chimney(11,5.5,12.2,14.6,.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"two-story church eave/ridge + four-stage tower total from photos proportion; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
