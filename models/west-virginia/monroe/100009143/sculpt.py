#!/usr/bin/env python3
""" Waiteville School (1735 Rays Siding Rd., Waiteville).
Evidence: SUBSTITUTE (NPS placeholders): Wikipedia/PAWV labelled substitute - 1950 one-story front-gabled concrete-block schoolhouse, simple metal roof, cupola with bell, auditorium/kitchen. Footprint 522m2 rectangle 28x18.7m; front-gable read on short end, model long block with front gable bay + cupola, flag large footprint vs one-room description.
MATCH: Top candidate score 90.0, dist 0.0m, area 522.8m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: large footprint; substitute evidence.
Frame u at -78 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Stage-5 fix after independent judge HELD (fixer did not judge); held pending independent re-judge."""
import math, sys
from pathlib import Path
REF="100009143"; NAME='Waiteville School'; GERS="60b85da7-4d43-48cc-9526-271590db32e0"
ANG=-78; EAVE=4.6; TOTAL=10.9
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.25, 0.3, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-80.41991158, 37.47140418)
FOOTPRINTS=[
 {'gersId': '60b85da7-4d43-48cc-9526-271590db32e0', 'version': 4, 'outline': [[-80.4197697, 37.4713592], [-80.419814, 37.4715242], [-80.4201244, 37.4714716], [-80.4200801, 37.4713067], [-80.4197697, 37.4713592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008356bb81dd1a54c099558e7f55bc4240ca198a3bde1a54c0e322ade75abc42401b907351e31a54c0147f6f2e59bc4240d4cca497e21a54c05e7127c753bc42408356bb81dd1a54c099558e7f55bc4240",-80.41991158,37.47140418)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): concrete-block texture (ashlar block courses, not
    # stone), stepped front-gable auditorium section distinct from lower rear
    # classroom block, larger cupola with arched bell openings on the front
    # ridge, centred double door under pedimented porch. Footprint still
    # too-big vs substitute description - held honestly.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing: taller front-gable section + lower rear block ---
    s.walls(-10.64,6.91,-15.44,-7.6,0,5.2)
    s.roof_gable(-10.64,6.91,-15.44,-7.6,5.2,8.3,axis='v',over=0.35)
    s.walls(-10.64,6.91,-7.6,9.82,0,4.4)
    s.roof_gable(-10.64,6.91,-7.6,9.82,4.4,6.7,axis='v',over=0.35)
    s.box(-4.6,0.9,-17.3,-15.44,0,0.35,mat='trim')  # porch deck, centred on door
    s.box(-4.75,1.05,-17.45,-15.35,3.7,3.95,mat='trim')  # entablature
    s.roof_gable(-4.75,1.05,-17.45,-15.35,3.95,5.1,axis='v',over=0.15)
    # --- openings/features ---
    W(((6.91,-15.44),(-10.64,-15.44)),[0.16,0.84],1.2,1.2,3.9)  # front gable bays
    W(((6.91,-15.44),(-10.64,-15.44)),[0.5],1.1,5.6,6.9,'arch')  # gable vent
    W(((-10.64,9.82),(6.91,9.82)),[0.25,0.75],1.05,1.1,3.6)
    W(((6.91,9.82),(6.91,-15.44)),[0.08,0.22,0.38,0.54,0.70,0.86],1.1,1.1,3.7)
    W(((-10.64,-15.44),(-10.64,9.82)),[0.08,0.22,0.38,0.54,0.70,0.86],1.1,1.1,3.7)
    W(((6.91,-15.44),(-10.64,-15.44)),[0.5],2.0,0.25,2.9,'door')
    for u in (-4.35,-1.85,0.65):
        s.column(u,-17.05,0.35,3.7,r=0.16,mat='trim')
    s.steps(((0.9,-17.3),(-4.6,-17.3)),0.5,w=3.0,top=0.35,n=3)
    # cupola with bell, arched openings all faces
    s.walls(-3.2,-0.55,-12.85,-10.2,8.0,9.3)
    W(((-0.55,-12.85),(-3.2,-12.85)),[0.5],1.1,8.3,9.15,'arch')
    W(((-3.2,-10.2),(-0.55,-10.2)),[0.5],1.1,8.3,9.15,'arch')
    W(((-0.55,-10.2),(-0.55,-12.85)),[0.5],1.1,8.3,9.15,'arch')
    W(((-3.2,-12.85),(-3.2,-10.2)),[0.5],1.1,8.3,9.15,'arch')
    s.box(-2.3,-1.45,-11.95,-11.1,8.35,9.0,mat='accent')  # bell
    s.pyramid(-1.87,-11.52,1.6,1.6,9.3,10.45,mat='roof')
    s.cone(-1.87,-11.52,0.09,10.45,10.9,mat='trim',seg=6)  # finial
    # --- materials/refinement: concrete-block banding ---
    for h in (1.5,3.0):
        s.band(-10.64,6.91,-15.44,9.82,h,h+0.09,mat='trim',off=0.03)
    s.band(-10.64,6.91,-15.44,-7.6,4.78,5.2,mat='trim',off=0.07)
    s.band(-10.64,6.91,-7.6,9.82,4.0,4.4,mat='trim',off=0.07)
    s.band(-10.64,6.91,-15.44,9.82,0,0.85,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story, front gable + cupola (substitute); Overture h3.52 low.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
