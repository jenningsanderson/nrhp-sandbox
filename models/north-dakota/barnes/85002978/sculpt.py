#!/usr/bin/env python3
"""Barnes County Courthouse, 491 Second Ave. NW, Valley City.
Evidence: Barnes County Courthouse, 491 Second Ave NW, Valley City. Section 7 + Photo 1 (from south): large three-story + basement, brick/tile, Indiana limestone facing, 125ft composition, central portico columns/pediment over south entry, balustrade above cornice, three-part horizontal composition, regular windows (glass block replacements), flat roof. Footprint named exact 38x31m with south portico projection.
Match: certain: point-in, Overture name Barnes County Courthouse, score 115. GERS 992c6c0d-5140-4e45-b8d5-ebfc2baa5b53 v2, score 115.0, 0.0m from NRHP point, 1057.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.00551630714286, 46.927177907142855), never the NRHP point. Frame u at 2deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='85002978'; NAME='Barnes County Courthouse'; GERS='992c6c0d-5140-4e45-b8d5-ebfc2baa5b53'
ANG=2; EAVE=14.5; TOTAL=16.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.22, 0.26, 0.32, 1]; TEXTURE='ashlar'
ANCHOR=(-98.00551630714286,46.927177907142855)
FOOTPRINTS=[
 {"gersId": '992c6c0d-5140-4e45-b8d5-ebfc2baa5b53', "version": 2, "outline": [[-98.0055799, 46.9270748], [-98.0055796, 46.9270641], [-98.0055639, 46.9270643], [-98.0054446, 46.9270659], [-98.0054391, 46.927066], [-98.0054394, 46.9270767], [-98.0052642, 46.9270791], [-98.005271, 46.9273142], [-98.0054237, 46.9273121], [-98.0054246, 46.9273436], [-98.0056355, 46.9273408], [-98.0056346, 46.9273092], [-98.0057675, 46.9273075], [-98.0057607, 46.9270724], [-98.0055799, 46.9270748]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000f500cc6b5b8058c00e791563aa76474096e1896a5b8058c0d9655309aa7647407222b0285b8058c002e5000baa76474026bc4e34598058c050de6c18aa764740a9273d1d598058c0e59d4319aa76474008477f1e598058c01ab10573aa764740bcb5a73f568058c00ea72787aa76474080272d5c568058c0e60e513bb2764740e487a5dc588058c0b157b329b276474002e66be0588058c0d413f131b3764740950c00555c8058c08d1f741ab376474077ae39515c8058c0d5a35f11b27647404df8a57e5e8058c0f2ea1c03b2764740888620625e8058c01a83f34eaa764740f500cc6b5b8058c00e791563aa764740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-19,19,-11,15,0,14.5)
    s.box(-19,19,-11,15,14.5,14.75,mat="roof")
    s.walls(-5.5,5.5,-12.6,-11,0,15.0)
    s.roof_gable(-5.5,5.5,-12.6,-11,15.0,16.6,axis="v",over=0.3)
    s.walls(-8.5,7.5,15,18.3,0,12.5)

def identity(s):
    for seg in [((-19,-11),(19,-11)),((19,15),(-19,15))]:
        row(s,seg,[0.09,0.2,0.31,0.69,0.8,0.91],1.5,2.0,5.2)
        row(s,seg,[0.09,0.2,0.31,0.69,0.8,0.91],1.5,6.4,9.8)
        row(s,seg,[0.09,0.2,0.31,0.69,0.8,0.91],1.5,10.8,13.8)
    s.win(((-5.5,-12.6),(5.5,-12.6)),0.5,2.6,0.5,5.4,"door")
    row(s,((-5.5,-12.6),(5.5,-12.6)),[0.22,0.5,0.78],1.5,7.0,10.6)
    for seg in [((19,-11),(19,15)),((-19,15),(-19,-11))]:
        row(s,seg,[0.25,0.5,0.75],1.5,6.4,9.8)
        row(s,seg,[0.25,0.5,0.75],1.5,10.8,13.8)

def finish(s):
    s.band(-19,19,-11,15,13.9,14.55,mat="trim",off=0.16)
    s.band(-19,19,-11,15,5.7,6.05,mat="trim",off=0.1)
    for u in (-4.2,-1.4,1.4,4.2): s.column(u,-13.3,0.7,14.8,0.42)
    s.rail(((-19,-11.25),(19,-11.25)),14.75,15.6,n=25)
    s.steps(((-5.5,-12.6),(5.5,-12.6)),0.5,w=5.0,top=0.8,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/cornice 14.5m three stories + basement, pediment 16m; Overture height 12.77m corroborates.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
