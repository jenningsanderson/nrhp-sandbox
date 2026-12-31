#!/usr/bin/env python3
"""House at 215 School Street (05001423), Shoreham, Addison County, VT.
Evidence: c.1795 Federal house: timber 1.5-story 5x2-bay eaves-front main block, historic 1-story 2x1-bay wing from south gable, irregular five-bay facade, door in second bay (Sec.7).
Evidence: White wood shingles, standing-seam metal roof, dry-laid fieldstone foundation, off-centre corbelled brick chimney, 2/2 sash, 9/6 and 12/12 gable sash.
Evidence: Wing entry door + double-leaf wagon door front, fixed four-light gable window.
Match: assumptive-reassigned: NRHP point 253m north (point error); chosen fb8fffb3 long house+wing plan south on School St, size/shape converge. Chosen fb8fffb3-7e72-44a0-85ab-7801944cf7e2 score 0.0 dist 253.3m.
Footprint problem: weak match: identity assumptive, flagged for judge; footprint merges main block and wing
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -84.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="05001423"; NAME='House at 215 School Street'; GERS="fb8fffb3-7e72-44a0-85ab-7801944cf7e2"
ANG=-84.2; EAVE=3.9; TOTAL=6.4
WALL=[0.97, 0.97, 0.95]; ROOF=[0.62, 0.64, 0.65]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.31513337222222, 43.89027853333333)
FOOTPRINTS=[
 {'gersId': 'fb8fffb3-7e72-44a0-85ab-7801944cf7e2', 'version': 1, 'outline': [[-73.3151504, 43.8901559], [-73.3150934, 43.8901609], [-73.3151034, 43.8902329], [-73.3150634, 43.8902369], [-73.3150722, 43.8902956], [-73.3150806, 43.8903525], [-73.3150822, 43.890363], [-73.3150824, 43.8903649], [-73.3151563, 43.8903588], [-73.3151804, 43.8903569], [-73.3151795, 43.8903504], [-73.3151786, 43.8903445], [-73.3151721, 43.8903013], [-73.3151701, 43.8902878], [-73.3151649, 43.8902528], [-73.3151619, 43.8902327], [-73.3151552, 43.8901881], [-73.3151537, 43.8901777], [-73.3151504, 43.8901559]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000009054956c2b5452c0b56be7a0f0f14540de0b827d2a5452c0c6d6d8caf0f14540f07673a72a5452c060a9d326f3f14540a9caadff295452c0a1986148f3f145403eb896242a5452c0e8e2ca34f5f14540a926d2472a5452c0b7b41a12f7f145405023884e2a5452c0c3482f6af7f14540e4e25e4f2a5452c0cf801f7af7f14540376854852b5452c058daf346f7f14540c69569ea2b5452c04ca20337f7f14540a837a3e62b5452c082fd7c00f7f145408ad9dce22b5452c034d6fecef6f14540258799c72b5452c00b8b9b64f5f14540550b36bf2b5452c08f835cf3f4f14540379666a92b5452c01296c2cdf3f145407f5cd19c2b5452c0362a2625f3f14540854ab7802b5452c0ea6404aff1f14540a8ad6c7a2b5452c07390c657f1f145409054956c2b5452c0b56be7a0f0f14540",-73.31513337222222,43.89027853333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-9.1,5.3,-2.9,5.1,0,3.9)
    s.roof_gable(-9.1,5.3,-2.9,5.1,3.9,6.4,axis='u')
    s.walls(5.3,13.4,-2.7,1.9,0,3.0)
    s.roof_gable(5.3,13.4,-2.7,1.9,3.0,4.7,axis='u')
    # identity/openings
    W(((-9.1,-2.9),(5.3,-2.9)),[0.08, 0.52, 0.72, 0.92],1.15,0.95,2.95,'rect')
    W(((5.3,5.1),(-9.1,5.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.0,2.9,'rect')
    W(((-9.1,5.1),(-9.1,-2.9)),[0.25, 0.75],1.22,1.0,2.9,'rect')
    W(((5.3,-2.9),(5.3,5.1)),[0.25, 0.75],1.22,1.0,2.9,'rect')
    W(((5.3,-2.7),(13.4,-2.7)),[0.25, 0.75],1.22,0.9,2.5,'rect')
    W(((13.4,1.9),(5.3,1.9)),[0.25, 0.75],1.22,0.9,2.5,'rect')
    W(((5.3,1.9),(5.3,-2.7)),[0.5],1.22,0.9,2.5,'rect')
    W(((13.4,-2.7),(13.4,1.9)),[0.5],1.22,0.9,2.5,'rect')
    s.win(((-9.1,-2.9),(5.3,-2.9)),0.3,1.35,0.2,2.9,'door')
    s.win(((-9.1,-2.9),(-9.1,5.1)),0.5,0.95,4.6,5.7); s.win(((5.3,-2.9),(5.3,5.1)),0.5,0.95,4.6,5.7)
    s.win(((5.3,-2.7),(13.4,-2.7)),0.30,1.15,0.15,2.5,'door'); s.win(((5.3,-2.7),(13.4,-2.7)),0.74,2.7,0.15,2.65,'door')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.chimney(-1.0,1.1,5.4,7.3,w=0.65,mat='wall'); s.band(-9.1,5.3,-2.9,5.1,0,0.5,mat='trim',off=0.06)
    s.box(-1.45,-0.55,0.65,1.55,6.95,7.3,mat='trim'); s.band(5.3,13.4,-2.7,1.9,0,0.5,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m/ridge 6.4m from 1.5 stories; Overture height 7.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
