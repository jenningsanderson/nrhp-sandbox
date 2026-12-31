#!/usr/bin/env python3
"""Gray, Joseph H., House (457 Court St., Reno).
Evidence: c.1911 two-story wood-frame Colonial Revival/Queen Anne massing, raised rubble foundation, asphalt shingle gable+hip roof extended eaves exposed rafters, first-story open shed porch paired Tuscan columns shallow balustrade, weatherboarding cornerboards, 2/2 sash, projecting pedimented entrance porch paired Tuscan columns (Section 7; photo south elevation).
MATCH: REASSIGNED merged: top 'Promenade On the River' 2861 m2 rejected as apartment complex; chosen 761 m2 candidate (score 34.7, 5.3 m) merged row, model house at south end, footprintProblem merged-footprint, anchor unverified.
Frame u at 14 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="87001472"; NAME="Gray, Joseph H., House"; GERS="3d400773-1b14-4431-92d3-8f4c34eecab5"
ANG=14; EAVE=6.6; TOTAL=9.2
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-119.81874284166668, 39.523040775)
FOOTPRINTS=[
 {'gersId': '3d400773-1b14-4431-92d3-8f4c34eecab5', 'version': 3, 'outline': [[-119.8188063, 39.5231391], [-119.8189179, 39.5231145], [-119.8187933, 39.5227786], [-119.818602, 39.5228208], [-119.8186606, 39.5229788], [-119.8186853, 39.5229734], [-119.8187059, 39.5230289], [-119.8187381, 39.5230218], [-119.8187506, 39.5230555], [-119.8186697, 39.5230734], [-119.8187403, 39.5232637], [-119.8188441, 39.5232408], [-119.8188063, 39.5231391]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000090108a5267f45dc023e1d638f6c24340faa69f2669f45dc01dc87a6af5c24340c56b031c67f45dc03b06bf68eac243402c9ca4f963f45dc093d5becaebc2434085e16def64f45dc02b4025f8f0c24340d24d075765f45dc0c6d6d8caf0c24340b4626ead65f45dc0722e6a9cf2c243404fdf7c3466f45dc02b0cdb60f2c2434025a5ea6866f45dc0183f8d7bf3c2434079ee981565f45dc02a34b511f4c24340b41ab73d66f45dc08c570f4efac24340728115f167f45dc069f7f58df9c2434090108a5267f45dc023e1d638f6c24340",-119.81874284166668,39.523040775)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-8.14,2.49,-15.02,-2.98,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-7.98,2.34,-14.88,-3.12,0.45,6.6)  # main block rooted in footprint
    s.roof_gable(-7.98,2.34,-14.88,-3.12,6.6,9.2,axis='u',over=0.4)
    W((-7.98,-14.88),(2.34,-14.88),[0.12, 0.373, 0.627, 0.88],0.99,0.90,2.97,'rect')  # front floor 1
    W((2.34,-3.12),(-7.98,-3.12),[0.12, 0.5, 0.88],0.95,0.90,2.97,'rect')  # rear floor 1 (documented rhythm)
    W((2.34,-14.88),(2.34,-3.12),[0.12, 0.5, 0.88],0.95,0.90,2.97,'rect')  # side E floor 1
    W((-7.98,-3.12),(-7.98,-14.88),[0.12, 0.5, 0.88],0.95,0.90,2.97,'rect')  # side W floor 1
    W((-7.98,-14.88),(2.34,-14.88),[0.12, 0.373, 0.627, 0.88],0.99,4.39,6.05,'rect')  # front floor 2
    W((2.34,-3.12),(-7.98,-3.12),[0.12, 0.5, 0.88],0.95,4.39,6.05,'rect')  # rear floor 2 (documented rhythm)
    W((2.34,-14.88),(2.34,-3.12),[0.12, 0.5, 0.88],0.95,4.39,6.05,'rect')  # side E floor 2
    W((-7.98,-3.12),(-7.98,-14.88),[0.12, 0.5, 0.88],0.95,4.39,6.05,'rect')  # side W floor 2
    W((-7.98,-14.88),(2.34,-14.88),[0.5],1.12,0.45,3.10,'door')  # main entrance front centre
    s.column(-5.66,-16.09,0.45,3.1,r=0.18)  # porch column
    s.column(-2.82,-16.09,0.45,3.1,r=0.18)  # porch column
    s.column(0.01,-16.09,0.45,3.1,r=0.18)  # porch column
    s.roof_shed_v(-5.66,0.01,-16.09,-14.88,3.25,3.75,over=0.25)  # porch shed roof
    s.rail(((-5.66,-16.09),(0.01,-16.09)),0.55,1.35,n=6)
    s.column(-4.80,-16.31,0.45,6.10,r=0.31)  # portico column 1/2
    s.column(-0.84,-16.31,0.45,6.10,r=0.31)  # portico column 2/2
    s.roof_gable(-5.05,-0.59,-16.47,-14.77,6.10,7.50,axis='v',over=0.25)  # portico pediment
    s.steps(((-7.98,-16.31),(2.34,-16.31)),0.5,w=3.72,top=0.45,n=4)
    s.chimney(1.97,-9.00,6.20,9.90,w=0.85)  # chimney
    s.band(-7.98,2.34,-14.88,-3.12,6.18,6.52,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-7.98,2.34,-14.88,-3.12,3.36,3.54,mat='trim',off=0.055)  # stringcourse floor 2
    s.brackets(((-7.98,-14.88),(2.34,-14.88)),6.55,n=7)  # eave brackets/dentils front
    # stage-5: raised rubble foundation, cornerboards, cross-gable over entrance porch
    s.box(-8.15,2.51,-15.05,-2.95,0.00,0.85,mat='accent')  # raised rubble foundation
    s.roof_gable(-6.50,0.80,-14.88,-8.00,6.60,8.60,axis='v',over=0.35)  # front cross-gable (gable+hip)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6 m, total 9.2 m from Section 7 story count/dimensions + photo proportion; Overture height 6.707992076873779 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
