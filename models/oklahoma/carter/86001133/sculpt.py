#!/usr/bin/env python3
"""Johnson Home (86001133), 400 Country Club Rd., Ardmore.
Evidence: Johnson Home: one-story U-shaped coursed ashlar granite, multi-level Spanish red-tile low cross-hipped roof, arched doors/windows, entry pavilion French doors fanlight, arcaded porches/patios granite columns, balustraded front porch granite staircase/urn cornerstones, porte-cochere wing. Photos viewed.
MATCH: Score 90.0 point-in-footprint margin 89.4, 533m2 incl U courtyard/porches. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.8m at 57.1deg, v depth 27.7m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001133"; NAME='Johnson Home'; GERS="de5be771-1aa3-4d6c-a3b2-2cc5c8eb739b"
ANG=57.05; EAVE=4.2; TOTAL=6.2; W=24.83; D=27.68
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-97.13487573,34.21504519)
FOOTPRINTS=[{'gersId': 'de5be771-1aa3-4d6c-a3b2-2cc5c8eb739b', 'version': 4, 'outline': [[-97.1348397, 34.2149236], [-97.1347892, 34.2148968], [-97.1346629, 34.2150591], [-97.1347464, 34.2151035], [-97.1348007, 34.2150337], [-97.1348455, 34.2150575], [-97.1347839, 34.2151367], [-97.13487, 34.2151825], [-97.13492, 34.2151182], [-97.1349591, 34.215139], [-97.1350048, 34.2150802], [-97.1349745, 34.2150641], [-97.135002, 34.2150288], [-97.1349686, 34.215011], [-97.1349918, 34.2149812], [-97.1348525, 34.2149071], [-97.1348397, 34.2149236]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000f56cb136a14858c0bd91d49d821b4140a876e162a04858c0ed0104bd811b414002df23519e4858c0859a7c0e871b41403d505daf9f4858c0a8e0f082881b4140967e1d93a04858c0d9846a39861b4140d120054fa14858c038a11001871b4140c0a1a64ca04858c0ae557199891b41408acdc7b5a14858c0f415a4198b1b4140e2e47e87a24858c01fe340fe881b41400c337e2ba34858c00d8cbcac891b414065332ceba34858c032827cbf871b4140d0d2156ca34858c097056e38871b414041b96ddfa34858c05cd94f10861b414029bf5653a34858c0dfa3fe7a851b41409a8ea5b4a34858c09ea00381841b41402a52616ca14858c0cf166b13821b4140f56cb136a14858c0bd91d49d821b4140",-97.13487573,34.21504519)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.95,over=0.4)
    # Stage 2: openings/features
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        if abs(t-0.5)>0.08 or 1.1>3.5: s.win(F,t,1.15,1.1,3.3,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,1.1,3.3,'arch'); s.win(Rt,t,1.0,1.1,3.3,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.0,1.1,3.3,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-W2+1,-W2*0.45,0,W2*0.45,W2-1): s.column(u,D2+1.8,0.4,3.5,0.16)
    s.box(-W2,W2,D2,D2+2.0,3.5,3.75,mat='roof')
    s.rail(((-W2,D2+1.9),(W2,D2+1.9)),0.45,1.3,n=18)
    s.steps(F,0.5,w=3.2,top=0.5,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
