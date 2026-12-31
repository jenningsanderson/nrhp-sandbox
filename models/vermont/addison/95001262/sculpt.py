#!/usr/bin/env python3
"""Salisbury Town Hall (95001262), Salisbury, Addison County, VT.
Evidence: Salisbury Town Hall 1869, roof raised 1908: clapboard 2.5-story 3x3-bay gable-front, slate roof, yellow marble foundation (Sec.7).
Evidence: Recessed entrance with Doric columns in antis, original doors, 1/1 sash, arched-panel corner pilasters, complete entablature, pediment oculus.
Evidence: Central brick exterior furnace chimney c.1905 rear. Footprint offset volumes modelled as main+side mass.
Match: confident (named Salisbury Town Hall, score 43.9, 18.9m). Chosen 05143b3d-d5c1-43ff-a5af-cae42c818973 score 38.3 dist 1.7m.
Footprint problem: offset/merged footprint partition inferred
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -32.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="95001262"; NAME='Salisbury Town Hall'; GERS="05143b3d-d5c1-43ff-a5af-cae42c818973"
ANG=-32.9; EAVE=7.0; TOTAL=10.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.10176076875, 43.89632236875)
FOOTPRINTS=[
 {'gersId': '05143b3d-d5c1-43ff-a5af-cae42c818973', 'version': 1, 'outline': [[-73.1017534, 43.8962369], [-73.101694, 43.8963022], [-73.1016934, 43.8963029], [-73.101694, 43.8963032], [-73.1017019, 43.8963069], [-73.1017146, 43.8963129], [-73.1017361, 43.8963229], [-73.1017405, 43.896325], [-73.1017588, 43.8963336], [-73.1017629, 43.8963355], [-73.1017816, 43.8963443], [-73.101786, 43.8963464], [-73.1018216, 43.8963631], [-73.1018234, 43.8963639], [-73.1018267, 43.8963603], [-73.1018834, 43.8962979], [-73.1017534, 43.8962369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000007050b120834652c0f57b07e4b7f24540c30c8d27824652c09b2ace07baf2454005ce0825824652c0ad67ad0dbaf24540c30c8d27824652c06ba63110baf245403a9caf48824652c0ee563b2fbaf24540a521f47d824652c0d03d9061baf24540a59421d8824652c0f41373b5baf24540700b96ea824652c029cb10c7baf2454022855737834652c02927350fbbf245408ddc8948834652c0355f251fbbf2454069d5f896834652c05f3af768bbf24540344c6da9834652c094f1947abbf24540b081be3e844652c0acebab06bcf24540ec3d4b46844652c052e8610dbcf2454004972254844652c064f72eefbbf2454057c0f341854652c09bfcbbe3b9f245407050b120834652c0f57b07e4b7f24540",-73.10176076875,43.89632236875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.5,5.5,-6.4,6.4,0,7.0)
    s.roof_gable(-5.5,5.5,-6.4,6.4,7.0,10.2,axis='v')
    # stage-5: invented side mass removed (walls were ~180m2 vs 109m2 footprint)
    # stage-2 identity/openings
    W(((-5.5,-6.4),(5.5,-6.4)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((5.5,6.4),(-5.5,6.4)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((-5.5,6.4),(-5.5,-6.4)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((5.5,-6.4),(5.5,6.4)),[0.167, 0.5, 0.833],1.05,1.4,3.8,'rect')
    W(((-5.5,-6.4),(5.5,-6.4)),[0.167, 0.5, 0.833],1.05,4.8,6.8,'rect')
    W(((5.5,6.4),(-5.5,6.4)),[0.167, 0.5, 0.833],1.05,4.8,6.8,'rect')
    W(((-5.5,6.4),(-5.5,-6.4)),[0.167, 0.5, 0.833],1.05,4.8,6.8,'rect')
    W(((5.5,-6.4),(5.5,6.4)),[0.167, 0.5, 0.833],1.05,4.8,6.8,'rect')
    W(((-5.5,-5.2),(-5.5,5.2)),[0.167, 0.5, 0.833],1.05,1.2,3.2,'rect')
    W(((-5.5,-5.2),(-5.5,5.2)),[0.167, 0.5, 0.833],1.05,4.2,5.4,'rect')
    s.win(((-5.5,-6.4),(5.5,-6.4)),0.5,1.35,0.2,2.9,'door')
    # stage-5: recessed entrance opened (solid slab removed)
    for u in (-1.8,1.8): s.column(u,-7.05,0.6,6.6,r=0.3)  # Doric columns in antis
    s.box(-2.6,2.6,-7.6,-6.3,6.6,7.05,mat='trim'); s.win(((-5.5,-6.4),(5.5,-6.4)),0.5,1.1,7.9,9.1,'disc')
    # stage-3 materials/refinement
    s.chimney(0,7.0,6.0,11.0,w=0.9,mat='accent')
    for u in (-5.2,5.2): s.box(u-0.3,u+0.3,-6.65,-6.15,0,7.0,mat='trim')
    s.band(-5.5,5.5,-6.4,6.4,6.55,7.0,mat='trim',off=0.12); s.band(-5.5,5.5,-6.4,6.4,0,0.9,mat='trim',off=0.13)  # yellow marble foundation (light band)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: recessed Doric-in-antis entrance, arched-panel pilasters, oculus
    seg=((-5.5,-6.4),(5.5,-6.4))
    POLY(seg,0.5,4.4,[(-.5,0.4),(.5,0.4),(.5,6.55),(-.5,6.55)],'accent')
    s.win(seg,0.5,1.9,0.6,3.6,'door')
    POLY(seg,0.5,3.6,[(-.5,6.55),(.5,6.55),(.5,6.95),(-.5,6.95)],'trim')
    for t in (0.055,0.945):
        for z0,z1 in ((0.9,2.9),(3.4,5.4)):
            s.win(seg,t,0.62,z0,z1,'arch',mat='trim')
    s.win(seg,0.5,1.25,7.85,9.15,'disc',mat='trim')
    s.win(seg,0.5,0.85,8.05,8.95,'disc')
    s.steps(seg,0.5,w=3.2,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m; Overture height 9.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
