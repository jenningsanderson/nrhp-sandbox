#!/usr/bin/env python3
"""Washoe County Courthouse (117 S. Virginia St., Reno).
Evidence: 1909-11 two-story stone Classical Revival/Beaux Arts courthouse, five-bay east facade pilasters, granite foundation/full basement, central Corinthian portico paired end + two central columns, 11 granite steps, terra-cotta entablature, ribbed copper dome four pedimented windows; 1946/49 wings + 1963 modern addition (Section 7; photo south/east elevations). Model historic block within merged complex footprint.
MATCH: REASSIGNED: tranche point/candidate 554 m2 is ~500 m east of 117 S Virginia (wrong building); chosen Overture named 'Washoe County Courthouse' merged complex footprint at true site, model historic portion, footprintProblem merged-footprint, anchor unverified.
Frame u at -47 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="86002254"; NAME="Washoe County Courthouse"; GERS="2a35086a-aeb1-4c12-ab14-f36ea6e636f2"
ANG=-47; EAVE=9.0; TOTAL=15.5
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.36, 0.52, 0.46, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="ashlar"
ANCHOR=(-119.8138814, 39.52391170869565)
FOOTPRINTS=[
 {'gersId': '2a35086a-aeb1-4c12-ab14-f36ea6e636f2', 'version': 3, 'outline': [[-119.8141885, 39.5235712], [-119.8140938, 39.5233178], [-119.813312, 39.5234874], [-119.8134086, 39.5237459], [-119.8135655, 39.523711], [-119.8135716, 39.5237274], [-119.8135443, 39.5237335], [-119.8135505, 39.5237502], [-119.8135368, 39.5237532], [-119.8135566, 39.5238061], [-119.8135703, 39.523803], [-119.813577, 39.523821], [-119.813615, 39.5238125], [-119.8136245, 39.523838], [-119.8137833, 39.5238027], [-119.8138034, 39.5238567], [-119.8136302, 39.5238952], [-119.8136505, 39.5239493], [-119.8135038, 39.523982], [-119.8136295, 39.5243185], [-119.8136853, 39.5243061], [-119.8136818, 39.5242966], [-119.8137973, 39.5242709], [-119.8137926, 39.5242583], [-119.8139303, 39.5242277], [-119.813925, 39.5242134], [-119.8140578, 39.5241839], [-119.8140514, 39.5241669], [-119.8141818, 39.5241379], [-119.8141774, 39.5241261], [-119.8142927, 39.5241005], [-119.8142942, 39.5241048], [-119.8143211, 39.5240988], [-119.8143139, 39.5240794], [-119.8143543, 39.5240704], [-119.8143448, 39.524045], [-119.8143639, 39.5240407], [-119.8142764, 39.5238063], [-119.814248, 39.5238126], [-119.8142064, 39.5237014], [-119.8140265, 39.5237414], [-119.81401, 39.5236973], [-119.8138403, 39.523735], [-119.813831, 39.52371], [-119.8139225, 39.5236897], [-119.813902, 39.5236349], [-119.8141885, 39.5235712]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002f000000e01115aa1bf45dc051908e6104c3434016b8e11c1af45dc01435e213fcc24340705cc64d0df45dc01d6f97a201c3434040d2f1e20ef45dc001f50b1b0ac34340d9e9077511f45dc019c748f608c3434015bd9d8e11f45dc07282db7f09c3434039961c1c11f45dc0e92807b309c343403fc91d3611f45dc001231e3f0ac34340eb85a7fc10f45dc0729648580ac343407a9cb34f11f45dc000790a140cc34340cddf298911f45dc0fa4509fa0bc34340c7f143a511f45dc0a0fa07910cc343403e22a64412f45dc0355eba490cc343405cae7e6c12f45dc07633a31f0dc34340fbe18c0615f45dc03b0785f70bc34340e917db5a15f45dc02f2581bc0dc343406e02678412f45dc0044477ff0ec34340f0f78bd912f45dc08c214ac510c34340fe0a3e7210f45dc0a9d898d711c34340e563778112f45dc009185dde1cc343401a2f826b13f45dc0f14b58761cc343406d16d45c13f45dc0b633a7261cc34340ae44454115f45dc04bdf104f1bc3434084ae8e2d15f45dc00a945ee51ac343404dee1c6f17f45dc02294ade419c343406519e25817f45dc0ff8fb86c19c343407003e38519f45dc07ccb417518c34340d5100b6b19f45dc0a692a6e617c34340e6fffa8d1bf45dc00c8c61f316c343401c89867b1bf45dc0713d659016c34340c7f7205f1df45dc09ca8a5b915c34340a4946b651df45dc09cd6b7dd15c34340563c3fd61df45dc0b9ef62ab15c34340684b0cb81df45dc0efc0a50815c34340d9767f611ef45dc09c6626bd14c34340bbeaa6391ef45dc0f05014e813c34340c162c3891ef45dc0f02202c413c34340e5f9c21a1df45dc029f8b7150cc3434057b5a4a31cf45dc0ca1d914a0cc34340690c29f51bf45dc049efc0a508c34340f3e49a0219f45dc0d7474cf509c343407c2766bd18f45dc073405c8308c34340ad2aa0f515f45dc0a2629cbf09c34340245e9ece15f45dc0494be5ed08c34340a1be654e17f45dc043609b4308c3434089096af816f45dc0a945e97706c34340e01115aa1bf45dc051908e6104c34340",-119.8138814,39.52391170869565)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(0.72,26.06,-15.81,4.18,0,0.45,mat='trim')  # foundation/plinth
    s.walls(0.86,25.92,-15.70,4.07,0.45,9.0)  # main block rooted in footprint
    s.box(0.76,26.02,-15.78,4.15,9.0,9.85,mat='trim')  # parapet/flat roof cap
    W((0.86,-15.70),(25.92,-15.70),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,0.90,3.96,'rect')  # front floor 1
    W((25.92,4.07),(0.86,4.07),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.96,'rect')  # rear floor 1 (documented rhythm)
    W((25.92,-15.70),(25.92,4.07),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.96,'rect')  # side E floor 1
    W((0.86,4.07),(0.86,-15.70),[0.12, 0.373, 0.627, 0.88],0.95,0.90,3.96,'rect')  # side W floor 1
    W((0.86,-15.70),(25.92,-15.70),[0.12, 0.31, 0.5, 0.69, 0.88],0.95,5.92,8.23,'rect')  # front floor 2
    W((25.92,4.07),(0.86,4.07),[0.12, 0.373, 0.627, 0.88],0.95,5.92,8.23,'rect')  # rear floor 2 (documented rhythm)
    W((25.92,-15.70),(25.92,4.07),[0.12, 0.373, 0.627, 0.88],0.95,5.92,8.23,'rect')  # side E floor 2
    W((0.86,4.07),(0.86,-15.70),[0.12, 0.373, 0.627, 0.88],0.95,5.92,8.23,'rect')  # side W floor 2
    W((0.86,-15.70),(25.92,-15.70),[0.5],0.99,0.45,3.10,'door')  # main entrance front centre
    s.column(8.11,-16.87,0.45,8.50,r=0.31)  # portico column 1/6
    s.column(10.22,-16.87,0.45,8.50,r=0.31)  # portico column 2/6
    s.column(12.33,-16.87,0.45,8.50,r=0.31)  # portico column 3/6
    s.column(14.45,-16.87,0.45,8.50,r=0.31)  # portico column 4/6
    s.column(16.56,-16.87,0.45,8.50,r=0.31)  # portico column 5/6
    s.column(18.67,-16.87,0.45,8.50,r=0.31)  # portico column 6/6
    s.roof_gable(7.89,18.89,-17.00,-15.61,8.50,9.90,axis='v',over=0.25)  # portico pediment
    s.steps(((0.86,-16.87),(25.92,-16.87)),0.5,w=3.30,top=0.45,n=4)
    s.cyl(13.39,-5.81,3.20,9.60,11.20,mat='trim',seg=16)  # dome drum
    s.cone(13.39,-5.81,3.55,11.20,15.50,seg=16)  # ribbed copper dome (conical approx)
    s.steps(((0.86,-15.70),(25.92,-15.70)),0.5,w=1.65,top=0.45,n=4)
    s.band(0.86,25.92,-15.70,4.07,8.58,8.92,mat='trim',off=0.07)  # cornice/frieze band
    s.band(0.86,25.92,-15.70,4.07,4.57,4.75,mat='trim',off=0.055)  # stringcourse floor 2
    s.box(0.70,1.01,-15.82,-15.57,0.45,9.00,mat='trim')  # corner quoin/pilaster
    s.box(25.77,26.08,-15.82,-15.57,0.45,9.00,mat='trim')  # corner quoin/pilaster
    s.box(0.70,1.01,3.95,4.20,0.45,9.00,mat='trim')  # corner quoin/pilaster
    s.box(25.77,26.08,3.95,4.20,0.45,9.00,mat='trim')  # corner quoin/pilaster
    s.band(0.86,25.92,-15.70,4.07,0.95,1.18,mat='trim',off=0.06)  # sill/string band
    s.brackets(((0.86,-15.70),(25.92,-15.70)),8.95,n=20)  # eave brackets/dentils front
    # stage-5: pilasters between five bays, pedimented end-bay windows
    for _u in (3.50,8.00,18.80,23.30):
        s.box(_u-0.28,_u+0.28,-15.92,-15.58,0.45,9.00,mat='trim')  # facade pilaster
    W((0.86,-15.78),(25.92,-15.78),[0.08,0.92],1.50,0.90,4.20,'arch')  # pedimented end bays
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0 m, total 15.5 m from Section 7 story count/dimensions + photo proportion; Overture height 11.282668113708496 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
