#!/usr/bin/env python3
""" Dry Pond School (4680 Pine Grove Rd., Lindside).
Evidence: SUBSTITUTE (NPS Text/Photos 1965-byte not-digitized placeholders): Wikipedia/PAWV summary labelled substitute - 1923 one-story wood-clad rural school, modest Neoclassical, recessed front entrance, hilltop. Footprint irregular 260m2 incl. possible additions; model main rectangular block + recessed entry porch, flag partial/irregular footprint.
MATCH: Top candidate score 90.0, dist 0.0m, area 260.2m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: partial/irregular footprint; substitute evidence.
Frame u at -72 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="100007164"; NAME='Dry Pond School'; GERS="40379af1-0eac-485a-acfe-d727c9017712"
ANG=-72; EAVE=4.2; TOTAL=6.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.2, 0.26, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-80.7290343090909, 37.48671217272727)
FOOTPRINTS=[
 {'gersId': '40379af1-0eac-485a-acfe-d727c9017712', 'version': 4, 'outline': [[-80.7289617, 37.4866618], [-80.7289741, 37.4866928], [-80.7289181, 37.4867069], [-80.7289679, 37.4868314], [-80.7291178, 37.4867936], [-80.7291013, 37.4867522], [-80.7291389, 37.4867427], [-80.7291103, 37.4866712], [-80.7290713, 37.486681], [-80.7290543, 37.4866385], [-80.7289617, 37.4866618]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005762f94ea72e54c0339b11ef4abe424063c8fb82a72e54c06e991df34bbe4240993d1a98a62e54c0681e65694cbe42405d95fa68a72e54c03cd5c67d50be42409d7bb4dda92e54c078f3af404fbe424026be7f98a92e54c0c62066e54dbe4240736f3436aa2e54c08b08b5954dbe4240506b3fbea92e54c0daf3eb3d4bbe4240f17cab1aa92e54c0d34a21904bbe424086e05dd3a82e54c0bc3c9d2b4abe42405762f94ea72e54c0339b11ef4abe4240",-80.7290343090909,37.48671217272727)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): recessed Neoclassical entry made readable - centre
    # bay set back 1.5 m between projecting classroom wings, wide pedimented
    # portico in the recess, double door + transom; rear lower addition volume
    # differentiates the irregular footprint (still partial, substitute only).
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing: projecting wings + recessed centre, one continuous roof ---
    s.walls(-9.39,-4.3,-6.04,7.56,0,4.2)   # left classroom wing
    s.walls(0.7,5.83,-6.04,7.56,0,4.2)     # right classroom wing
    s.walls(-4.3,0.7,-4.54,7.56,0,4.2)     # recessed centre bay (front set back)
    s.roof_gable(-9.39,5.83,-6.04,7.56,4.2,6.4,axis='u',over=0.35)
    s.walls(-9.39,-4.3,7.56,9.0,0,3.2)     # lower rear addition (possible, labelled)
    s.roof_shed_v(-9.39,-4.3,7.56,9.0,3.9,3.2,over=0.25)
    # recessed portico: deck in the recess, entablature + pediment gable
    s.box(-4.3,0.7,-6.04,-4.54,0,0.35,mat='trim')
    s.box(-4.45,0.85,-6.2,-4.45,3.55,3.85,mat='trim')  # entablature
    s.roof_gable(-4.45,0.85,-6.2,-4.45,3.85,4.85,axis='v',over=0.15)
    # --- openings/features ---
    W(((-4.3,-6.04),(-9.39,-6.04)),[0.28,0.72],1.15,1.2,3.4)  # left wing front
    W(((5.83,-6.04),(0.7,-6.04)),[0.28,0.72],1.15,1.2,3.4)    # right wing front
    W(((-9.39,7.56),(5.83,7.56)),[0.125,0.375,0.625,0.875],1.05,1.2,3.4)
    W(((5.83,7.56),(5.83,-6.04)),[0.167,0.5,0.833],1.05,1.2,3.4)
    W(((-9.39,-6.04),(-9.39,7.56)),[0.167,0.5,0.833],1.05,1.2,3.4)
    W(((0.7,-4.54),(-4.3,-4.54)),[0.5],1.9,0.25,2.85,'door')  # recessed double door
    W(((0.7,-4.54),(-4.3,-4.54)),[0.5],1.2,3.0,3.45,'arch')   # transom
    W(((0.7,-4.54),(-4.3,-4.54)),[0.12,0.88],0.8,1.3,3.2)     # sidelights
    for u in (-4.05,-2.45,-1.15,0.45):
        s.column(u,-5.85,0.35,3.55,r=0.16,mat='trim')
        s.box(u-0.22,u+0.22,-6.07,-5.63,3.35,3.55,mat='trim')  # capital
    s.steps(((0.7,-6.04),(-4.3,-6.04)),0.5,w=3.0,top=0.35,n=3)
    s.chimney(4.56,0.93,3.8,7.0,w=0.85,mat='wall')
    # --- materials/refinement ---
    s.band(-9.39,5.83,-6.04,7.56,3.78,4.2,mat='trim',off=0.07)
    s.band(-9.39,5.83,-6.04,7.56,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story + gable from substitute; Overture h3.64 close to eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
