#!/usr/bin/env python3
"""Stone Mill (73000181), Middlebury, Addison County, VT.
Evidence: Stone Mill, Middlebury: rectangular random-ashlar stone mill on Otter Creek, gable roof, brick interior chimney, vertical column of deeply inset loading doors in gable end (Sec.7).
Evidence: Combination wood/stone turbine house attached; extensive interior replacement.
Evidence: Footprint cross plan modelled as stone main block + turbine-house side volumes.
Match: assumptive (nearest footprint 26.7m on Mill St, stone mill plan/size converge; score 13.3 weak reassessed). Chosen 93a45573-24b8-4c52-984a-574040ff7954 score 13.3 dist 26.7m.
Footprint problem: weak match flagged; cross footprint merges mill and turbine house
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 33.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="73000181"; NAME='Stone Mill'; GERS="93a45573-24b8-4c52-984a-574040ff7954"
ANG=33.0; EAVE=6.8; TOTAL=11.8
WALL=[0.70, 0.66, 0.58]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="stone"
ANCHOR=(-73.17059900833333, 44.01783821666667)
FOOTPRINTS=[
 {'gersId': '93a45573-24b8-4c52-984a-574040ff7954', 'version': 1, 'outline': [[-73.1706477, 44.0178438], [-73.1706907, 44.0178206], [-73.1706585, 44.0177849], [-73.1706115, 44.0178052], [-73.1705928, 44.0177878], [-73.1705364, 44.0178139], [-73.1705552, 44.0178303], [-73.1705056, 44.0178524], [-73.1705404, 44.017892], [-73.1705847, 44.0178746], [-73.1706035, 44.0178901], [-73.1706611, 44.017863], [-73.1706477, 44.0178438]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000cfa854e4eb4a52c0dbb7a4b448024640ce8eaf98ec4a52c0f91807f2470246403412a111ec4a52c06bee8dc64602464094347f4ceb4a52c070d9d77047024640b73b10feea4a52c047a2e1de46024640c4318111ea4a52c005f5d2b9470246406a8a5b60ea4a52c05eb06543480246403bf25190e94a52c0db13c9fc4802464064294822ea4a52c0166ef9484a024640acec16dcea4a52c0ec3603b7490246405245f12aeb4a52c00a3609394a024640c3cc881cec4a52c07b67b45549024640cfa854e4eb4a52c0dbb7a4b448024640",-73.17059900833333,44.01783821666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-7.2,7.2,-2.6,2.6,0,9.0)
    s.roof_gable(-7.2,7.2,-2.6,2.6,9.0,11.6,axis='u')
    s.walls(-2.8,2.8,-5.0,-2.6,0,5.2)
    s.roof_shed_v(-2.8,2.8,-5.0,-2.6,5.2,6.9)
    s.walls(-2.8,2.8,2.6,5.0,0,5.2)
    s.roof_shed_v(-2.8,2.8,2.6,5.0,6.9,5.2)
    # identity/openings
    W(((-7.2,-2.6),(7.2,-2.6)),[0.125, 0.375, 0.625, 0.875],1.22,1.2,3.0,'rect')
    W(((7.2,2.6),(-7.2,2.6)),[0.125, 0.375, 0.625, 0.875],1.22,1.2,3.0,'rect')
    W(((-7.2,-2.6),(7.2,-2.6)),[0.125, 0.375, 0.625, 0.875],1.20,3.6,5.6,'rect'); W(((-7.2,-2.6),(7.2,-2.6)),[0.125, 0.375, 0.625, 0.875],1.20,6.4,8.5,'rect')
    W(((7.2,2.6),(-7.2,2.6)),[0.125, 0.375, 0.625, 0.875],1.20,3.6,5.6,'rect'); W(((7.2,2.6),(-7.2,2.6)),[0.125, 0.375, 0.625, 0.875],1.20,6.4,8.5,'rect')
    W(((-2.8,-5.0),(2.8,-5.0)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((2.8,-2.6),(-2.8,-2.6)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-2.8,2.6),(2.8,2.6)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((2.8,5.0),(-2.8,5.0)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    s.win(((7.2,-2.6),(7.2,2.6)),0.5,1.35,0.2,2.9,'door')
    for h0,h1 in [(0.3,2.5),(3.2,5.4),(6.1,8.3),(8.7,10.6)]: s.win(((7.2,-2.6),(7.2,2.6)),0.5,1.5,h0,h1,'door')
    s.chimney(-5.5,0,10.4,11.8,w=0.65,mat='wall')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-7.2,7.2,-2.6,2.6,0,0.7,mat='trim',off=0.08)
    s.win(((-2.8,-5.0),(2.8,-5.0)),0.5,1.3,0.15,2.8,'door'); s.band(-7.2,7.2,-2.6,2.6,8.55,9.0,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.4m from mill stories/photos; Overture height 5.8m ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
