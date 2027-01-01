#!/usr/bin/env python3
"""Dawson County Courthouse (80001010), Courthouse Sq., Dawsonville.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1850s Carpenter-style courthouse, contract 50x36ft (15.2x11m), plain gabled roof, cross plan (1958 addition closed one arm), 9/9 windows, transomed double doorway, four interior chimneys, red brick painted cream in 1977. Text + small survey photo viewed.
MATCH: Named 'Dawson County Historic Courthouse' score70.5 dist5.6m area290 (includes 1958 addition); modern courthouse 141m rejected. GERS 0dabae64-604b-4652-831d-ecbc4d78878e v3 score 70.5 dist 5.6m area 290.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.5deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001010"; NAME='Dawson County Courthouse'; GERS="0dabae64-604b-4652-831d-ecbc4d78878e"
ANG=-1.5; EAVE=6.6; TOTAL=9.2
U0,U1,V0,V1=-8,8,-5.5,5.5
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.3, 0.32, 0.35, 1]; TEXTURE="brick"
ANCHOR=(-84.11905257,34.42129450)
FOOTPRINTS=[{'gersId': '0dabae64-604b-4652-831d-ecbc4d78878e', 'version': 3, 'outline': [[-84.1191568, 34.421353], [-84.1191614, 34.4212413], [-84.1190968, 34.4212394], [-84.1189054, 34.4212352], [-84.1189018, 34.421347], [-84.1190932, 34.4213511], [-84.1191568, 34.421353]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000025c6d743a00755c0278925e5ee35414084fc2257a00755c0bd9c233ceb354140ba432f489f0755c0b164332ceb354140571465259c0755c046f6f708eb354140e09b4b169c0755c044a2d0b2ee35414043cb15399f0755c01b5135d5ee35414025c6d743a00755c0278925e5ee354140",-84.11905257,34.42129450)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(U1,U1+4.5,-4,4,0,5.6)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45); s.roof_gable(U1,U1+4.5,-4,4,5.6,7.4,axis='u',over=0.3)
    # Stage 5 fix: one regular 9/9 sash module, same size/height on every
    # elevation incl. gable end and 1958 addition; transomed double doorway.
    for t in (0.13,0.315,0.685,0.87):
        s.win(F,t,1.25,1.0,3.3); s.win(F,t,1.25,4.1,6.2)
        s.win(Bk,t,1.25,1.0,3.3); s.win(Bk,t,1.25,4.1,6.2)
    s.win(F,0.5,1.25,4.1,6.2); s.win(Bk,0.5,1.25,1.0,3.3); s.win(Bk,0.5,1.25,4.1,6.2)
    s.win(F,0.5,2.0,0.2,3.15,'door'); s.win(F,0.5,2.0,3.2,3.75)
    for t in (0.28,0.72):
        s.win(Lf,t,1.25,1.0,3.3); s.win(Lf,t,1.25,4.1,6.2)
        s.win(((U1+4.5,-4),(U1+4.5,4)),t,1.25,1.0,3.3)
        s.win(((U1+4.5,-4),(U1+4.5,4)),t,1.25,4.1,5.4)
    for seg in (((U1,V1),(U1+4.5,V1-1.5)),((U1+4.5,V0+1.5),(U1,V0))):
        s.win(seg,0.5,1.25,1.0,3.3)
    s.band(U0,U1,V0,V1,6.3,6.6,mat='trim',off=0.08)
    for u,v in ((-5,-3),(5,-3),(-5,3),(5,3)): s.chimney(u,v,7.6,9.4,0.75)
    s.box(-1.4,1.4,V1,V1+1.0,3.55,3.75,mat='trim')
    for u in (-1.2,1.2): s.column(u,V1+0.85,0,3.55,0.11)
    s.steps(F,0.5,w=2.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from nomination form, photo proportion and footprint scale; Overture height 5.325948715209961 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
