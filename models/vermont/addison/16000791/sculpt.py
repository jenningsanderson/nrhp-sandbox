#!/usr/bin/env python3
"""Stone, Ruth, House (16000791), Goshen, Addison County, VT.
Evidence: Ruth Stone House Big House: main block north + wing south, both gable roofs N-S, main 1.5-story, wing 1-story with full-width front porch, white clapboard, rubble foundation (Sec.7).
Evidence: Galvanized standing-seam metal roof, two chimneys (brick + concrete-block exterior east), four gabled dormers on main block.
Evidence: Wing set back half depth, long narrow screened porch with exposed rafter tails; Little House/Chapel across road separate, not modelled. Photos PDF not digitized.
Match: confident (point-in-footprint, score 90). Chosen 87551bd0-d6e1-4f65-83ab-5cefa6e82655 score 90.0 dist 0.0m.
Footprint problem: complex property: Big House only; Little House/Chapel/gravesite not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -81.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="16000791"; NAME='Stone, Ruth, House'; GERS="87551bd0-d6e1-4f65-83ab-5cefa6e82655"
ANG=-81.5; EAVE=4.4; TOTAL=7.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.60, 0.62, 0.63]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-72.99894396666666, 43.85345206666667)
FOOTPRINTS=[
 {'gersId': '87551bd0-d6e1-4f65-83ab-5cefa6e82655', 'version': 1, 'outline': [[-72.9989743, 43.8533389], [-72.9988473, 43.8533529], [-72.9988893, 43.8535569], [-72.9989863, 43.8535469], [-72.9989683, 43.8534599], [-72.9989983, 43.8534569], [-72.9989743, 43.8533389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d902e731ef3f52c0caf385353aed4540aacc391ded3f52c02fb9f6aa3aed4540c2f462cded3f52c038633d5a41ed4540bbe93b64ef3f52c0148d5a0641ed4540688fbc18ef3f52c045798b2c3eed45409dd09096ef3f52c0d40561133eed4540d902e731ef3f52c0caf385353aed4540",-72.99894396666666,43.85345206666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-10.9,-1.1,-4.3,6.1,0,4.4)
    s.roof_gable(-10.9,-1.1,-4.3,6.1,4.4,7.2,axis='v')
    s.walls(-1.1,12.0,-1.8,6.1,0,3.4)
    s.roof_gable(-1.1,12.0,-1.8,6.1,3.4,5.8,axis='v')
    # identity/openings
    W(((-10.9,-4.3),(-1.1,-4.3)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((-1.1,6.1),(-10.9,6.1)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((-10.9,6.1),(-10.9,-4.3)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((-1.1,-4.3),(-1.1,6.1)),[0.167, 0.5, 0.833],1.22,1.0,2.9,'rect')
    W(((-1.1,-1.8),(12.0,-1.8)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((12.0,6.1),(-1.1,6.1)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((-1.1,6.1),(-1.1,-1.8)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((12.0,-1.8),(12.0,6.1)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    s.win(((-10.9,-4.3),(-1.1,-4.3)),0.5,1.35,0.2,2.9,'door')
    s.box(-1.2,12.1,-3.55,-1.7,2.75,3.12,mat='roof'); s.box(-1.2,12.1,-3.6,-3.35,2.45,2.8,mat='trim')
    for u in (-0.5,2.0,4.5,7.0,9.5,11.7): s.column(u,-3.3,0,2.75,r=0.14)
    for u in (-9.3,-7.0,-4.7,-2.4): s.dormer(u,-3.9,'S',4.7,w=1.35,h=1.5,depth=1.6)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(-6.0,1.0,6.2,8.1,w=0.65,mat='wall'); s.band(-10.9,-1.1,-4.3,6.1,0,0.55,mat='trim',off=0.07)
    s.rail(((-0.5,-3.3),(11.7,-3.3)),0.15,2.45,n=36)
    for u in range(0,13,2): s.box(u-0.07,u+0.07,-3.65,-3.1,2.45,2.62,mat='trim')
    s.box(12.0,12.55,1.6,2.4,0,6.2,mat='trim'); s.band(-1.1,12.0,-1.8,6.1,0,0.5,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.2m from 1.5 stories; Overture height 6.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
