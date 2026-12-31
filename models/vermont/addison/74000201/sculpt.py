#!/usr/bin/env python3
"""Rokeby (74000201), Ferrisburg, Addison County, VT.
Evidence: Rokeby main residence: c.1790 1.5-story frame wing + 2-story clapboard M-house main portion, asphalt medium-pitch gable roofs, cut stone foundation (Sec.7).
Evidence: Single-story gable portico at central bay, paired 1900-addition sash, dormers on wing slopes, large chimney.
Evidence: Complex includes icehouse, schoolhouse and outbuildings as separate footprints, not modelled; chosen footprint is house complex.
Match: reassigned within NRHP polygon: fc24a634 complex plan is main house+wing; rectangular 3b4de6ad is barn. Chosen fc24a634-8c45-4c6c-8f35-61f166644e53 score 30.0 dist 365.5m.
Footprint problem: complex farm/museum: main house only, outbuildings separate
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 6.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="74000201"; NAME='Rokeby'; GERS="fc24a634-8c45-4c6c-8f35-61f166644e53"
ANG=6.4; EAVE=6.4; TOTAL=9.4
WALL=[0.97, 0.97, 0.95]; ROOF=[0.40, 0.40, 0.41]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.23749339999999, 44.22259301666667)
FOOTPRINTS=[
 {'gersId': 'fc24a634-8c45-4c6c-8f35-61f166644e53', 'version': 1, 'outline': [[-73.2374067, 44.2226677], [-73.2375758, 44.222654], [-73.2375688, 44.2226094], [-73.2376072, 44.2226063], [-73.2376015, 44.2225703], [-73.2375638, 44.2225733], [-73.2375507, 44.2224901], [-73.2374691, 44.2224968], [-73.2374806, 44.2225696], [-73.2373411, 44.2225809], [-73.2373521, 44.222651], [-73.2374034, 44.2226468], [-73.2374067, 44.2226677]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007b16dfab314f52c012b00c60801c46408cd42071344f52c06b2920ed7f1c464033a3c453344f52c01f64fe767e1c4640d352d4f4344f52c01931fd5c7e1c4640c1feebdc344f52c0ccc7ff2e7d1c4640aaedcb3e344f52c03d3b2a487d1c464015e9d907344f52c086973b8e7a1c4640e09398b1324f52c07abb6fc67a1c4640ce9bd4e1324f52c0ba8a20297d1c4640c99fb998304f52c06c1beb877d1c4640c3c8dcc6304f52c0fab5f5d37f1c464064bd079e314f52c08f47bab07f1c46407b16dfab314f52c012b00c60801c4640",-73.23749339999999,44.22259301666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-5.8,7.8,-2.7,7.4,0,6.4)
    s.roof_gable(-5.8,7.8,-2.7,7.4,6.4,9.4,axis='u')
    s.walls(-8.9,-5.8,-1.5,2.5,0,4.4)
    s.roof_gable(-8.9,-5.8,-1.5,2.5,4.4,6.8,axis='u')
    s.walls(-5.8,0.7,-10.8,-2.7,0,4.2)
    s.roof_gable(-5.8,0.7,-10.8,-2.7,4.2,6.6,axis='v')
    s.walls(7.8,11.9,-2.7,5.1,0,4.6)
    s.roof_gable(7.8,11.9,-2.7,5.1,4.6,7.0,axis='v')
    # identity/openings
    W(((-5.8,-2.7),(7.8,-2.7)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((7.8,7.4),(-5.8,7.4)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.1,'rect')
    W(((-5.8,7.4),(-5.8,-2.7)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((7.8,-2.7),(7.8,7.4)),[0.167, 0.5, 0.833],1.22,1.1,3.1,'rect')
    W(((-5.8,-2.7),(7.8,-2.7)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.0,'rect')
    W(((7.8,7.4),(-5.8,7.4)),[0.125, 0.375, 0.625, 0.875],1.22,4.2,6.0,'rect')
    W(((-5.8,7.4),(-5.8,-2.7)),[0.167, 0.5, 0.833],1.22,4.2,6.0,'rect')
    W(((7.8,-2.7),(7.8,7.4)),[0.167, 0.5, 0.833],1.22,4.2,6.0,'rect')
    W(((-8.9,-1.5),(-5.8,-1.5)),[0.5],1.22,1.0,2.8,'rect')
    W(((-5.8,2.5),(-8.9,2.5)),[0.5],1.22,1.0,2.8,'rect')
    W(((-8.9,2.5),(-8.9,-1.5)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-5.8,-1.5),(-5.8,2.5)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-5.8,-10.8),(0.7,-10.8)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((0.7,-2.7),(-5.8,-2.7)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-5.8,-2.7),(-5.8,-10.8)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((0.7,-10.8),(0.7,-2.7)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((7.8,-2.7),(11.9,-2.7)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((11.9,5.1),(7.8,5.1)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((7.8,5.1),(7.8,-2.7)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((11.9,-2.7),(11.9,5.1)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    s.win(((-5.8,-2.7),(7.8,-2.7)),0.5,1.35,0.2,2.9,'door')
    s.box(-1.2,3.2,-4.1,-2.7,0,0.22,mat='trim'); s.box(-1.35,3.35,-4.25,-2.6,2.95,3.3,mat='trim'); s.roof_gable(-1.2,3.2,-4.1,-2.7,3.3,4.5,axis='v',over=0.15)
    for u in (-0.9,2.9): s.column(u,-3.95,0,2.95,r=0.19)
    for u in (-4,0,4): s.dormer(u,-2.2,'S',6.8,w=1.35,h=1.45,depth=1.5)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for u in (-4.5,5.5): s.chimney(u,2.3,8.4,10.2,w=0.65,mat='wall')
    s.band(-5.8,7.8,-2.7,7.4,6.0,6.4,mat='trim',off=0.1)
    s.band(-8.9,-5.8,-1.5,2.5,4.05,4.4,mat='trim',off=0.10); s.band(-5.8,7.8,-2.7,7.4,0,0.6,mat='trim',off=0.07); s.band(7.8,11.9,-2.7,5.1,0,0.55,mat='trim',off=0.07)
    for u in (-3.4,3.4): s.win(((-5.8,-2.7),(7.8,-2.7)),(u+5.8)/13.6,1.7,1.05,3.05,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.4m from 2 stories; Overture height 8.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
