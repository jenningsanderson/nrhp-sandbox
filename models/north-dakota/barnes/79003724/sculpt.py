#!/usr/bin/env python3
"""Valley City Carnegie Library, 413 Central Ave., Valley City.
Evidence: Valley City Carnegie Library, 413 Central Ave. Section 7 + Photos (interior): Classical Revival brick, front portico white moulded-metal pediment/boxed bracketed cornice on four pink sandstone columns, fanlight over main entrance, radiating brick arch/pilasters, three 1/1 windows flanking entrance, plain windows on north/south wings, all roof gables pressed-metal pediment/cornice with laurel oval window/antefix, small metal cupola unifying four gables, raised basement. Nearest footprint huge merged block rejected; Overture-named Valley City Barnes County Public Library footprint 46.7m east chosen, cross-plan outline matches.
Match: reassignment: merged block rejected; named library footprint 46.7m, cross plan converges. GERS cfcf438a-9b0c-4dbd-817f-79f37d0bd092 v2, score 18.4, 46.7m from NRHP point, 496.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.0026775, 46.926542625), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='79003724'; NAME='Valley City Carnegie Library'; GERS='cfcf438a-9b0c-4dbd-817f-79f37d0bd092'
ANG=0; EAVE=6.8; TOTAL=10.5
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-98.0026775,46.926542625)
FOOTPRINTS=[
 {"gersId": 'cfcf438a-9b0c-4dbd-817f-79f37d0bd092', "version": 2, "outline": [[-98.002875, 46.9264932], [-98.0027964, 46.9264942], [-98.0027956, 46.9264642], [-98.0026479, 46.9264662], [-98.0026488, 46.9264962], [-98.0025977, 46.9264968], [-98.0025968, 46.9264669], [-98.0024477, 46.9264688], [-98.0024522, 46.9266277], [-98.0026013, 46.9266257], [-98.0026002, 46.9265853], [-98.0026513, 46.9265846], [-98.0026525, 46.926625], [-98.0028001, 46.926623], [-98.002799, 46.9265826], [-98.0028775, 46.9265816], [-98.002875, 46.9264932]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001100000077be9f1a2f8058c0b3fb445497764740faa2f3d02d8058c08377a85c97764740a7a498cd2d8058c018f5ff6096764740ccf918622b8058c0b9ecc67196764740ea57df652b8058c0246f6f6d97764740de228b8f2a8058c0a1ec777297764740c1c4c48b2a8058c0cb29a67796764740d4dc651a288058c0d76196879676474068b3452d288058c0aa8889bc9b764740559ba49e2a8058c00a91c2ab9b764740a37d079a2a8058c0283adc589a764740aeb25b702b8058c016fdfc529a7647402b3064752b8058c0f853e3a59b7647403c7b78e02d8058c0575c1c959b764740895ddbdb2d8058c0760536429a7647403b191c252f8058c0a589d2399a76474077be9f1a2f8058c0b3fb445497764740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-9,6,-8.5,9,0,6.8)
    s.roof_gable(-9,6,-8.5,9,6.8,9.4,axis="v",over=0.35)
    s.walls(-15,17.5,-5.5,4.5,0,6.8)
    s.roof_gable(-15,17.5,-5.5,4.5,6.8,9.4,axis="u",over=0.35)

def identity(s):
    s.win(((-15,-5.5),(-15,4.5)),0.5,2.2,0.6,4.4,"door")
    row(s,((-15,-5.5),(-15,4.5)),[0.18,0.82],1.4,2.2,5.6)
    for seg in [((-9,-8.5),(6,-8.5)),((6,9),(-9,9))]:
        row(s,seg,[0.2,0.5,0.8],1.5,2.2,5.6)
    for seg in [((-15,-5.5),(17.5,-5.5)),((17.5,4.5),(-15,4.5))]:
        row(s,seg,[0.12,0.88],1.4,2.2,5.6)
    s.win(((17.5,-5.5),(17.5,4.5)),0.5,1.8,2.4,6.0,"arch")

def finish(s):
    for v in (-3.6,-1.2,1.2,3.6): s.column(-16.2,v,0.6,6.6,0.3)
    s.roof_gable(-17,-14.8,-5.5,4.5,6.6,8.6,axis="u",over=0.25)
    s.cyl(-1.5,0,1.15,9.2,10.3,mat="trim",seg=8)
    s.cone(-1.5,0,1.45,10.3,11.4,mat="roof",seg=8)
    s.band(-15,17.5,-5.5,4.5,6.4,6.85,mat="trim",off=0.12)
    s.steps(((-15,-5.5),(-15,4.5)),0.5,w=3.2,top=0.7,n=4)

def refine(s):
    # Pressed-metal pediments on all four gables + cupola + fanlight (dark glazing)
    for seg in (((-15,-5.5),(-15,4.5)),((17.5,4.5),(17.5,-5.5))):
        s.win(seg,0.5,1.25,7.15,8.4,"disc")
    s.win(((-9,-8.5),(6,-8.5)),0.5,1.25,7.15,8.4,"disc")
    s.win(((6,9),(-9,9)),0.5,1.25,7.15,8.4,"disc")
    for u,v in ((-15.2,-0.5),(17.7,-0.5),(-1.5,-8.7),(-1.5,9.2)):
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,8.55,9.55,mat="trim")
        s.cone(u,v,0.3,9.55,10.15,mat="trim",seg=6)
    s.box(-17.25,-14.65,-5.75,4.75,6.35,6.95,mat="trim")
    s.brackets(((-17.1,-5.4),(-17.1,4.4)),6.35,n=11)
    s.win(((-15,-5.5),(-15,4.5)),0.5,1.9,4.55,5.95,"disc")
    s.cyl(-1.5,0,1.42,9.05,10.25,mat="trim",seg=8)
    for a in range(8):
        import math as _m
        s.column(-1.5+1.32*_m.cos(a*_m.pi/4),1.32*_m.sin(a*_m.pi/4),9.1,10.2,0.11)
    s.cone(-1.5,0,1.78,10.25,11.35,mat="roof",seg=8)
    s.cone(-1.5,0,0.16,11.35,11.95,mat="trim",seg=6)
    s.band(-9,6,-8.5,9,6.4,6.85,mat="trim",off=0.12)

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m tall story + basement, gable/cupola 10.5m; Overture height 7.75m corroborates.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
