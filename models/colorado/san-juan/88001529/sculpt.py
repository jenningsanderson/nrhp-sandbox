#!/usr/bin/env python3
"""Cascade Boy Scout Camp (88001529), Adjacent to Lime Creek Rd., San Juan National Forest, Durango.
Evidence: Two-story log lodge symmetrical cross, each wing about 25x25ft, about 25ft high; pitched gable roofs, wood shingles overlain composition, reddish-brown roofing NW section; stone/mortar foundation skirt; each side of each wing two bays side-by-side four-paned windows with wood awnings; covered porch double-door entrance east wing, peeled pole/limb porch/railings plank stair/floor; chimneys kitchen/fireplace; gable-end paired windows later, knotty pine gable siding.
MATCH: score40.3 dist12.6m area765m2 named Cascade Lodge name-sim0.51, margin40.3; footprint hexagon oversize vs cross plan, model cross inside. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23.0m at -13deg, v depth 23.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001529"; NAME="Cascade Boy Scout Camp"; GERS="5f490e45-e26e-4cc9-a195-16dd7a867ce5"
ANG=-13; EAVE=5.6; TOTAL=7.6; W=23.0; D=23.0; CX=0; CY=0
WALL=[0.45, 0.33, 0.22, 1]; ROOF=[0.4, 0.26, 0.18, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="log"
ANCHOR=(-107.80000251666667,37.65685585)
FOOTPRINTS=[
 {'gersId': '5f490e45-e26e-4cc9-a195-16dd7a867ce5', 'version': 1, 'outline': [[-107.8002217, 37.6567851], [-107.8000178, 37.6567464], [-107.7999451, 37.6567215], [-107.7998515, 37.6568929], [-107.7998299, 37.6569643], [-107.8001491, 37.6570249], [-107.8002217, 37.6567851]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002bc313d536f35ac00380be8811d44240f2cddb7d33f35ac004e21a4410d442401cc6ee4c32f35ac0408a3a730fd44240058a58c430f35ac0c03c091115d442403bb7bf6930f35ac0dc91fb6717d44240201b92a435f35ac02f14556419d442402bc313d536f35ac00380be8811d44240",-107.80000251666667,37.65685585)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,CY-3.8,CY+3.8,0,5.6); s.roof_gable(X0,X1,CY-3.8,CY+3.8,5.6,7.6,axis='u',over=0.4)
    s.walls(CX-3.8,CX+3.8,Y0,Y1,0,5.6); s.roof_gable(CX-3.8,CX+3.8,Y0,Y1,5.6,7.6,axis='v',over=0.4)
    # Stage 2: openings/features
    for seg in (((X0,CY+3.8),(CX-3.8,CY+3.8)),((CX+3.8,CY+3.8),(X1,CY+3.8)),((X0,CY-3.8),(CX-3.8,CY-3.8)),((CX+3.8,CY-3.8),(X1,CY-3.8))):
        s.win(seg,0.3,1.5,1.2,3.0); s.win(seg,0.72,1.5,1.2,3.0); s.win(seg,0.5,1.3,3.9,5.2)
    for seg in (((CX-3.8,Y0),(CX-3.8,CY-3.8)),((CX+3.8,Y1),(CX+3.8,CY+3.8))):
        s.win(seg,0.35,1.5,1.2,3.0); s.win(seg,0.7,1.5,1.2,3.0)
    s.win(Rt,0.5,1.8,0.3,3.1,'door'); s.win(Rt,0.5,1.4,5.9,7.0); s.win(Lf,0.5,1.1,5.9,7.0)
    s.win(F,0.5,1.4,5.9,7.0); s.win(Bk,0.5,1.4,5.9,7.0)
    # Stage 3: materials/refinement
    s.box(X1,X1+2.4,CY-2.6,CY+2.6,0.35,0.55,mat='trim'); s.roof_gable(X1,X1+2.4,CY-2.6,CY+2.6,3.4,4.3,axis='u',over=0.25)
    for v in (CY-2.3,CY+2.3): s.column(X1+2.1,v,0.55,3.4,0.14)
    s.rail(((X1+2.2,CY-2.5),(X1+2.2,CY+2.5)),0.55,1.45,n=8)
    s.chimney(CX,CY+6,6.8,8.8,0.9); s.chimney(CX-6,CY,6.8,8.6,0.8)
    s.band(CX-3.8,CX+3.8,Y0,Y1,0,0.8,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.6m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
