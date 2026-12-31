#!/usr/bin/env python3
"""Union Meeting House (07001345), Burke, Caledonia County, VT.
Evidence: 1.5-story 3x5-bay Federal meeting house (1825-26), 40x55ft rectangular plan, front gable roof, white clapboards, green asphalt shingles, granite foundation (Section 7).
Evidence: Front: matching 6-panel doors, centred Palladian window with fanlight, matching fanlights over doors, raised wood deck; sides five tall 20/20 windows, rear three + round gable window, brick chimney.
Evidence: 1859 three-stage bell tower straddling front ridge: square base, louvered bell chamber with Doric corner columns, eight-sided spire and weathervane.
Match: confident (name-sim 1.00, 14.9m). Chosen 959bf10f-50f9-4346-a2b3-25d73de2e4a1 score 50.1 dist 14.9m.
Footprint problem: none: rectangular footprint 17.0x13.4m vs documented 55x40ft (16.8x12.2m), modelled to footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 44.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="07001345"; NAME='Union Meeting House'; GERS="959bf10f-50f9-4346-a2b3-25d73de2e4a1"
ANG=44.5; EAVE=5.6; TOTAL=16.5
WALL=[0.94, 0.93, 0.9]; ROOF=[0.3, 0.38, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.94818605, 44.62205985)
FOOTPRINTS=[
 {'gersId': '959bf10f-50f9-4346-a2b3-25d73de2e4a1', 'version': 1, 'outline': [[-71.9480501, 44.6220705], [-71.9481696, 44.6221565], [-71.948322, 44.6220492], [-71.9482025, 44.6219632], [-71.9480501, 44.6220705]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d9e53daacfc51c037a79201a04f4640eec38bcfaefc51c0363ffed2a24f4640f304c24eb1fc51c06140e54e9f4f464011df8959affc51c063a8797d9c4f46400d9e53daacfc51c037a79201a04f4640",-71.94818605,44.62205985)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.5,8.5,-6.7,6.7,0,5.6)
    s.roof_gable(-8.5,8.5,-6.7,6.7,5.6,9.2,axis='u')
    # stage-2 identity/openings
    W(((-8.5,-6.7),(8.5,-6.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,4.6)
    W(((8.5,6.7),(-8.5,6.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,4.6)
    W(((-8.5,6.7),(-8.5,-6.7)),[0.167, 0.5, 0.833],1.05,1.4,4.6)
    W(((8.5,-6.7),(8.5,6.7)),[0.167, 0.5, 0.833],1.05,1.4,4.6)
    for t in (0.28,0.72): s.win(((8.5,-6.7),(8.5,6.7)),t,1.1,0.3,2.9,'door')
    s.win(((8.5,-6.7),(8.5,6.7)),0.5,2.2,2.6,5.2,'arch')
    for t in (0.28,0.72): s.win(((8.5,-6.7),(8.5,6.7)),t,1.2,3.6,5.2,'arch')
    s.win(((-8.5,-6.7),(-8.5,6.7)),0.5,1.3,5.8,7.4,'disc')
    s.box(8.5,10.1,-5.5,5.5,0,0.55,mat='trim')
    s.box(5.2,8.2,-1.6,1.6,7.6,10.6,mat='wall'); s.box(5.5,7.9,-1.35,1.35,10.6,13.0,mat='wall')
    for v in (-1.35,1.35): s.win(((7.9,-1.35),(7.9,1.35)),0.5,1.1,11.0,12.7,'arch')
    s.cone(6.7,0,1.9,13.0,16.5,seg=8)
    # stage-3 materials/refinement
    s.chimney(-7.6,0,8.2,10.2,w=0.8,mat='accent')
    s.band(-8.5,8.5,-6.7,6.7,5.2,5.6,mat='trim',off=0.1)
    s.steps(((8.5,-6.7),(8.5,6.7)),0.28,w=1.8,top=0.55,n=3); s.steps(((8.5,-6.7),(8.5,6.7)),0.72,w=1.8,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/ridge 9.2m, spire to 16.5m from photos; Overture height 9.7m is ridge-scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
