#!/usr/bin/env python3
"""Community Baptist Church and Parsonage (15000737), Montgomery, Franklin County, VT.
Evidence: 1866 Greek Revival church, two-story rectangular 3x3-bay 50x36ft, white clapboard, gabled metal roof, fieldstone foundation (Section 7).
Evidence: Massive temple-front portico 9ft deep on four square Doric columns, two entrances flanking stained-glass centre window.
Evidence: Two-tier square bell tower with louvered vents and hipped cap; parsonage north is separate contributing resource. Photos placeholder.
Match: confident by point-in footprint despite Overture name Saint Isidore Parish Hall; dimensions fit church + portico zone. Chosen c8a146ae-59f2-4269-b849-e3ad9f4180f3 score 90.0 dist 0.0m.
Footprint problem: name conflict/merged: footprint named parish hall, parsonage separate candidate not modelled; portico extends beyond rectangle
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -17.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="15000737"; NAME='Community Baptist Church and Parsonage'; GERS="c8a146ae-59f2-4269-b849-e3ad9f4180f3"
ANG=-17.2; EAVE=6.8; TOTAL=15.05
WALL=[0.95, 0.94, 0.9]; ROOF=[0.5, 0.52, 0.54]; ACCENT=[0.18, 0.24, 0.36]; TEXTURE="clapboard"
ANCHOR=(-72.60774485, 44.877290125)
FOOTPRINTS=[
 {'gersId': 'c8a146ae-59f2-4269-b849-e3ad9f4180f3', 'version': 2, 'outline': [[-72.6076021, 44.8773186], [-72.6078396, 44.8773709], [-72.6078876, 44.8772617], [-72.6076501, 44.8772093], [-72.6076021, 44.8773186]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c71eebf3e22652c01596d3f94b704640aecd10d8e62652c026fb8cb04d704640366964a1e72652c045c4831c4a70464050ba3ebde32652c09f9ff36448704640c71eebf3e22652c01596d3f94b704640",-72.60774485,44.877290125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def LOUVER(seg,t,w,h0,h1):
        P(seg,t,w,h0,h1,mat="accent",off=0.1)
        for i in range(5):
            hh=h0+(h1-h0)*(i+0.5)/5; P(seg,t,w*0.92,hh-0.045,hh+0.045,mat="trim",off=0.13)
    # stage-5: temple portico (pediment to front), two-tier bell tower, 3x3 sash
    s.walls(-9.8,9.8,-6.3,6.3,0,6.8,mat="wall"); s.roof_gable(-9.8,9.8,-6.3,6.3,6.8,10.6,axis="u",over=0.45)
    s.box(-10.0,10.0,-6.5,6.5,0,0.55,mat="roof")  # fieldstone foundation
    for seg in [((-9.8,-6.3),(9.8,-6.3)),((9.8,6.3),(-9.8,6.3))]:
        W(seg,[0.2,0.5,0.8],1.2,1.25,3.7); W(seg,[0.2,0.5,0.8],1.2,4.35,6.45)
    W(((9.8,-6.3),(9.8,6.3)),[0.22,0.5,0.78],1.2,1.25,3.7); W(((9.8,-6.3),(9.8,6.3)),[0.22,0.5,0.78],1.2,4.35,6.45)
    front=((-9.8,-6.3),(-9.8,6.3))
    s.win(front,0.5,1.6,1.1,5.6,"arch")  # stained-glass centre window
    for t in (0.22,0.78): s.win(front,t,1.3,0.25,3.3,"door")
    W(front,[0.22,0.78],1.15,4.35,6.45)
    # massive temple-front portico: entablature, pediment facing front, 4 square Doric columns
    s.box(-12.7,-9.7,-6.5,6.5,6.05,6.75,mat="trim")
    s.roof_gable(-12.7,-9.7,-6.5,6.5,6.75,10.35,axis="u",over=0.18,gable="trim")
    for v in (-5.55,-1.85,1.85,5.55):
        s.box(-12.55,-12.05,v-0.26,v+0.26,0,6.05,mat="trim")
        s.box(-12.68,-11.92,v-0.38,v+0.38,5.55,6.05,mat="trim")  # Doric capital
    s.steps(((-12.7,-6.3),(-12.7,6.3)),0.5,w=5.5,top=0.55,n=3)
    # two-tier square bell tower rising through the pediment
    s.walls(-11.5,-8.3,-1.75,1.75,6.4,10.15,mat="wall"); s.band(-11.5,-8.3,-1.75,1.75,9.75,10.15,mat="trim",off=0.12)
    s.walls(-11.05,-8.75,-1.25,1.25,10.15,12.55,mat="wall")
    LOUVER(((-11.05,-1.25),(-11.05,1.25)),0.5,1.25,10.65,12.15)
    LOUVER(((-11.05,-1.25),(-8.75,-1.25)),0.5,1.25,10.65,12.15)
    LOUVER(((-8.75,1.25),(-11.05,1.25)),0.5,1.25,10.65,12.15)
    s.roof_hip(-11.2,-8.6,-1.45,1.45,12.55,14.45,0.95); s.cyl(-9.9,0,0.09,14.35,15.05,mat="trim",seg=8)
    s.band(-9.8,9.8,-6.3,6.3,6.35,6.8,mat="trim",off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.6m/tower 14.5m; Overture height 5.1m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
