#!/usr/bin/env python3
"""Valley Queen Mill (84001880), West Warwick, Kent County, RI.
Evidence: Valley Queen Mill: long primarily five-story L-shaped granite ashlar, almost flat gable roof, west front dominated by very tall stone stair tower steep slate hipped roof/belfry louvers/copper cresting/finial/triangular dormer, south ell east along Providence St (3-story flat roof), rambling 1-story rear additions, east square toilet/elevator tower, 9/9 sash regularly spaced, stone belt course at roof, bracketed cornice. Early mill 22 bays + 9-bay south extension =31 bays. Photos PDF contains caption pages only (no photo images) - text-only for form.
Match: Chosen 222b7041 score38.9 dist1.1m area1958.5, L-plan 90m main + 27m south ell converges with 31-bay text. Rejected 453d5de8 (783.8m2 overlapping part), 2963616d (1238.3m2 E part), 4c4ed4a0 (200.9m2). Identity: confident, merged complex incl. rear additions/office excluded.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 28 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="84001880"; NAME="Valley Queen Mill"; GERS="222b7041-f485-4152-a89a-d1791f5c9c44"
ANG=28; EAVE=17.5; TOTAL=24.5
WALL=[0.46, 0.47, 0.48]; ROOF=[0.27, 0.27, 0.29]; ACCENT=[0.36, 0.36, 0.37]; TEXTURE="ashlar"
ANCHOR=(-71.51191391, 41.71459639)
FOOTPRINTS=[
 {'gersId': '222b7041-f485-4152-a89a-d1791f5c9c44', 'version': 1, 'outline': [[-71.5121151, 41.7149529], [-71.5123062, 41.7148774], [-71.5122392, 41.7147828], [-71.5122089, 41.7147948], [-71.5120851, 41.7146202], [-71.5121655, 41.7145884], [-71.512125, 41.7145312], [-71.5120495, 41.7145611], [-71.5117702, 41.7141671], [-71.5113239, 41.7143434], [-71.5114241, 41.7144848], [-71.5115378, 41.71444], [-71.5117067, 41.7143732], [-71.511875, 41.7146107], [-71.5118184, 41.7146331], [-71.5118656, 41.7146996], [-71.5119202, 41.714678], [-71.5121151, 41.7149529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000120000006b92697ec6e051c016d79d9383db44406fa2f19fc9e051c023d3461a81db4440abeeec86c8e051c025dfb6007edb4440178ed607c8e051c0e9ac60657edb444035519500c6e051c0ce07baac78db4440ed28ce51c7e051c0ec0cf8a177db4440b29defa7c6e051c05ffc23c275db4440b91b446bc5e051c034bff5bc76db44405004ccd7c0e051c08830d9d369db4440710ae187b9e051c0858ec29a6fdb4440b8f8252cbbe051c09bbee83c74db4440bd6a0a09bde051c0257a19c572db4440396975cdbfe051c0c691bd9470db4440f6285c8fc2e051c093ef085d78db44406d5ff6a1c1e051c0ce91f01879db4440a2fcee67c2e051c06e3bc8467bdb44405b4af14cc3e051c0d99596917adb44406b92697ec6e051c016d79d9383db4440",-71.51191391,41.71459639)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: 5-story main block, south ell, west stair tower, rear additions
    # stage-5 main west wall stepped to footprint
    s.walls(-11.7,3.7,-47.5,1.8,0,17.5); s.roof_gable(-11.7,3.7,-47.5,1.8,17.5,19.1,axis="v",over=0.4)
    s.walls(-11.3,3.7,1.8,30.9,0,17.5); s.roof_gable(-11.3,3.7,1.8,30.9,17.5,19.1,axis="v",over=0.4)
    s.walls(-14.2,3.7,30.9,42.7,0,17.5); s.roof_gable(-14.2,3.7,30.9,42.7,17.5,19.3,axis="v",over=0.4)
    s.walls(3.6,30.2,-47.7,-29.9,0,11.5); s.box(3.4,30.4,-47.9,-29.7,11.5,12.0,mat="roof")
    s.walls(-18.9,-11.3,1.9,9.0,0,21.0); s.roof_hip(-18.9,-11.3,1.9,9.0,21.0,24.5,2.6)
    s.walls(3.6,8.9,-0.1,8.2,0,17.5); s.box(3.4,9.1,-0.3,8.4,17.5,18.0,mat="roof")
    # stage-5: invented east rear addition removed (outside footprint)
    # STAGE2
    for i in range(31):
        v=-45.8+i*2.9
        if 0.5<v<10.5: continue
        uw=-14.2 if v>30.9 else (-11.3 if v>1.8 else -11.7)
        for f in range(5):
            h0=1.4+f*3.35; s.win(((uw,-47.5),(uw,42.7)),(v+47.5)/90.2,1.25,h0,h0+2.2,mat="roof")
            if v>-29.9: s.win(((3.7,42.7),(3.7,-47.5)),(v+47.5)/90.2,1.25,h0,h0+2.2,mat="roof")
    for i in range(9):
        u=6.5+i*2.9
        for f in range(3):
            h0=1.4+f*3.5; s.win(((3.6,-47.7),(30.2,-47.7)),(u-3.6)/26.6,1.25,h0,h0+2.2,mat="roof"); s.win(((30.2,-29.9),(3.6,-29.9)),(u-3.6)/26.6,1.25,h0,h0+2.2,mat="roof")
    for f in range(5):
        h0=1.2+f*3.5; s.win(((-18.9,1.9),(-18.9,9.0)),0.5,1.7,h0,h0+2.3,"door" if f==0 else "rect",mat="roof")
    s.win(((-18.9,1.9),(-18.9,9.0)),0.5,1.6,18.2,20.6,"arch",mat="roof")
    for f in range(5):
        h0=1.2+f*3.5
        for u in (-16.8,-13.4):
            s.win(((-18.9,1.9),(-11.3,1.9)),(u+18.9)/7.6,1.0,h0,h0+2.2,mat="roof")
            s.win(((-11.3,9.0),(-18.9,9.0)),(u+18.9)/7.6,1.0,h0,h0+2.2,mat="roof")
    s.dormer(-18.2,5.45,"W",21.4,w=1.3,h=1.5,depth=1.4)
    s.cone(-15.1,5.45,0.22,24.4,25.6,mat="accent",seg=8)
    # STAGE3
    for (a,b,c,d) in [(-11.7,3.7,-47.5,1.8),(-11.3,3.7,1.8,30.9),(-14.2,3.7,30.9,42.7)]:
        s.band(a,b,c,d,16.9,17.55,mat="trim",off=0.14); s.band(a,b,c,d,0,1.0,mat="accent",off=0.1)
    s.band(-18.9,-11.3,1.9,9.0,20.5,21.05,mat="trim",off=0.16)
    s.brackets(((-18.9,1.9),(-18.9,9.0)),20.5,n=7); s.brackets(((-11.7,-47.5),(-11.7,1.8)),16.9,n=16); s.brackets(((-14.2,30.9),(-14.2,42.7)),16.9,n=5)
    # stage-5 end walls, ell end, toilet tower fenestration
    for f in range(5):
        h0=1.4+f*3.35
        for u in (-10.5,-5.25,0.0): s.win(((-14.2,42.7),(3.7,42.7)),(u+14.2)/17.9,1.25,h0,h0+2.2,mat="roof")
        for u in (-8.0,-4.0,0.0): s.win(((3.7,-47.5),(-11.7,-47.5)),(u+11.7)/15.4,1.25,h0,h0+2.2,mat="roof")
        s.win(((8.9,-0.1),(8.9,8.2)),0.5,1.1,h0,h0+2.2,mat="roof")
        s.win(((3.6,-0.1),(8.9,-0.1)),0.5,1.1,h0,h0+2.2,mat="roof")
        s.win(((8.9,8.2),(3.6,8.2)),0.5,1.1,h0,h0+2.2,mat="roof")
    for f in range(3):
        h0=1.4+f*3.5
        for v in (-44.0,-38.8,-33.6): s.win(((30.2,-47.7),(30.2,-29.9)),(v+47.7)/17.8,1.25,h0,h0+2.2,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 17.5m (5 stories) tower top 24.5m from text proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
