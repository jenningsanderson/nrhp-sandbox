#!/usr/bin/env python3
"""Salisbury Village Blacksmith Shop (100005912), Salisbury, Addison County, VT.
Evidence: c.1795 Salisbury Village Blacksmith Shop: 2-story wood-frame post-and-beam, gabled slate roof, clapboard exterior (substitute summary of nomination).
Evidence: Three-bay front dominated by pair of hinged doors in central bay; 1.5-story 19th-century ell extends to rear.
Evidence: Forge area NW section with brick/stone hearth, fireplace, chimney and bellows.
Match: matched (score 38.5, 1.5m). Chosen c0d4f175-e0aa-480c-b940-9891e0f04757 score 38.5 dist 1.5m.
Footprint problem: none; footprint merges main block and rear ell
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 70.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="100005912"; NAME='Salisbury Village Blacksmith Shop'; GERS="c0d4f175-e0aa-480c-b940-9891e0f04757"
ANG=70.1; EAVE=5.6; TOTAL=8.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.40, 0.42, 0.45]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.1011714, 43.89649765)
FOOTPRINTS=[
 {'gersId': 'c0d4f175-e0aa-480c-b940-9891e0f04757', 'version': 1, 'outline': [[-73.1011504, 43.8964309], [-73.1010964, 43.8965389], [-73.1011924, 43.8965639], [-73.1012464, 43.8964569], [-73.1011504, 43.8964309]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008cfe863f794652c0da4f6b3fbef2454093ef085d784652c0c18b63c9c1f24540a426b0ef794652c019a31a9bc2f245409d352ed27a4652c003e38519bff245408cfe863f794652c0da4f6b3fbef24540",-73.1011714,43.89649765)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-6.4,1.5,-4.1,4.1,0,5.6)
    s.roof_gable(-6.4,1.5,-4.1,4.1,5.6,8.2,axis='v')
    s.walls(1.5,6.3,-3.2,3.2,0,3.9)
    s.roof_gable(1.5,6.3,-3.2,3.2,3.9,6.0,axis='v')
    # identity/openings
    W(((-6.4,-4.1),(1.5,-4.1)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((1.5,4.1),(-6.4,4.1)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((-6.4,4.1),(-6.4,-4.1)),[0.10, 0.90],0.85,1.2,2.8,'rect')
    W(((1.5,-4.1),(1.5,4.1)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-6.4,-4.1),(1.5,-4.1)),[0.167, 0.5, 0.833],1.22,3.9,5.3,'rect')
    W(((1.5,4.1),(-6.4,4.1)),[0.167, 0.5, 0.833],1.22,3.9,5.3,'rect')
    W(((-6.4,4.1),(-6.4,-4.1)),[0.25, 0.75],1.22,3.9,5.3,'rect')
    W(((1.5,-4.1),(1.5,4.1)),[0.25, 0.75],1.22,3.9,5.3,'rect')
    W(((1.5,-3.2),(6.3,-3.2)),[0.25, 0.75],1.22,1.0,2.7,'rect')
    W(((6.3,3.2),(1.5,3.2)),[0.25, 0.75],1.22,1.0,2.7,'rect')
    W(((1.5,3.2),(1.5,-3.2)),[0.25, 0.75],1.22,1.0,2.7,'rect')
    W(((6.3,-3.2),(6.3,3.2)),[0.25, 0.75],1.22,1.0,2.7,'rect')
    s.win(((-6.4,-4.1),(-6.4,4.1)),0.5,3.1,0.12,3.55,'door')
    s.chimney(-5.2,-2.8,6.2,8.9,w=0.80,mat='wall')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-6.4,1.5,-4.1,4.1,0,0.5,mat='trim',off=0.07)
    s.box(-6.75,-6.35,-1.85,1.85,3.55,3.9,mat='trim'); s.win(((6.3,-3.2),(6.3,3.2)),0.5,1.2,0.15,2.7,'door')
    s.band(1.5,6.3,-3.2,3.2,0,0.5,mat='trim',off=0.07); s.band(-6.4,1.5,-4.1,4.1,5.25,5.6,mat='trim',off=0.10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 8.2m from 2 stories; Overture height 6.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
