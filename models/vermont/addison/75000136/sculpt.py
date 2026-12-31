#!/usr/bin/env python3
"""Old Stone Blacksmith Shop (75000136), Cornwall, Addison County, VT.
Evidence: Old Stone Blacksmith Shop: rectangular 30x19ft, 1-story, 6.5ft eaves, gable roof ridge parallel to road, irregular limestone blocks random coursing (Sec.7).
Evidence: Gable-end openings, narrow horizontal windows, strap-hinged door, wood casement; sashes removed at nomination.
Match: reassigned: top candidate dce323b2 10.8m2 is a shed; chosen 6f510b26 56m2 11m matches documented 30x19ft. Chosen 6f510b26-90b9-4cb1-bb59-098419dc5e55 score 29.0 dist 11.0m.
Footprint problem: none for chosen footprint; nearest tiny footprint rejected
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 82.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="75000136"; NAME='Old Stone Blacksmith Shop'; GERS="6f510b26-90b9-4cb1-bb59-098419dc5e55"
ANG=82.1; EAVE=2.6; TOTAL=3.9
WALL=[0.71, 0.68, 0.61]; ROOF=[0.42, 0.40, 0.38]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="stone"
ANCHOR=(-73.20516599999999, 43.9774234)
FOOTPRINTS=[
 {'gersId': '6f510b26-90b9-4cb1-bb59-098419dc5e55', 'version': 2, 'outline': [[-73.2051208, 43.977461], [-73.2051954, 43.9774684], [-73.2052112, 43.9773858], [-73.2051366, 43.9773784], [-73.2051208, 43.977461]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000aeeefdb2204d52c0c70e2a711dfd45408912e3eb214d52c0cd6f3daf1dfd45407731282e224d52c0934957fa1afd45409c0d43f5204d52c08de843bc1afd4540aeeefdb2204d52c0c70e2a711dfd4540",-73.20516599999999,43.9774234)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-4.6,4.6,-3.0,3.0,0,2.1)
    s.roof_gable(-4.6,4.6,-3.0,3.0,2.1,3.9,axis='u')
    # identity/openings
    W(((-4.6,-3.0),(4.6,-3.0)),[0.28, 0.72],1.45,1.25,1.75,'rect')
    W(((4.6,3.0),(-4.6,3.0)),[0.28, 0.72],1.45,1.25,1.75,'rect')
    W(((-4.6,3.0),(-4.6,-3.0)),[0.5],0.85,1.1,1.9,'rect')
    s.win(((4.6,-3.0),(4.6,3.0)),0.5,1.15,0.08,2.0,'door')
    s.win(((4.6,-3.0),(4.6,3.0)),0.5,0.75,2.65,3.35); s.win(((-4.6,3.0),(-4.6,-3.0)),0.5,0.75,2.65,3.35)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-4.6,4.6,-3.0,3.0,0,0.4,mat='trim',off=0.07)
    for h in (0.55,1.15,1.75): s.box(4.58,4.78,-0.62,0.62,h,h+0.11,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.6m (documented 6.5ft walls + foundation)/ridge 4.6m; Overture height 2.85m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
