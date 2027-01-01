#!/usr/bin/env python3
"""Fannin County Courthouse (95000716), Jct. of W. Main and Summit Sts., Blue Ridge.
Evidence: 1937 PWA two-story brick Neoclassical Revival courthouse with basement, side-gabled raised-seam metal roof, prominent cornice and finials, symmetrical facade, front-gabled pedimented portico on four round fluted plain-capital columns plus two pilasters, recessed double-door entrance with leaded transom, 6/6 windows (flat-arched lintels, decorative panels, brick beltcourse below first floor), 3/1 basement windows. Three parts: front block 85x46.5 ft, central courtroom 51x60 ft, rear 59 ft wide; 26x29 ft NE one-story addition post-1976. Photos 1-2 viewed (portico front).
MATCH: score 90.0 point-in-footprint, named The Arts Center (historic courthouse reuse), margin 46.5; rejected 2214 m2 named Fannin County Courthouse 21.5 m NE as the modern courthouse - footprint 26x39 m matches nomination three-part dimensions. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -125deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000716"; NAME='Fannin County Courthouse'; GERS="1a73e8a5-ef73-46c9-9e43-ad97ce0e1673"
ANG=-125; EAVE=8.2; TOTAL=12.0
WALL=[0.43, 0.21, 0.15, 1]; ROOF=[0.55, 0.57, 0.59, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-84.32726504,34.86392234)
FOOTPRINTS=[
 {'gersId': '1a73e8a5-ef73-46c9-9e43-ad97ce0e1673', 'version': 2, 'outline': [[-84.3273238, 34.8640631], [-84.3274015, 34.8641096], [-84.3275204, 34.8639701], [-84.3274246, 34.8639186], [-84.3274175, 34.8639251], [-84.3273114, 34.8638649], [-84.327345, 34.8638257], [-84.3272193, 34.8637466], [-84.3271769, 34.8637981], [-84.3271574, 34.8637887], [-84.327076, 34.8638765], [-84.3270902, 34.8638867], [-84.3270477, 34.8639368], [-84.327184, 34.8640123], [-84.3272123, 34.8639825], [-84.3273326, 34.8640522], [-84.3273238, 34.8640631]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000f50c86dff21455c01717a29e996e414053ca6b25f41455c06f14b4249b6e414076b11f18f61455c0661c7e92966e4140fa394f86f41455c0fbb37ae2946e4140d6a88768f41455c0c6580119956e4140e9a683abf21455c0c7d40220936e414095607138f31455c0df782dd7916e4140ae073829f11455c0fe83a33f8f6e41406d606177f01455c068eca6ef906e41403e699725f01455c0c293cca0906e41409ed32cd0ee1455c038a45181936e4140e5f5bb0bef1455c085f9e1d6936e4140d9ee7959ee1455c0cbe7267b956e414091f12895f01455c0beeb7df4976e414055d6db0bf11455c07de882fa966e41408afa6e04f31455c0b8843243996e4140f50c86dff21455c01717a29e996e4140",-84.32726504,34.86392234)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.8,13.4,0.2,15.3,0,8.2); s.roof_gable(-12.8,13.4,0.2,15.3,8.2,11.0,axis='u',over=0.45)
    s.walls(-8.1,7.7,-13.3,0.2,0,9.0); s.roof_gable(-8.1,7.7,-13.3,0.2,9.0,12.0,axis='v',over=0.45)
    s.walls(-9.8,9.0,-22.1,-13.3,0,7.6); s.roof_gable(-9.8,9.0,-22.1,-13.3,7.6,10.2,axis='u',over=0.4)
    s.walls(7.7,13.0,-11.7,0.1,0,3.8); s.box(7.7,13.0,-11.7,0.1,3.8,4.1,mat='roof')  # NE addition
    # Openings/features
    F=((-12.8,15.3),(13.4,15.3))
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):
        s.win(F,t,1.15,1.5,4.0); s.win(F,t,1.15,4.9,7.3); s.win(F,t,0.95,0.25,1.05)
    s.win(F,0.5,1.9,0.7,3.9,'door')
    for seg in (((-12.8,15.3),(-12.8,0.2)),((13.4,0.2),(13.4,15.3))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.1,1.6,4.0); s.win(seg,t,1.1,4.9,7.3)
    for seg in (((-8.1,0.2),(-8.1,-13.3)),((7.7,-13.3),(7.7,0.2))):
        for t in (0.3,0.65): s.win(seg,t,1.3,2.2,7.6)
    Bk=((9.0,-22.1),(-9.8,-22.1))
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.15,1.6,4.0); s.win(Bk,t,1.15,4.9,7.0)
    # Materials/refinement
    s.box(-6.2,6.6,15.3,18.6,8.0,8.55,mat='trim')
    s.roof_gable(-6.2,6.6,15.3,18.6,8.55,10.7,axis='v',over=0.35,gable='trim')
    for u in (-5.2,-1.8,1.8,5.2): s.column(u,18.1,0.7,8.0,0.34)
    s.win(((-6.2,18.6),(6.6,18.6)),0.5,0.95,8.9,9.85,'disc')
    s.steps(F,0.5,w=4.6,top=0.7,n=4)
    s.band(-12.8,13.4,0.2,15.3,4.25,4.55,mat='trim',off=0.09)
    s.band(-12.8,13.4,0.2,15.3,7.75,8.2,mat='trim',off=0.12)
    # Stage 5 fix (j-ga10): finials seated on front-block cornice (eave 8.2), not floating at ridge height
    for u,v in ((-12.5,15.0),(13.1,15.0),(-12.5,0.5),(13.1,0.5)): s.box(u-0.18,u+0.18,v-0.18,v+0.18,8.2,8.55,mat='trim'); s.cone(u,v,0.22,8.55,9.35)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 12.0m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
