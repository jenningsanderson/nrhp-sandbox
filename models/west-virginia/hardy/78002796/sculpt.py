#!/usr/bin/env python3
""" Mathias, John, House (WV 259, Mathias).
Evidence: Section7: two hewn-log houses joined frame dog-trot, each two-story rectangle, older c.1797 longer/narrower, newer c.1825, exterior stone gable-end chimneys, differing roof heights, regular fenestration older / haphazard newer, 6/6 sash, double porch front older (roof continuation), one-story porch newer, weatherboarding overall, metal roof. Exact-name candidate 'John Mathias Homestead' score48.5. Model two units + connector in one footprint.
MATCH: Top candidate score 48.5, dist 6.5m, area 158.1m2, name John Mathias Homestead, evidence ['dist 6.5m', "name-sim 0.60 'John Mathias Homestead'"]; flag: exact-name homestead; two units one footprint.
Frame u at 79 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="78002796"; NAME='Mathias, John, House'; GERS="d09c9957-2983-4de2-8f69-fed98d264882"
ANG=79; EAVE=6.0; TOTAL=8.6
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.46, 0.47, 0.48, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-78.86702926000001, 38.87744384)
FOOTPRINTS=[
 {'gersId': 'd09c9957-2983-4de2-8f69-fed98d264882', 'version': 2, 'outline': [[-78.866974, 38.8775039], [-78.8670704, 38.8775187], [-78.8671121, 38.8773537], [-78.8670158, 38.877339], [-78.866974, 38.8775039]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000de1e84807cb753c0654e3c0c5270434019d5d8147eb753c07110638852704340d1ddbfc37eb753c0264344204d7043406187d62f7db753c0af40f4a44c704340de1e84807cb753c0654e3c0c52704340",-78.86702926000001,38.87744384)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- massing ---
    s.walls(-10.6,-3.34,-2.75,4.46,0,6.0)
    s.roof_gable(-10.6,-3.34,-2.75,4.46,6.0,8.6,axis='u',over=0.35)
    s.walls(-3.34,0.0,-2.75,4.46,0,5.6)
    s.roof_gable(-3.34,0.0,-2.75,4.46,5.6,7.8,axis='u',over=0.35)
    s.walls(0.0,6.88,-2.75,4.46,0,5.8)
    s.roof_gable(0.0,6.88,-2.75,4.46,5.8,8.2,axis='u',over=0.35)
    s.box(-10.24,-3.7,-4.45,-2.75,0,0.35,mat='trim')  # porch deck
    s.roof_shed_v(-10.24,-3.7,-4.45,-2.75,2.6,3.3,over=0.3)
    # --- openings/features ---
    W(((-3.34,-2.75),(-10.6,-2.75)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.2)  # front bays story 1
    W(((-10.6,4.46),(-3.34,4.46)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)  # rear bays
    W(((-3.34,4.46),(-3.34,-2.75)),[0.25, 0.75],1.05,1.0,3.2)  # side bays
    W(((-10.6,-2.75),(-10.6,4.46)),[0.25, 0.75],1.05,1.0,3.2)  # side bays
    W(((-3.34,-2.75),(-10.6,-2.75)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.9,5.7)  # front bays story 2
    W(((-10.6,4.46),(-3.34,4.46)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.7)  # rear bays
    W(((-3.34,4.46),(-3.34,-2.75)),[0.25, 0.75],1.05,3.9,5.7)  # side bays
    W(((-10.6,-2.75),(-10.6,4.46)),[0.25, 0.75],1.05,3.9,5.7)  # side bays
    W(((0.0,-2.75),(-3.34,-2.75)),[0.25,0.5,0.75],0.95,1.1,3.1)  # secondary volume front
    W(((0.0,4.46),(0.0,-2.75)),[0.3,0.7],0.95,1.1,3.1)
    W(((6.88,-2.75),(0.0,-2.75)),[0.25,0.5,0.75],0.95,1.1,3.1)  # secondary volume front
    W(((6.88,4.46),(6.88,-2.75)),[0.3,0.7],0.95,1.1,3.1)
    W(((-3.34,-2.75),(-10.6,-2.75)),[0.5],1.1,0.25,2.7,'door')  # main entrance
    s.column(-10.24,-4.2,0.35,3.3,r=0.14,mat='trim')  # porch/portico column
    s.column(-8.93,-4.2,0.35,3.3,r=0.14,mat='trim')  # porch/portico column
    s.column(-7.62,-4.2,0.35,3.3,r=0.14,mat='trim')  # porch/portico column
    s.column(-6.32,-4.2,0.35,3.3,r=0.14,mat='trim')  # porch/portico column
    s.column(-5.01,-4.2,0.35,3.3,r=0.14,mat='trim')  # porch/portico column
    s.column(-3.7,-4.2,0.35,3.3,r=0.14,mat='trim')  # porch/portico column
    s.steps(((-3.7,-4.45),(-10.24,-4.45)),0.5,w=2.2,top=0.35,n=3)
    s.chimney(-10.22,0.86,6.0,9.2,w=0.85,mat='wall')
    s.chimney(6.51,0.86,5.6,8.8,w=0.85,mat='wall')
    # --- materials/refinement ---
    s.band(-10.6,-3.34,-2.75,4.46,5.58,6.0,mat='trim',off=0.07)  # cornice/eave band
    s.band(-10.6,-3.34,-2.75,4.46,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-3.34,0.0,-2.75,4.46,5.18,5.6,mat='trim',off=0.07)  # cornice/eave band
    s.band(-3.34,0.0,-2.75,4.46,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(0.0,6.88,-2.75,4.46,5.38,5.8,mat='trim',off=0.07)  # cornice/eave band
    s.band(0.0,6.88,-2.75,4.46,0,0.85,mat='trim',off=0.05)  # foundation/watertable
    s.band(-10.6,-3.34,-2.75,4.46,3.55,3.83,mat='trim',off=0.05)  # floor band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories, differing gable heights per text.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
