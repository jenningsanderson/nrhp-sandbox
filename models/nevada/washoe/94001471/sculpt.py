#!/usr/bin/env python3
"""Brown, Peleg, Ranch (12945 Old Virginia Rd., Reno).
Evidence: 1864 two-and-half-story Greek Revival main ranch house, T-shaped originally 44 ft front x 30 ft deep + 20x20 ft rear ell, clapboard cornerboards wide sill, symmetrical facades 6/6 sash pedimented surrounds, central door sidelights/transom, second-story central door to one-story porch deck, side gable wood shingle boxed cornice pedimented gable ends, interior brick chimneys near gable ends; foreman house/granary/cold storage/play house separate, not modelled (Section 7; photo front).
MATCH: ACCEPT top: score 37.4, 2.6 m, 85 m2 fragmented footprint (adjacent 48/86 m2 pieces are ell/outbuildings); model main house extended to documented 44x30 ft, footprintProblem fragmented-footprint, anchor unverified.
Frame u at -85 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="94001471"; NAME="Brown, Peleg, Ranch"; GERS="a21810ec-fd44-45cf-bd54-d368c3d1d80e"
ANG=-85; EAVE=6.8; TOTAL=9.6
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.72, 0.7, 0.66, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="clapboard"
ANCHOR=(-119.75020697272727, 39.41196107272727)
FOOTPRINTS=[
 {'gersId': 'a21810ec-fd44-45cf-bd54-d368c3d1d80e', 'version': 1, 'outline': [[-119.7501752, 39.4119958], [-119.7501843, 39.4120169], [-119.7502616, 39.4119969], [-119.7502516, 39.4119739], [-119.7502573, 39.4119724], [-119.7502371, 39.4119253], [-119.7502319, 39.4119266], [-119.7502209, 39.411901], [-119.7501385, 39.4119223], [-119.7501477, 39.4119437], [-119.7501706, 39.411997], [-119.7501752, 39.4119958]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000004c91d7de02f05dc0708b4347bcb44340409e020503f05dc01c7343f8bcb4434075dc3a4904f05dc0d5c67d50bcb443406371491f04f05dc01da78d8fbbb4434075c5313704f05dc0656df882bbb44340bd2f78e203f05dc08ff2ddf7b9b443409fbaa8cc03f05dc01eadc502bab44340a591859e03f05dc04818062cb9b443401d3ee94402f05dc01e7fb3deb9b44340dbaa7f6b02f05dc089a53792bab44340ed5a8ccb02f05dc06a865451bcb443404c91d7de02f05dc0708b4347bcb44340",-119.75020697272727,39.41196107272727)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.66,7.19,-4.14,5.30,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-6.45,6.98,-3.94,5.10,0.45,6.8)  # main block rooted in footprint
    s.roof_gable(-6.45,6.98,-3.94,5.10,6.8,9.6,axis='u',over=0.4)
    W((-6.45,-3.94),(6.98,-3.94),[0.12, 0.373, 0.627, 0.88],1.38,0.90,3.05,'rect')  # front floor 1
    W((6.98,5.10),(-6.45,5.10),[0.12, 0.5, 0.88],1.20,0.90,3.05,'rect')  # rear floor 1 (documented rhythm)
    W((6.98,-3.94),(6.98,5.10),[0.12, 0.5, 0.88],1.12,0.90,3.05,'rect')  # side E floor 1
    W((-6.45,5.10),(-6.45,-3.94),[0.12, 0.5, 0.88],1.12,0.90,3.05,'rect')  # side W floor 1
    W((-6.45,-3.94),(6.98,-3.94),[0.12, 0.373, 0.627, 0.88],1.38,4.51,6.23,'rect')  # front floor 2
    W((6.98,5.10),(-6.45,5.10),[0.12, 0.5, 0.88],1.20,4.51,6.23,'rect')  # rear floor 2 (documented rhythm)
    W((6.98,-3.94),(6.98,5.10),[0.12, 0.5, 0.88],1.12,4.51,6.23,'rect')  # side E floor 2
    W((-6.45,5.10),(-6.45,-3.94),[0.12, 0.5, 0.88],1.12,4.51,6.23,'rect')  # side W floor 2
    W((-6.45,-3.94),(6.98,-3.94),[0.5],1.55,0.45,3.10,'door')  # main entrance front centre
    s.column(-3.43,-5.70,0.45,3.1,r=0.18)  # porch column
    s.column(0.27,-5.70,0.45,3.1,r=0.18)  # porch column
    s.column(3.96,-5.70,0.45,3.1,r=0.18)  # porch column
    s.roof_shed_v(-3.43,3.96,-5.70,-3.94,3.25,3.75,over=0.25)  # porch shed roof
    s.rail(((-3.43,-5.70),(3.96,-5.70)),0.55,1.35,n=6)
    s.box(-2.42,2.95,-5.02,-3.94,3.35,3.55,mat='trim')  # second-floor balcony slab
    s.rail(((-2.42,-5.02),(2.95,-5.02)),3.55,4.35,n=9)
    s.chimney(-3.76,0.58,6.40,10.30,w=0.85)  # chimney
    s.chimney(4.29,0.58,6.40,10.30,w=0.85)  # chimney
    s.steps(((-6.45,-3.94),(6.98,-3.94)),0.5,w=2.58,top=0.45,n=4)
    s.band(-6.45,6.98,-3.94,5.10,6.38,6.72,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-6.45,6.98,-3.94,5.10,3.46,3.65,mat='trim',off=0.055)  # stringcourse floor 2
    s.brackets(((-6.45,-3.94),(6.98,-3.94)),6.75,n=7)  # eave brackets/dentils front
    # stage-5: 20x20 ft rear ell, upper central door to porch deck
    s.walls(-2.80,3.30,5.10,11.20,0.45,4.60)  # rear ell
    s.roof_gable(-2.80,3.30,5.10,11.20,4.60,6.40,axis='v',over=0.35)
    W((-6.45,-4.01),(6.98,-4.01),[0.5],1.10,3.60,5.90,'door')  # second-story central door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8 m, total 9.6 m from Section 7 story count/dimensions + photo proportion; Overture height None (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
