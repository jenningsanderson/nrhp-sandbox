#!/usr/bin/env python3
"""Giraud, Joseph, House (442 Flint St., Reno).
Evidence: 1914 two-and-half-story rectangular English-bond red brick Colonial/Georgian Revival, stone foundation, shallow hipped roof molded boxed cornice/dentil/frieze, porches three sides: west main portico paired Tuscan columns flat roof, north porte-cochere square post+Tuscan columns (Section 7; photo southwest elevation).
MATCH: ACCEPT top: score 90, point-in, 404 m2 incl porches.
Frame u at 92 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="84002079"; NAME="Giraud, Joseph, House"; GERS="edd211ff-bf31-4b83-8c04-215442391c94"
ANG=92; EAVE=7.4; TOTAL=9.8
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-119.81454284166666, 39.520382325)
FOOTPRINTS=[
 {'gersId': 'edd211ff-bf31-4b83-8c04-215442391c94', 'version': 3, 'outline': [[-119.8143372, 39.5203941], [-119.814364, 39.5204707], [-119.8144885, 39.5204447], [-119.8144944, 39.5204623], [-119.8145762, 39.5204438], [-119.8145678, 39.5204255], [-119.8146058, 39.5204174], [-119.8146144, 39.5204457], [-119.8146752, 39.520433], [-119.8146644, 39.5204048], [-119.8146798, 39.5204015], [-119.8146757, 39.5203908], [-119.8146891, 39.5203871], [-119.8146766, 39.5203525], [-119.8146626, 39.5203555], [-119.8146333, 39.520277], [-119.8145634, 39.520293], [-119.8145622, 39.5202889], [-119.8144782, 39.5203072], [-119.8144797, 39.5203121], [-119.814416, 39.5203267], [-119.8144268, 39.5203666], [-119.8143469, 39.5203837], [-119.81435, 39.5203912], [-119.8143372, 39.5203941]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000a37ac6191ef45dc003441c469cc243408bc22e8a1ef45dc05b83adc89ec24340f59d5f9420f45dc032f092ee9dc243409cb11ead20f45dc085a636829ec2434066c6360422f45dc0f73306e79dc24340fb57fbe021f45dc09240834d9dc2434071885d8022f45dc07aa290099dc2434071b66fa422f45dc0036cf6f69dc243402f3773a323f45dc02c616d8c9dc24340cacd267623f45dc03957de9f9cc243408e6dbeb623f45dc009a52f849cc2434023168ca523f45dc0d4916d2a9cc24340173ac0dd23f45dc051e1630b9cc24340417452a923f45dc028f224e99ac243408f119a6e23f45dc099654f029bc24340e26eb5f322f45dc035eecd6f98c2434030e186ce21f45dc03bab05f698c24340b3637ec921f45dc064fca0d398c2434084132c6920f45dc0c9ef236d99c2434061b0766f20f45dc0469b3e9699c24340b45549641ff45dc028deb7109ac243401abf95911ff45dc022776c5f9bc2434056c675421ef45dc08c6fdeee9bc24340d95f764f1ef45dc02790c82d9cc24340a37ac6191ef45dc003441c469cc24340",-119.81454284166666,39.520382325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-9.51,7.37,-9.52,4.36,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-9.30,7.16,-9.40,4.24,0.45,7.4)  # main block rooted in footprint
    s.roof_hip(-9.30,7.16,-9.40,4.24,7.4,9.8,inset=3.60,over=0.45)
    W((-9.30,-9.40),(7.16,-9.40),[0.12, 0.373, 0.627, 0.88],1.36,0.90,3.30,'rect')  # front floor 1
    W((7.16,4.24),(-9.30,4.24),[0.12, 0.373, 0.627, 0.88],1.19,0.90,3.30,'rect')  # rear floor 1 (documented rhythm)
    W((7.16,-9.40),(7.16,4.24),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.30,'rect')  # side E floor 1
    W((-9.30,4.24),(-9.30,-9.40),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.30,'rect')  # side W floor 1
    W((-9.30,-9.40),(7.16,-9.40),[0.12, 0.373, 0.627, 0.88],1.36,4.90,6.77,'rect')  # front floor 2
    W((7.16,4.24),(-9.30,4.24),[0.12, 0.373, 0.627, 0.88],1.19,4.90,6.77,'rect')  # rear floor 2 (documented rhythm)
    W((7.16,-9.40),(7.16,4.24),[0.12, 0.373, 0.627, 0.88],0.95,4.90,6.77,'rect')  # side E floor 2
    W((-9.30,4.24),(-9.30,-9.40),[0.12, 0.373, 0.627, 0.88],0.95,4.90,6.77,'rect')  # side W floor 2
    W((-9.30,-9.40),(7.16,-9.40),[0.5],1.53,0.45,3.10,'door')  # main entrance front centre
    s.column(-5.59,-10.36,0.45,6.90,r=0.31)  # portico column 1/4
    s.column(-2.57,-10.36,0.45,6.90,r=0.31)  # portico column 2/4
    s.column(0.44,-10.36,0.45,6.90,r=0.31)  # portico column 3/4
    s.column(3.45,-10.36,0.45,6.90,r=0.31)  # portico column 4/4
    s.box(-5.93,3.79,-10.50,-9.30,6.65,6.95,mat='trim')  # portico flat roof/entablature
    s.steps(((-9.30,-10.36),(7.16,-10.36)),0.5,w=5.10,top=0.45,n=4)
    s.steps(((-9.30,-9.40),(7.16,-9.40)),0.5,w=2.55,top=0.45,n=4)
    s.band(-9.30,7.16,-9.40,4.24,6.98,7.32,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-9.30,7.16,-9.40,4.24,3.77,3.95,mat='trim',off=0.055)  # stringcourse floor 2
    s.box(-9.54,-9.06,-9.54,-9.27,0.45,7.40,mat='trim')  # corner quoin/pilaster
    s.box(6.92,7.40,-9.54,-9.27,0.45,7.40,mat='trim')  # corner quoin/pilaster
    s.box(-9.54,-9.06,4.11,4.38,0.45,7.40,mat='trim')  # corner quoin/pilaster
    s.box(6.92,7.40,4.11,4.38,0.45,7.40,mat='trim')  # corner quoin/pilaster
    s.band(-9.30,7.16,-9.40,4.24,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.brackets(((-9.30,-9.40),(7.16,-9.40)),7.35,n=8)  # eave brackets/dentils front
    # stage-5: paired end columns (six total, Section 7), dormers, chimney, east kitchen wing
    s.column(-6.30,-10.36,0.45,6.90,r=0.31)  # paired corner column
    s.column(4.16,-10.36,0.45,6.90,r=0.31)  # paired corner column
    s.dormer(-4.00,-8.60,'S',6.10,w=1.30,h=1.40,depth=1.60)  # south gable dormer
    s.dormer(2.00,-8.60,'S',6.10,w=1.30,h=1.40,depth=1.60)  # south dormer
    s.chimney(-6.50,-1.00,7.00,10.60,w=0.85)  # brick chimney (photo)
    s.walls(7.16,10.60,-6.00,2.00,0.45,6.20)  # two-story east kitchen wing
    s.roof_hip(7.16,10.60,-6.00,2.00,6.20,7.60,inset=1.60,over=0.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4 m, total 9.8 m from Section 7 story count/dimensions + photo proportion; Overture height 6.174272060394287 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
