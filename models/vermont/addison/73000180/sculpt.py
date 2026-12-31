#!/usr/bin/env python3
"""Ripton Community House (73000180), Ripton, Addison County, VT.
Evidence: Ripton Community House: large 1-story 40x50ft, stone block foundation, narrow clapboards, asphalt gable roof, two-tier tower with louvered openings (Sec.7).
Evidence: Main south elevation divided by four pilasters framing recessed entrance portal with columns; 1-story rectangular side entrances; moulded pediment.
Evidence: Four large 12/12 triple-hung windows.
Match: confident (named Ripton Community House, score 43.2, 21.8m). Chosen 332220bb-575f-4ba7-8318-a8ce351d85d7 score 43.2 dist 21.8m.
Footprint problem: none; footprint 17.6x13.2m vs documented 50x40ft
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -74.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="73000180"; NAME='Ripton Community House'; GERS="332220bb-575f-4ba7-8318-a8ce351d85d7"
ANG=-74.5; EAVE=5.2; TOTAL=15.4
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.03716575, 43.975078975)
FOOTPRINTS=[
 {'gersId': '332220bb-575f-4ba7-8318-a8ce351d85d7', 'version': 1, 'outline': [[-73.037274, 43.9751398], [-73.0372156, 43.9749869], [-73.0370575, 43.9750181], [-73.0371159, 43.9751711], [-73.037274, 43.9751398]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006ebf7cb2624252c095038761d1fc4540aa398abd614252c0a3c3e85eccfc454094a46b265f4252c00841a264cdfc4540582a5e1b604252c08e401768d2fc45406ebf7cb2624252c095038761d1fc4540",-73.03716575,43.975078975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-8.8,8.8,-6.6,6.6,0,5.2)
    s.roof_gable(-8.8,8.8,-6.6,6.6,5.2,8.6,axis='u')
    # identity/openings
    W(((-8.8,-6.6),(8.8,-6.6)),[0.125, 0.375, 0.625, 0.875],1.50,0.9,4.7,'rect')
    W(((8.8,6.6),(-8.8,6.6)),[0.125, 0.375, 0.625, 0.875],1.22,1.2,4.4,'rect')
    W(((-8.8,6.6),(-8.8,-6.6)),[0.167, 0.5, 0.833],1.22,1.2,4.4,'rect')
    W(((8.8,-6.6),(8.8,6.6)),[0.167, 0.5, 0.833],1.22,1.2,4.4,'rect')
    s.win(((-8.8,-6.6),(8.8,-6.6)),0.5,1.85,0.15,3.4,'door')
    for u in (-7.5,-2.5,2.5,7.5): s.box(u-0.38,u+0.38,-6.95,-6.3,0,5.2,mat='trim')
    s.box(-2.5,2.5,-7.9,-6.5,4.55,5.15,mat='trim'); s.pyramid(0,-7.2,2.7,0.85,5.15,6.15,mat='wall')
    for u in (-1.9,1.9): s.column(u,-7.65,0,4.55,r=0.29)
    s.box(-1.6,1.6,-1.6,1.6,8.1,10.8,mat='wall'); s.box(-1.25,1.25,-1.25,1.25,10.8,12.9,mat='wall')
    for seg in [((-1.6,-1.6),(1.6,-1.6)),((1.6,1.6),(-1.6,1.6)),((-1.6,1.6),(-1.6,-1.6)),((1.6,-1.6),(1.6,1.6))]: s.win(seg,0.5,1.5,8.7,10.4,'arch')
    for seg in [((-1.25,-1.25),(1.25,-1.25)),((1.25,1.25),(-1.25,1.25)),((-1.25,1.25),(-1.25,-1.25)),((1.25,-1.25),(1.25,1.25))]: s.win(seg,0.5,1.2,11.2,12.55,'arch')
    s.band(-1.4,1.4,-1.4,1.4,12.75,13.05,mat='trim',off=0.10); s.cone(0,0,1.45,13.05,14.3,mat='roof',seg=8); s.cone(0,0,0.85,14.3,15.4,mat='roof',seg=8)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-8.8,8.8,-6.6,6.6,4.75,5.2,mat='trim',off=0.12); s.band(-8.8,8.8,-6.6,6.6,0,0.6,mat='trim',off=0.07)
    for u in (-8.8,8.8):
        s.box(u-0.7 if u<0 else u,u if u<0 else u+0.7,-1.6,1.6,0,3.2,mat='wall')
    s.win(((-9.5,-1.6),(-9.5,1.6)),0.5,1.1,0.15,2.8,'door'); s.win(((9.5,1.6),(9.5,-1.6)),0.5,1.1,0.15,2.8,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/ridge 8.6m/tower 13.2m; Overture height 10.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
