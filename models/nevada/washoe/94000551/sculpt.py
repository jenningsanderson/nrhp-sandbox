#!/usr/bin/env python3
"""Cal-Vada Lodge Hotel (Jct. of Stateline Rd. and NV 28, Crystal Bay).
Evidence: 1935 two-and-half-story Bungalow lodge hotel ~35x45 ft projections all sides, log skirting foundation, wide clapboard first floor staggered wood shingles above, multi-light/1 double-hung, clipped gable roofs wood shingles exposed rafters/brackets knee braces, shed porch roofs, central two-story projection each elevation, front open porch/balconies (Section 7; photo front/side).
MATCH: ACCEPT top: score 90, point-in, 295 m2 'Crystal Bay Casino Border House' vs documented ~146 m2 + projections; merged/addition footprint, model lodge portion, anchor unverified.
Frame u at 119 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="94000551"; NAME="Cal-Vada Lodge Hotel"; GERS="cdd45a09-03fa-45e6-8225-e500c3c0a550"
ANG=119; EAVE=6.8; TOTAL=10.4
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.42, 0.32, 0.24, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="clapboard"
ANCHOR=(-120.00529395000001, 39.2272196)
FOOTPRINTS=[
 {'gersId': 'cdd45a09-03fa-45e6-8225-e500c3c0a550', 'version': 2, 'outline': [[-120.0053063, 39.2272736], [-120.0052633, 39.2273546], [-120.0053296, 39.2273759], [-120.0053614, 39.2273158], [-120.005393, 39.2273259], [-120.0054582, 39.227203], [-120.0053933, 39.2271822], [-120.0053974, 39.2271745], [-120.0053513, 39.2271596], [-120.0053388, 39.2271831], [-120.0052705, 39.2271612], [-120.0052664, 39.2271689], [-120.0052391, 39.2271601], [-120.0052339, 39.2271699], [-120.0052169, 39.2271644], [-120.0052127, 39.2271723], [-120.0052029, 39.2271691], [-120.005183, 39.2272067], [-120.0052367, 39.2272239], [-120.0052243, 39.2272473], [-120.0053063, 39.2272736]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000009e3d3cf056005ec0419f234d179d43409e57e13b56005ec02ecc9df4199d4340d96cf65157005ec004334ba71a9d43404a6a57d757005ec09a6e23af189d434026a8e15b58005ec05204dd03199d4340af9f596d59005ec0cc46e7fc149d434085c7235d58005ec0de9d6b4e149d4340f11e566e58005ec019fed30d149d43406e9ffaac57005ec0797cd690139d434098d98c7857005ec0195af855149d43408c48145a56005ec0c675429e139d434021f1e14856005ec08b15dade139d434045ca60d655005ec0613a0895139d4340275591c055005ec05b913de7139d4340bcb8437955005ec061681ab9139d43408701a66755005ec04f875ffb139d43400a568b3e55005ec0b49487e0139d4340b1df13eb54005ec04ff7f01b159d43404bcf4fcc55005ec04eaf39ac159d43403f694d9855005ec05acd8470169d43409e3d3cf056005ec0419f234d179d4340",-120.00529395000001,39.2272196)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-1.47,9.38,-5.08,8.81,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-1.32,9.24,-4.87,8.60,0.45,6.8)  # main block rooted in footprint
    s.roof_gable(-1.32,9.24,-4.87,8.60,6.8,10.4,axis='v',over=0.4)
    W((-1.32,-4.87),(9.24,-4.87),[0.12, 0.5, 0.88],0.95,0.90,3.05,'rect')  # front floor 1
    W((9.24,8.60),(-1.32,8.60),[0.12, 0.5, 0.88],0.95,0.90,3.05,'rect')  # rear floor 1 (documented rhythm)
    W((9.24,-4.87),(9.24,8.60),[0.12, 0.5, 0.88],1.15,0.90,3.05,'rect')  # side E floor 1
    W((-1.32,8.60),(-1.32,-4.87),[0.12, 0.5, 0.88],1.15,0.90,3.05,'rect')  # side W floor 1
    W((-1.32,-4.87),(9.24,-4.87),[0.12, 0.5, 0.88],0.95,4.51,6.23,'rect')  # front floor 2
    W((9.24,8.60),(-1.32,8.60),[0.12, 0.5, 0.88],0.95,4.51,6.23,'rect')  # rear floor 2 (documented rhythm)
    W((9.24,-4.87),(9.24,8.60),[0.12, 0.5, 0.88],1.15,4.51,6.23,'rect')  # side E floor 2
    W((-1.32,8.60),(-1.32,-4.87),[0.12, 0.5, 0.88],1.15,4.51,6.23,'rect')  # side W floor 2
    W((-1.32,-4.87),(9.24,-4.87),[0.5],1.04,0.45,3.10,'door')  # main entrance front centre
    s.column(1.05,-6.67,0.45,3.1,r=0.18)  # porch column
    s.column(2.99,-6.67,0.45,3.1,r=0.18)  # porch column
    s.column(4.93,-6.67,0.45,3.1,r=0.18)  # porch column
    s.column(6.86,-6.67,0.45,3.1,r=0.18)  # porch column
    s.roof_shed_v(1.05,6.86,-6.67,-4.87,3.25,3.75,over=0.25)  # porch shed roof
    s.rail(((1.05,-6.67),(6.86,-6.67)),0.55,1.35,n=8)
    s.box(1.84,6.07,-5.98,-4.87,3.35,3.55,mat='trim')  # second-floor balcony slab
    s.rail(((1.84,-5.98),(6.07,-5.98)),3.55,4.35,n=9)
    s.dormer(2.69,-4.30,'S',6.10,w=1.15,h=1.35,depth=1.23)  # front dormer 1
    s.dormer(5.22,-4.30,'S',6.10,w=1.15,h=1.35,depth=1.23)  # front dormer 2
    s.chimney(8.89,1.87,6.40,11.10,w=0.85)  # chimney
    s.band(-1.32,9.24,-4.87,8.60,6.38,6.72,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-1.32,9.24,-4.87,8.60,3.46,3.65,mat='trim',off=0.055)  # stringcourse floor 2
    s.brackets(((-1.32,-4.87),(9.24,-4.87)),6.75,n=8)  # eave brackets/dentils front
    # stage-5: log skirting, central projection, clipped-gable dormer
    s.band(-1.32,9.24,-4.87,8.60,0.45,1.15,mat='accent',off=0.06)  # log skirting foundation
    s.walls(2.20,5.80,-5.90,-4.87,0.45,6.80)  # central two-story front projection
    s.dormer(4.00,-4.20,'S',6.30,w=1.50,h=1.50,depth=1.60)  # clipped-gable front dormer
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8 m, total 10.4 m from Section 7 story count/dimensions + photo proportion; Overture height 6.529601097106934 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
