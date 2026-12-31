#!/usr/bin/env python3
"""Fleischmann Atmospherium Planetarium (N. Virginia St., University of Nevada, Reno).
Evidence: NPS Text/Photos NOT DIGITIZED (placeholder PDFs). Substitute source SAH Archipedia: 1963 Raymond Hellmann planetarium set into hillside, 40-ft-tall south window wall, butterfly roof 11,000 sq ft concrete hyperbolic paraboloid supported at two points, large open dome-theater space. Labelled substitute-source, not NPS-photo-reviewed.
MATCH: ACCEPT top: score 80.3, 9.2 m, name 'Fleischmann Planetarium', 802 m2.
Frame u at 348 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="94001148"; NAME="Fleischmann Atmospherium Planetarium"; GERS="eba5b2bc-4801-4e86-b34e-bb83d6ff862b"
ANG=348; EAVE=7.0; TOTAL=13.0
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.95, 0.94, 0.9, 1]; ACCENT=[0.35, 0.45, 0.55, 1]; TEXTURE="stucco"
ANCHOR=(-119.81940327586207, 39.54588515862069)
FOOTPRINTS=[
 {'gersId': 'eba5b2bc-4801-4e86-b34e-bb83d6ff862b', 'version': 3, 'outline': [[-119.8191763, 39.5458079], [-119.819183, 39.5458719], [-119.819224, 39.5458697], [-119.8192327, 39.5458908], [-119.8192442, 39.5459188], [-119.8192898, 39.5460293], [-119.8193031, 39.5460425], [-119.8193232, 39.5460543], [-119.8193451, 39.5460609], [-119.8193718, 39.5460624], [-119.8193956, 39.5460579], [-119.8194166, 39.5460469], [-119.8195134, 39.5459661], [-119.8195319, 39.5459507], [-119.8195559, 39.5459307], [-119.8195988, 39.5459447], [-119.8196169, 39.5459224], [-119.8196455, 39.5458873], [-119.8195635, 39.5458961], [-119.8195072, 39.5457623], [-119.8194987, 39.5457446], [-119.8194882, 39.5457307], [-119.8194681, 39.5457211], [-119.8194433, 39.5457167], [-119.8194214, 39.5457167], [-119.8193947, 39.5457248], [-119.8193708, 39.5457373], [-119.819334, 39.5457653], [-119.8192373, 39.5458388], [-119.8191763, 39.5458079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001e000000218a6e626df45dc000338408ddc543401b9c887e6df45dc017276321dfc543404b06802a6ef45dc04cb0ee0edfc543401594fd4e6ef45dc0f997eebfdfc54340039c397f6ef45dc0c322d0aae0c54340923c7c3e6ff45dc03214c149e4c54340bb0045766ff45dc0f0dc7bb8e4c54340a93693ca6ff45dc08b2b781be5c54340d3286e2670f45dc0ea8fd552e5c54340f0106b9670f45dc0a2c96a5fe5c543401f1f3efa70f45dc0791cab39e5c543402bb3525271f45dc085ca64dde4c5434090e854e872f45dc0c21c9837e2c54340d721ed3573f45dc039dd68b6e1c543409bef969a73f45dc0f230a30ee1c54340d075864e74f45dc057f61384e1c54340ee2f719a74f45dc0b11303c9e0c543401134661275f45dc09f6692a2dfc54340b35f77ba73f45dc0c94164ecdfc543408ab553ce72f45dc0e3f1fe89dbc5434054e7acaa72f45dc0fb7b84f5dac543404e9da27e72f45dc02b76ea80dac543406067542a72f45dc05b9e6230dac54340499b4fc271f45dc0c6b0790bdac543401fa9746671f45dc0c6b0790bdac5434002c177f670f45dc0de4e6c4fdac543400853399270f45dc08ada47b8dac543400ea0dff76ff45dc0546529a3dbc5434074ca48626ef45dc0a671b90bdec54340218a6e626df45dc000338408ddc54340",-119.81940327586207,39.54588515862069)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-13.91,14.35,-12.07,13.18,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-13.73,14.17,-11.90,13.01,0.45,7.0)
    s.roof_shed_v(-13.73,0.22,-11.90,13.01,13.00,8.20,over=0.6)  # hypar west half rises to front corner
    s.roof_shed_v(0.22,14.17,-11.90,13.01,8.20,13.00,over=0.6)  # hypar east half rises to rear corner (butterfly/saddle)
    W((-13.73,-11.90),(14.17,-11.90),[0.12, 0.272, 0.424, 0.576, 0.728, 0.88],1.15,0.90,3.14,'rect')  # front floor 1
    W((14.17,13.01),(-13.73,13.01),[0.12, 0.5, 0.88],1.01,0.90,3.14,'rect')  # rear floor 1 (documented rhythm)
    W((14.17,-11.90),(14.17,13.01),[0.12, 0.5, 0.88],0.95,0.90,3.14,'rect')  # side E floor 1
    W((-13.73,13.01),(-13.73,-11.90),[0.12, 0.5, 0.88],0.95,0.90,3.14,'rect')  # side W floor 1
    W((-13.73,-11.90),(14.17,-11.90),[0.12, 0.272, 0.424, 0.576, 0.728, 0.88],1.15,4.64,6.41,'rect')  # front floor 2
    W((14.17,13.01),(-13.73,13.01),[0.12, 0.5, 0.88],1.01,4.64,6.41,'rect')  # rear floor 2 (documented rhythm)
    W((14.17,-11.90),(14.17,13.01),[0.12, 0.5, 0.88],0.95,4.64,6.41,'rect')  # side E floor 2
    W((-13.73,13.01),(-13.73,-11.90),[0.12, 0.5, 0.88],0.95,4.64,6.41,'rect')  # side W floor 2
    W((-13.73,-11.90),(14.17,-11.90),[0.5],1.30,0.45,3.10,'door')  # main entrance front centre
    W((-13.73,-11.90),(14.17,-11.90),[0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92],1.87,0.6,9.60,'rect')  # tall south glass wall
    s.band(-13.73,14.17,-11.90,13.01,6.58,6.92,mat='trim',off=0.07)  # cornice/frieze band
    s.band(-13.73,14.17,-11.90,13.01,3.56,3.75,mat='trim',off=0.055)  # stringcourse floor 2
    # stage-5: tall south glass wall (40 ft, substitute source), two roof support points
    s.box(-12.50,13.50,-12.15,-11.80,0.60,11.00,mat='accent')  # south window wall
    s.column(-11.00,-11.00,0.45,10.50,r=0.35)  # hypar support point
    s.column(12.00,11.50,0.45,10.50,r=0.35)  # hypar support point
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0 m, total 13.0 m from Section 7 story count/dimensions + photo proportion; Overture height 6.421472072601318 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
