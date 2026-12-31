#!/usr/bin/env python3
"""Smith, Simeon P., House (72000088), The Hill (154 High St.), Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed. 1810 double-pile Federal, central stair hall, two brick chimney stacks piercing ridge parallel to street, balanced facade pair of windows Federal caps first story either side of central doorway pilasters/triangular pediment, single attic gable window each end, later exterior entrance/stair northern end, originally clapboard covered asbestos (photo dark siding), 2-over-2 sash.
MATCH assumptive identity_held: generic NRHP point; REJECTED fbb0de7f 430m2 north across Deer and 1e08d645 89m2 office square (too small for double-pile). Chosen c78b8136 228m2 rectangle (county pool, Beck candidates) SE/east edge of Hill toward 154 High St, Overture height 8.36m matches gable total; footprint likely merged with adjoining Hill house, Smith modelled as west/main block with adjoining east massing, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 37.5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="72000088"; NAME="Smith, Simeon P., House"; GERS="c78b8136-24c0-4513-a2da-78d08763b48c"
ANG=37.5; EAVE=5.7; TOTAL=8.4
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-70.759904425,43.07831035)
FOOTPRINTS=[
 {'gersId': 'c78b8136-24c0-4513-a2da-78d08763b48c', 'version': 2, 'outline': [[-70.7600527, 43.0782912], [-70.7599784, 43.0782145], [-70.7597561, 43.0783295], [-70.7598305, 43.0784062], [-70.7600527, 43.0782912]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000236f14b4a4b051c045c82f72058a4540a66a717ca3b051c058c9c7ee028a4540f09b0cd89fb051c0f16778b3068a454037001b10a1b051c0de66e036098a4540236f14b4a4b051c045c82f72058a4540",-70.759904425,43.07831035)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: blank east adjoining block REMOVED - only the Smith house modeled;
    # east half of merged footprint deliberately unmodeled (adjoining Hill house, not this ref)
    s.walls(-11.0,0.2,-4.6,4.6,0,EAVE)
    s.roof_gable(-11.0,0.2,-4.6,4.6,EAVE,TOTAL,axis='u',over=0.35)
    F=((-11.0,-4.6),(0.2,-4.6)); Bk=((0.2,4.6),(-11.0,4.6)); Lf=((-11.0,4.6),(-11.0,-4.6)); Rt=((0.2,-4.6),(0.2,4.6))
    # asymmetric front per photo: window pair west of offset door, single window east
    for t in (0.14,0.32,0.86):
        s.win(F,t,0.95,1.0,3.0); s.win(F,t,0.95,3.8,5.4)
        u=-11.0+t*11.2; s.box(u-0.68,u+0.68,-4.86,-4.56,3.05,3.28,mat='trim')  # Federal first-story caps
    s.win(F,0.58,1.2,0.35,2.75,'door'); s.win(F,0.58,0.95,3.8,5.4)
    for t in (0.25,0.55,0.85):
        s.win(Bk,t,0.9,1.0,3.0); s.win(Bk,t,0.9,3.8,5.4)
    for t in (0.14,0.38,0.62,0.86):  # end wall four windows per story (text)
        s.win(Lf,t,0.8,1.0,3.0); s.win(Lf,t,0.8,3.8,5.4)
    s.win(Lf,0.5,0.65,6.4,7.5)  # attic gable window
    for t in (0.3,0.7): s.win(Rt,t,0.85,1.0,3.0); s.win(Rt,t,0.85,3.8,5.4)
    s.win(Rt,0.5,0.65,6.4,7.5)
    # later exterior stair + entrance at north end (stage-5)
    s.win(Bk,0.93,1.0,0.9,3.1,'door')
    for i in range(5): s.box(-11.7,-10.9,4.9+i*0.55,5.45+i*0.55,0.15*i,0.15*i+0.18,mat='trim')
    s.box(-11.7,-10.9,4.6,5.0,0.75,0.95,mat='trim')  # landing
    s.chimney(-8.2,0,7.4,9.4,w=1.05,mat='accent'); s.chimney(-2.6,0,7.4,9.4,w=1.05,mat='accent')
    s.band(-11.0,0.2,-4.6,4.6,0,0.5,mat='accent',off=0.05)
    s.band(-11.0,0.2,-4.6,4.6,5.4,5.7,mat='trim',off=0.09)
    # documented doorway: pilasters + triangular pediment over transom row (no invented portico columns)
    for u in (-5.35,-3.65): s.box(u-0.14,u+0.14,-4.78,-4.58,0.35,3.3,mat='trim')
    for du in (-0.38,0.0,0.38): s.win(F,0.58+du/11.2,0.3,2.82,3.18)
    s.box(-5.6,-3.4,-4.85,-4.58,3.22,3.42,mat='trim')
    s.pyramid(-4.5,-4.72,1.1,0.16,3.42,3.95,mat='trim')
    s.steps(F,0.58,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.7/total 8.4m from 2-story+attic gable photo proportion; Overture height 8.36m corroborates total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
