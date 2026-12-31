#!/usr/bin/env python3
"""Curry, Lewis, House (189 S. Vernal Ave., Vernal).
Evidence: Curry House (1910): large two-story brick T-plan house, two long narrow rectangles offset making projecting facades front (west) and rear, multiple hip roof re-covered wood shingles, rectangular projecting bay on facade, front porch enclosed with brick in 1920s projecting slightly forward, plain double-hung windows with rough-faced stone sills/lintels, oval-glass doors. Summer kitchen/root cellar not modelled.
MATCH: Nearest footprint 17.0 m, 211 m2, 11.6x18.5 m east of Vernal Ave at 189 S; similar 209 m2 house 21.6 m south rejected as neighbour. Score 23, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="82004166"; NAME='Curry, Lewis, House'; GERS="bc951fee-3ab6-448e-8f64-2bfdd942727a"
ANG=0; EAVE=6.4; TOTAL=9.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-109.527966075, 40.444141275)
FOOTPRINTS=[
 {'gersId': 'bc951fee-3ab6-448e-8f64-2bfdd942727a', 'version': 1, 'outline': [[-109.5278997, 40.4442234], [-109.5280338, 40.4442255], [-109.5280338, 40.4440581], [-109.527897, 40.4440581], [-109.5278997, 40.4442234]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005ec4d21bc9615bc0188ff74fdc384440b08b474ecb615bc04e469561dc384440b08b474ecb615bc00f8354e5d638444004aa7f10c9615bc00f8354e5d63844405ec4d21bc9615bc0188ff74fdc384440",-109.527966075,40.444141275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-5.95,5.75,-9.05,9.1,0,0.6,mat='trim')  # foundation tight to offset plan/porch
    s.walls(-3.2,5.552,-0.2,8.9102,0.6,6.4); s.roof_hip(-3.2,5.552,-0.2,8.9102,6.4,9.0,3.0,over=0.5)  # north offset rectangle
    s.walls(-4.1376,4.6,-8.7942,0.2,0.6,6.4); s.roof_hip(-4.1376,4.6,-8.7942,0.2,6.4,8.9,3.0,over=0.5)  # south offset rectangle, projecting facades
    s.walls(-5.4376,-4.1376,-3.6,3.6,0.6,6.4); s.roof_hip(-5.4376,-3.5376,-3.6,3.6,6.4,8.2,1.2,over=0.35)  # projecting west bay
    s.walls(-5.75,-3.8376,-7.5,-3.6,0.6,3.4,mat='wall'); s.roof_hip(-5.75,-3.8376,-7.5,-3.6,3.4,4.35,1.0,over=0.3)  # brick-enclosed front porch, forward of facade
    W((-5.4376,-3.6),(-5.4376,3.6),[0.3,0.7],1.1,1.1,3.2); W((-5.4376,-3.6),(-5.4376,3.6),[0.5],1.1,4.0,5.9)
    W((-5.75,-7.5),(-5.75,-3.6),[0.5],2.3,0.95,3.05)  # enclosed porch glazing
    W((-4.1376,8.9102),(5.552,8.9102),[0.35,0.7],1.0,1.1,3.2); W((-4.1376,8.9102),(5.552,8.9102),[0.35,0.7],1.0,4.0,5.9)
    W((-4.1376,-8.7942),(5.552,-8.7942),[0.35,0.7],1.0,1.1,3.2); W((-4.1376,-8.7942),(5.552,-8.7942),[0.35,0.7],1.0,4.0,5.9)
    W((5.552,-8.7942),(5.552,8.9102),[0.3,0.55,0.8],1.0,1.1,3.2); W((5.552,-8.7942),(5.552,8.9102),[0.3,0.55,0.8],1.0,4.0,5.9)
    s.band(-4.1376,5.552,-8.7942,8.9102,6.05,6.42,mat='trim',off=0.1)  # eave cornice
    s.chimney(2.0,4.0,7.8,9.4,0.85,mat='wall')
    s.roof_gable(-5.85,-3.75,-7.1,-3.95,4.05,5.15,axis='u',over=0.25)  # porch pediment (triangular gable to west)
    for v in (-1.95,1.95): s.box(-5.58,-5.3,v-0.72,v+0.72,3.22,3.48,mat='trim'); s.box(-5.58,-5.3,v-0.72,v+0.72,0.88,1.08,mat='trim')  # rough stone lintels/sills, facade bay
    s.win(((-5.82,-7.5),(-5.82,-3.6)),0.5,0.55,2.15,2.85,'disc')  # oval-glass suggestion in porch door
    s.band(-4.1376,4.6,-8.7942,0.2,6.05,6.42,mat='trim',off=0.1)  # eave cornice, south rectangle
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.0 m two-story photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
