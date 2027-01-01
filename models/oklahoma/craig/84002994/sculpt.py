#!/usr/bin/env python3
"""Craig County Courthouse (84002994), 214 W. Canadian Ave., Vinita.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). Three-story red brick rectangular courthouse, central front projection delineated by four large light concrete Doric columns from above first story to entablature, brick pilasters framing central windows, light cornice/water table, central doorway with stone cornice on curved brackets, flat roof with parapet/balustrade, landscaped square. Photo 1 viewed (front facing NW).
MATCH: Chosen 38a9e6cb score36.2 dist3.8m area812.5m2, huge margin over next 355m away; footprint notch SE approximated, main block modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -20.7..15.7m at -25deg, v -12.4..14.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002994"; NAME="Craig County Courthouse"; GERS="38a9e6cb-d5e2-4035-8d0b-bf20a6966348"
ANG=-25; EAVE=11.5; TOTAL=13.2; U0=-20.7; U1=15.7; V0=-12.4; V1=14.0
WALL=[0.48, 0.2, 0.16, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.15828090,36.63741393)
FOOTPRINTS=[
 {'gersId': '38a9e6cb-d5e2-4035-8d0b-bf20a6966348', 'version': 4, 'outline': [[-95.1582773, 36.6372893], [-95.1581732, 36.6372636], [-95.158071, 36.6375299], [-95.1584201, 36.6376162], [-95.1584944, 36.6374226], [-95.1582494, 36.637362], [-95.1582773, 36.6372893]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bfcc1c3721ca57c09dcb1eb292514240a2467c821fca57c0327788da915142408cdcd3d51dca57c06f5c6b949a514240dc210f8e23ca57c02c335b689d5142405826b2c524ca57c09b5d521097514240256717c220ca57c049dbf81395514240bfcc1c3721ca57c09dcb1eb292514240",-95.15828090,36.63741393)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,TOTAL-0.6,mat='roof'); s.band(U0,U1,V0,V1,TOTAL-0.6,TOTAL,mat='trim',off=0.12)
    # Stage 2: openings/features
    F=((U0,V1),(U1,V1))
    for fl,(h0,h1) in enumerate(((1.2,3.2),(4.6,7.2),(8.2,10.6))):
        for t in (0.08,0.20,0.38,0.50,0.62,0.80,0.92): s.win(F,t,1.5,h0,h1)
    s.win(F,0.5,2.0,0.2,3.4,'door')
    for seg in (((U0,V0),(U0,V1)),((U1,V1),(U1,V0)),((U1,V0),(U0,V0))):
        for t in (0.15,0.35,0.55,0.75,0.92):
            for h0,h1 in ((1.2,3.2),(4.6,7.2),(8.2,10.6)): s.win(seg,t,1.3,h0,h1)
    # Stage 3: materials/refinement
    s.box(-8,3,V1,V1+0.7,0,EAVE,mat='wall')
    for u in (-6.5,-3.5,-0.5,2.0): s.column(u,V1+0.95,3.6,11.2,0.42,mat='trim')
    s.box(-8.4,3.4,V1+0.5,V1+1.25,11.2,11.7,mat='trim'); s.band(U0,U1,V0,V1,3.45,3.75,mat='trim',off=0.09); s.band(U0,U1,V0,V1,10.9,11.5,mat='trim',off=0.14)
    s.box(-4.2,-0.8,V1+0.7,V1+1.15,3.35,3.65,mat='trim'); s.steps(F,0.43,w=3.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 13.2m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
