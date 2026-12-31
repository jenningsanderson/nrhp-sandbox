#!/usr/bin/env python3
"""Cornwall General Store (05000804), Cornwall, Addison County, VT.
Evidence: c.1880 Cornwall General Store: 3x5-bay 1.5-story gable-front frame, clapboard, ashlar limestone foundation, 1-story 2x3-bay residential addition in same front plane (Sec.7).
Evidence: Full-front 1-story shed porch, eight square chamfered posts, brackets, balustrade/valance; centre store entrance, 2/2 windows, paired gable window.
Evidence: Asphalt roofs, two brick chimneys on north slope; carriage barn/shed connected by false passage are separate/merged rear volumes not modelled.
Match: reassigned-assumptive: named church/town-hall candidates rejected; chosen 50762040 26.5m, 20.4x9.6m plan = store+addition+porch zone. Chosen 50762040-033d-4c16-8287-be6288e47cd8 score 13.5 dist 26.5m.
Footprint problem: weak match reassessed; footprint rectangle merges store, addition and porch
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -13.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="05000804"; NAME='Cornwall General Store'; GERS="50762040-033d-4c16-8287-be6288e47cd8"
ANG=-13.8; EAVE=4.7; TOTAL=7.3
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.28, 0.50, 0.38]; TEXTURE="clapboard"
ANCHOR=(-73.208666575, 43.96290755)
FOOTPRINTS=[
 {'gersId': '50762040-033d-4c16-8287-be6288e47cd8', 'version': 1, 'outline': [[-73.2085286, 43.9629278], [-73.2087756, 43.9629717], [-73.2088046, 43.9628873], [-73.2085575, 43.9628434], [-73.2085286, 43.9629278]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f6515788584d52c062b4d83741fb4540fa8c55945c4d52c09c3c1ba842fb45404710f80d5d4d52c0eb9d1be43ffb454079758e01594d52c0b015d9733efb4540f6515788584d52c062b4d83741fb4540",-73.208666575,43.96290755)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-10.2,0.5,-4.8,4.8,0,4.7)
    s.roof_gable(-10.2,0.5,-4.8,4.8,4.7,7.3,axis='v')
    s.walls(0.5,10.2,-4.8,3.2,0,3.3)
    s.roof_gable(0.5,10.2,-4.8,3.2,3.3,5.1,axis='v')
    # identity/openings
    W(((-10.2,-4.8),(0.5,-4.8)),[0.167, 0.833],1.55,0.7,2.75,'rect')
    W(((0.5,4.8),(-10.2,4.8)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((-10.2,4.8),(-10.2,-4.8)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((0.5,-4.8),(0.5,4.8)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'rect')
    W(((-10.2,-4.8),(0.5,-4.8)),[0.167, 0.5, 0.833],1.22,3.6,4.9,'rect')
    W(((0.5,4.8),(-10.2,4.8)),[0.167, 0.5, 0.833],1.22,3.6,4.9,'rect')
    W(((-10.2,4.8),(-10.2,-4.8)),[0.167, 0.5, 0.833],1.22,3.6,4.9,'rect')
    W(((0.5,-4.8),(0.5,4.8)),[0.167, 0.5, 0.833],1.22,3.6,4.9,'rect')
    W(((0.5,-4.8),(10.2,-4.8)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((10.2,3.2),(0.5,3.2)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((0.5,3.2),(0.5,-4.8)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((10.2,-4.8),(10.2,3.2)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    s.win(((-10.2,-4.8),(0.5,-4.8)),0.5,1.65,0.15,2.85,'door')
    s.box(-10.3,10.3,-6.75,-4.7,2.95,3.35,mat='roof'); s.box(-10.3,10.3,-6.8,-6.5,2.6,3.0,mat='trim')
    for u in (-9.5,-6.5,-3.5,-0.5,2.5,5.5,8.0,9.8): s.column(u,-6.45,0,2.95,r=0.18)
    s.rail(((0.5,-6.4),(10.2,-6.4)),0.25,1.1,n=13)
    W(((-10.2,-4.8),(0.5,-4.8)),[0.42,0.58],0.75,5.1,6.4,'rect')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for u in (-7.5,-2.5): s.chimney(u,1.8,6.1,7.9,w=0.60,mat='wall')
    s.band(-10.2,0.5,-4.8,4.8,0,0.55,mat='trim',off=0.07)
    s.brackets(((-10.2,-6.55),(10.2,-6.55)),2.6,n=20); s.rail(((-9.5,-6.45),(-0.5,-6.45)),0.2,1.05,n=16)
    s.band(0.5,10.2,-4.8,3.2,0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.7m/ridge 7.3m from 1.5 stories; Overture height 3.6m is porch/eave ML.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
