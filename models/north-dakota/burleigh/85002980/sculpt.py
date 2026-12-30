#!/usr/bin/env python3
"""Burleigh County Courthouse (85002980), E. Thayer Ave., Bismarck.
Evidence read/viewed 2026-12-30: Burleigh County Courthouse 1931 Ira Rush: 3-story Indiana limestone over pink granite base, flat roof, 1/1 metal sash with aluminum spandrels 2nd/3rd, courtroom 3-pane windows, tile terrace, bronze doors + carved stone transom design south front; 1962 annex + historic jail excluded (principal courthouse only). Photo viewed (from south). Footprint 2041m2 is courthouse+annex+jail complex; south portion modelled.
Match: complex footprint; principal portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85002980'; NAME='Burleigh County Courthouse'; GERS='618888e6-71ca-41ea-964c-d871edb74901'
ANG=0; EAVE=12.6; TOTAL=13.6
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.72, 0.58, 0.54, 1]; TEXTURE='ashlar'
ANCHOR=(-100.7838061, 46.8080935)
FOOTPRINTS=[
 {"gersId": '618888e6-71ca-41ea-964c-d871edb74901', "version": 2, "outline": [[-100.78395, 46.808008], [-100.7840571, 46.8080091], [-100.7840609, 46.8078247], [-100.7839549, 46.8078236], [-100.7839547, 46.8078332], [-100.7836732, 46.8078306], [-100.7836735, 46.8078176], [-100.7835668, 46.8078167], [-100.7835631, 46.8080053], [-100.7836745, 46.8080063], [-100.783671, 46.8081902], [-100.7835912, 46.8081895], [-100.7835888, 46.8083095], [-100.7836048, 46.8083097], [-100.7836021, 46.8084425], [-100.7839824, 46.8084462], [-100.7839853, 46.8083091], [-100.7840099, 46.8083094], [-100.7840123, 46.8081951], [-100.7839461, 46.8081945], [-100.78395, 46.808008]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000c0ec9e3c2c3259c004745fce6c67474095acd4fd2d3259c069af99d76c674740a1e4c40d2e3259c054b3bdcc666747407e422c512c3259c0ef7783c366674740e98255502c3259c0bf4f0b14676747401b30a3b3273259c0a2da3bfe666747407b4fe5b4273259c00d912e9166674740cf0e5df5253259c0d1d4a189666747408d36d8e5253259c0513fb9b76c674740630d17b9273259c022bb1cc06c674740b6f468aa273259c04ef9c6c672674740bd5bb45b263259c03cbce7c072674740c360a351263259c0e7c589af76674740463fbf94263259c0114537b176674740ec246c89263259c02619390b7b674740ef2884c42c3259c0a9c9422a7b674740dd02aed02c3259c094c72eac76674740600fdc372d3259c05206b3ae766747405a0aed412d3259c0cba4e1ef72674740e954432c2c3259c04e27d9ea72674740c0ec9e3c2c3259c004745fce6c674740',-100.7838061,46.8080935)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.03),Y(0.46),0,12.6)
    s.box(X(0.08),X(0.92),Y(0.03),Y(0.46),12.6,13.5,mat='roof')
    s.box(X(0.38),X(0.62),Y(0.0),Y(0.05),4.4,5.2,mat='accent')

def identity(s):
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.071,1.3,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.214,1.3,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.357,1.3,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.643,1.3,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.786,1.3,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.929,1.3,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.071,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.214,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.357,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.500,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.643,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.786,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.929,1.3,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.071,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.214,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.357,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.500,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.643,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.786,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),0.929,1.3,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.125,1.2,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.375,1.2,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.625,1.2,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.875,1.2,1.4,4.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.125,1.2,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.375,1.2,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.625,1.2,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.875,1.2,5.2,8.2,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.125,1.2,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.375,1.2,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.625,1.2,9.0,11.8,"rect")
    s.win(((X(0.92),Y(0.03)),(X(0.92),Y(0.46))),0.875,1.2,9.0,11.8,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.125,1.2,1.4,4.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.375,1.2,1.4,4.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.625,1.2,1.4,4.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.875,1.2,1.4,4.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.125,1.2,5.2,8.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.375,1.2,5.2,8.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.625,1.2,5.2,8.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.875,1.2,5.2,8.2,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.125,1.2,9.0,11.8,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.375,1.2,9.0,11.8,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.625,1.2,9.0,11.8,"rect")
    s.win(((X(0.08),Y(0.46)),(X(0.08),Y(0.03))),0.875,1.2,9.0,11.8,"rect")

def finish(s):
    s.band(X(0.08),X(0.92),Y(0.03),Y(0.46),0,1.3,mat='accent',off=0.08)
    s.band(X(0.08),X(0.92),Y(0.03),Y(0.46),12.0,12.65,mat='trim',off=0.11)
    s.steps(((X(0.08),Y(0.03)),(X(0.92),Y(0.03))),0.5,w=5.0,top=1.0,n=6)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    s.box(X(0.42),X(0.58),Y(0.012),Y(0.04),0.8,4.6,mat='accent')  # bronze door surround, south
    s.win(((X(0.42),Y(0.012)),(X(0.58),Y(0.012))),0.5,2.2,0.9,3.6,'door')
    s.box(X(0.40),X(0.60),Y(0.010),Y(0.038),3.7,4.5,mat='trim')  # carved stone transom panel
    for f in (0.20,0.35,0.65,0.80): s.win(((X(0.92),Y(0.03)),(X(0.08),Y(0.03))),f,2.4,5.2,8.6)  # courtroom 3-pane windows
    for h in (5.0,8.8): s.band(X(0.08),X(0.92),Y(0.03),Y(0.46),h,h+0.35,mat='trim',off=0.10)  # spandrel bands 2nd/3rd
    s.box(X(0.34),X(0.66),Y(-0.015),Y(0.035),0.85,1.15,mat='accent')  # tile terrace
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.6m, total 13.6m from Section 7/photo proportions; Overture height 10.871228218078613.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
