#!/usr/bin/env python3
"""Immaculate Conception Church (590 Pyramid Way, Sparks).
Evidence: 1932 one-and-half-story Mediterranean Revival brick church, cruciform plan, common-bond red brick, medium-pitch red-tile gabled roof, five stepped semicircular arched facade windows columns cubiform capitals, cross at gable peak, 1970 one-story vestibule/porch + north shed wing arched openings, side pilasters five paired arched stained-glass sets (Section 7; photo front/side).
MATCH: ACCEPT top by distance: 18.2 m, 251 m2 cruciform-scale footprint.
Frame u at 82 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="92001700"; NAME="Immaculate Conception Church"; GERS="6b396728-ccbe-4884-972a-b26d39ee28d3"
ANG=82; EAVE=5.6; TOTAL=8.6
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-119.75259559999999, 39.53825761)
FOOTPRINTS=[
 {'gersId': '6b396728-ccbe-4884-972a-b26d39ee28d3', 'version': 3, 'outline': [[-119.7526137, 39.5382995], [-119.7526142, 39.5383293], [-119.7527294, 39.538328], [-119.7527275, 39.5382245], [-119.7526624, 39.5382252], [-119.7526621, 39.5382095], [-119.7525217, 39.538211], [-119.752522, 39.5382236], [-119.7524508, 39.5382243], [-119.7524522, 39.5383012], [-119.7526137, 39.5382995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006101a7d22af05dc001fa7dffe6c4434055e0bfd42af05dc042fd78f9e7c4434037efeeb72cf05dc0b34291eee7c4434031d3f6af2cf05dc0f6b3588ae4c44340733bea9e2bf05dc008f13790e4c44340131ca89d2bf05dc0c172840ce4c44340f1c1c65029f05dc079ac1919e4c4434050e1085229f05dc0bbf7cb82e4c443405776662728f05dc0cd34ab88e4c4434068b3452d28f05dc0e3b2c00de7c443406101a7d22af05dc001fa7dffe6c44340",-119.75259559999999,39.53825761)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-4.70,6.26,-9.64,9.28,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-4.49,6.05,-9.45,9.09,0.45,5.6)  # main block rooted in footprint
    s.roof_gable(-4.49,6.05,-9.45,9.09,5.6,8.2,axis='v',over=0.4)
    W((-4.49,-9.45),(6.05,-9.45),[0.5],1.31,1.89,4.67,'arch')  # front floor 1
    W((6.05,9.09),(-4.49,9.09),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,1.89,4.67,'arch')  # rear floor 1 (documented rhythm)
    W((6.05,-9.45),(6.05,9.09),[0.12, 0.31, 0.5, 0.69, 0.88],1.09,1.89,4.67,'arch')  # side E floor 1
    W((-4.49,9.09),(-4.49,-9.45),[0.12, 0.31, 0.5, 0.69, 0.88],1.09,1.89,4.67,'arch')  # side W floor 1
    W((-4.49,-9.45),(6.05,-9.45),[0.5],0.98,0.45,3.10,'door')  # main entrance front centre
    s.box(0.71,0.85,-9.52,-9.38,8.00,9.50,mat='trim')  # gable cross vertical
    s.box(0.41,1.15,-9.52,-9.38,8.85,9.03,mat='trim')  # cross arm
    s.column(-2.12,-11.16,0.45,3.1,r=0.18)  # porch column
    s.column(0.78,-11.16,0.45,3.1,r=0.18)  # porch column
    s.column(3.68,-11.16,0.45,3.1,r=0.18)  # porch column
    s.roof_shed_v(-2.12,3.68,-11.16,-9.45,3.25,3.75,over=0.25)  # porch shed roof
    s.rail(((-2.12,-11.16),(3.68,-11.16)),0.55,1.35,n=6)
    s.steps(((-4.49,-9.45),(6.05,-9.45)),0.5,w=2.46,top=0.45,n=4)
    s.band(-4.49,6.05,-9.45,9.09,5.18,5.52,mat='trim',off=0.07)  # cornice/frieze band
    s.box(-4.72,-4.26,-9.66,-9.23,0.45,5.60,mat='trim')  # corner quoin/pilaster
    s.box(5.82,6.28,-9.66,-9.23,0.45,5.60,mat='trim')  # corner quoin/pilaster
    s.box(-4.72,-4.26,8.87,9.30,0.45,5.60,mat='trim')  # corner quoin/pilaster
    s.box(5.82,6.28,8.87,9.30,0.45,5.60,mat='trim')  # corner quoin/pilaster
    s.brackets(((-4.49,-9.45),(6.05,-9.45)),5.55,n=5)  # eave brackets/dentils front
    # stage-5: five stepped arched facade windows, vestibule porch
    W((-4.49,-9.52),(6.05,-9.52),[0.30,0.40,0.50,0.60,0.70],0.70,3.70,5.25,'arch')  # stepped facade windows
    s.walls(-2.60,4.10,-11.30,-9.45,0.45,3.40)  # 1970 vestibule/porch
    s.roof_shed_v(-2.60,4.10,-11.30,-9.45,3.40,3.95,over=0.25)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6 m, total 8.6 m from Section 7 story count/dimensions + photo proportion; Overture height 3.9044225215911865 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
