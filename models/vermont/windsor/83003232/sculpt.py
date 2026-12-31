#!/usr/bin/env python3
"""Royalton Mill Complex (83003232), South Royalton, Windsor County, VT.
Evidence: Royalton Mill Complex: Cape millhouse 1780-81 38x26ft 1.5-story five-bay central chimney; c.1875/1840 duplex tenant house 2.5-story wood frame nearest road; c.1880 barn (Section 7).
Evidence: Duplex five-bay facade high kneewall two entrances, gable roof cupola louvered vents (barn description in OCR).
Evidence: Collapsed mill/dams north outside boundaries, not modelled. Photos viewed.
Match: confident-ish (nearest 3.6m, score 36.4); footprint merges duplex+millhouse/barn. Chosen 6e9d9e44-2da9-461a-b87b-a156c7dd446a score 36.4 dist 3.6m.
Footprint problem: complex footprint; duplex principal + Cape sub-block modelled, barn simplified, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -2.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="83003232"; NAME='Royalton Mill Complex'; GERS="6e9d9e44-2da9-461a-b87b-a156c7dd446a"
ANG=-2.6; EAVE=6.8; TOTAL=9.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.51510634545456, 43.83178920909091)
FOOTPRINTS=[
 {'gersId': '6e9d9e44-2da9-461a-b87b-a156c7dd446a', 'version': 1, 'outline': [[-72.5149362, 43.8317954], [-72.5149331, 43.8318461], [-72.5150508, 43.8318501], [-72.5151585, 43.8318537], [-72.5151639, 43.8317686], [-72.5152987, 43.8317732], [-72.5153014, 43.8317348], [-72.5151095, 43.8317284], [-72.5151068, 43.8317667], [-72.5150566, 43.831765], [-72.5150543, 43.8317993], [-72.5149362, 43.8317954]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000b2a1f6b6f42052c04bfb8b4578ea45402f08f6a9f42052c00f67d9ee79ea4540d571a197f62052c0505667107aea454069705b5bf82052c03f479a2e7aea45401ca50172f82052c07b6bbb6477ea4540f70a66a7fa2052c03ad8518b77ea45405025b9b2fa2052c0f978324976ea4540f816d68df72052c0c493821376ea45409ffc8282f72052c07033cb5477ea4540b125f5aff62052c08d7a884677ea4540828a4fa6f62052c0f82a436678ea4540b2a1f6b6f42052c04bfb8b4578ea4540",-72.51510634545456,43.83178920909091)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(4.1,13.6,-2.5,6.9,0,6.8)
    s.roof_gable(4.1,13.6,-2.5,6.9,6.8,9.8,axis='v')
    s.walls(-15.4,4.1,-6.7,-2.5,0,3.4)
    s.roof_gable(-15.4,4.1,-6.7,-2.5,3.4,5.8,axis='u')
    # openings / identity features
    W(((4.1,-2.5),(13.6,-2.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((13.6,6.9),(4.1,6.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((4.1,6.9),(4.1,-2.5)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((13.6,-2.5),(13.6,6.9)),[0.167, 0.5, 0.833],1.05,1.0,3.1)
    W(((4.1,-2.5),(13.6,-2.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,6.4)
    W(((13.6,6.9),(4.1,6.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.1,6.4)
    W(((4.1,6.9),(4.1,-2.5)),[0.167, 0.5, 0.833],1.05,4.1,6.4)
    W(((13.6,-2.5),(13.6,6.9)),[0.167, 0.5, 0.833],1.05,4.1,6.4)
    W(((-15.4,-6.7),(4.1,-6.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.9,2.7)
    W(((4.1,-2.5),(-15.4,-2.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,0.9,2.7)
    W(((-15.4,-2.5),(-15.4,-6.7)),[0.25, 0.75],1.05,0.9,2.7)
    W(((4.1,-6.7),(4.1,-2.5)),[0.25, 0.75],1.05,0.9,2.7)
    s.win(((13.6,-2.5),(13.6,6.9)),0.5,1.25,0.25,2.85,'door')
    s.chimney(-9.6,-4.6,4.9,6.9,w=0.9,mat='accent')
    # materials / refinement
    s.band(4.1,13.6,-2.5,6.9,6.3,6.8,mat='trim',off=0.09)

    # stage-5 fix: barn + its cupola, Cape partition, duplex entrances
    for v in (-6.7,-2.5): s.box(-3.98,-3.62,v-0.18,v+0.18,0,3.4,mat='trim')
    s.box(-3.8,4.1,-6.85,-2.35,0,4.6,mat='trim')
    s.roof_gable(-3.8,4.1,-6.85,-2.35,4.6,7.3,axis='u',gable='trim')
    s.box(-1.6,1.9,-6.95,-6.78,0.2,3.7,mat='accent')
    for i in range(4):
        s.box(-1.6+i*0.85,-1.32+i*0.85,-7.02,-6.9,0.45+i*0.8,0.72+i*0.8,mat='trim')
    s.box(-0.55,0.85,-5.35,-3.95,7.05,8.35,mat='trim')
    for t in (0.25,0.5,0.75):
        s.win(((-0.55,-5.38),(0.85,-5.38)),t,0.34,7.3,8.1,'arch')
    s.pyramid(0.15,-4.65,1.05,1.05,8.35,9.45,mat='roof')
    s.win(((-15.4,-6.72),(4.1,-6.72)),0.29,1.15,0.2,2.7,'door')
    s.band(4.1,13.6,-2.5,6.9,0,1.05,mat='accent',off=0.12)
    for t in (0.3,0.7):
        s.win(((4.1,-2.52),(13.6,-2.52)),t,1.2,0.85,3.35,'door')
        u=4.1+9.5*t
        s.roof_gable(u-1.15,u+1.15,-3.85,-2.5,3.55,4.55,axis='v',gable='trim',over=0.1)
        for du in (-0.95,0.95): s.column(u+du,-3.65,0.85,3.55,r=0.11)
        s.steps(((u-1.1,-4.0),(u+1.1,-4.0)),0.5,w=1.9,top=0.85,n=4)
    s.box(3.9,4.3,-6.7,6.9,0,0.0+3.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.8m duplex; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
