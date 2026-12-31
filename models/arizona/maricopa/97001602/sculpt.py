#!/usr/bin/env python3
"""Pierce, N. Clyde, House (97001602), 4505 E. Osborn Rd., Phoenix.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1926-27 two-story stucco-over-frame Spanish Colonial Revival, elongated plan, one-story northern front extension (living/library/entry), asymmetrical north facade, projecting arched entry porch west-of-center with round-arched wood door, four sets of three round-arched Palladian windows (two per floor), low gable roof on two-story center and over living room, low shed roofs elsewhere, all red terra cotta tile, little eave overhang, east second-story wood balcony under shed roof on turned columns, west porte cochere on square masonry columns, two large stuccoed chimneys with bell-shaped caps flanking library/living room, louvered gable vents. Photos looking south viewed.
MATCH: Chosen candidate score 34.0, dist 6.0m, area 248.5m2, height 5.14m; margin 5.4 over 100.6m2 southern rectangle (likely garage/outbuilding). Footprint 15.4x18.5m is deeper than photo frontage suggests (rear mass merged); documented ranges fitted inside footprint bbox, identity noted not held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (footprint axes ~0deg), ranges inside footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97001602"; NAME="Pierce, N. Clyde, House"; GERS="5cf4f0d0-7626-4096-857c-8eb6e758269f"
ANG=0.0; EAVE=6.4; TOTAL=7.5
WALL=[0.87, 0.8, 0.68, 1]; ROOF=[0.58, 0.3, 0.2, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-111.9837147,33.4870838)
FOOTPRINTS=[
 {'gersId': '5cf4f0d0-7626-4096-857c-8eb6e758269f', 'version': 2, 'outline': [[-111.98381, 33.487146], [-111.983813, 33.486987], [-111.983679, 33.486985], [-111.983678, 33.487035], [-111.983649, 33.487035], [-111.983647, 33.487101], [-111.98367, 33.487101], [-111.983669, 33.487151], [-111.983766, 33.487152], [-111.983766, 33.487145], [-111.98381, 33.487146]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
PANEL=[True,1.6]; install_panelization(Builder,PANEL)
PTS=footprint_from_wkb("0103000000010000000b00000094de37bef6fe5bc04930d5cc5abe40404c18cdcaf6fe5bc0e0490b9755be4040c4b0c398f4fe5bc03f52448655be4040dcf29194f4fe5bc0f180b22957be40408f6fef1af4fe5bc0f180b22957be4040bff38b12f4fe5bc0a96c585359be40409b030473f4fe5bc0a96c585359be4040b345d26ef4fe5bc05a9bc6f65abe4040ac3aab05f6fe5bc02b172aff5abe4040ac3aab05f6fe5bc078b471c45abe404094de37bef6fe5bc04930d5cc5abe4040",-111.9837147,33.4870838)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,w,h0,h1,kind="rect"):
        for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
    # Massing: one-story north front range, two-story center, rear range; every range tile-roofed
    s.walls(-6.7,5.8,2.0,6.6,0,3.45)  # solid front range east of open porte-cochere bay
    s.walls(-6.5,3.5,-4.5,2.0,0,6.4)
    s.walls(-7.8,2.2,-9.0,-4.5,0,3.0)  # rear range shrunk/lowered: no deep shed block
    s.roof_shed_v(-6.7,5.8,2.0,6.6,3.95,3.5,over=0.15)  # shallow front shed
    s.roof_gable(-6.5,3.5,-4.5,2.0,6.4,7.35,axis='u',over=0.15)  # low tile gable on center
    s.roof_shed_v(-7.8,2.2,-9.0,-4.5,3.05,3.65,over=0.15)
    # Openings: arched Palladian triples front/upper, dense rhythm sides/rear
    for cx in (-4.9,1.9):  # Palladian triples flanking entry porch
        for d in (-1.15,0,1.15):
            s.win(((-6.7,6.6),(5.8,6.6)),(cx+d+6.7)/12.5,0.75,0.95,2.85,'arch')
    for cx in (-4.2,1.2):
        for d in (-1.15,0,1.15):
            s.win(((-6.5,2.0),(3.5,2.0)),(cx+d+6.5)/10.0,0.85,4.55,6.15,'arch')
    row(((-7.8,-4.5),(-7.8,-9.0)),3,0.7,0.95,2.5)
    row(((5.8,2.0),(5.8,6.6)),3,0.75,0.95,2.7,'arch')
    row(((3.5,-4.5),(3.5,2.0)),4,0.7,0.95,2.6); row(((3.5,-4.5),(3.5,2.0)),4,0.7,4.2,5.9)
    row(((2.2,-9.0),(-7.8,-9.0)),6,0.75,0.95,2.5)
    row(((-6.5,2.0),(-6.5,-4.5)),4,0.9,4.2,5.9)
    s.win(((-6.7,6.6),(5.8,6.6)),0.36,1.05,0.1,2.7,'arch')  # arched entry door behind porch
    # Refinement: open entry porch, east balcony, west porte cochere, chimneys, vents
    for u in (-3.35,-1.15): s.box(u-0.22,u+0.22,7.05,7.42,0,3.2,mat='wall')  # porch piers
    s.win(((-3.35,7.42),(-1.15,7.42)),0.5,1.35,0.1,2.95,'arch')  # legible arched porch opening
    s.roof_gable(-3.6,-0.9,6.55,7.45,3.2,3.9,axis='v',over=0.08)  # projecting tile porch gable
    s.steps(((-3.35,7.42),(-1.15,7.42)),0.5,w=1.8,top=0.3,n=2)
    s.box(3.5,5.9,-1.0,2.0,3.35,3.5,mat='trim')
    for v in (-0.8,1.8): s.column(5.7,v,3.5,5.15,0.09)
    s.roof_shed_u(3.5,5.9,-1.0,2.0,5.45,5.15,over=0.12)
    s.rail(((5.85,-1.0),(5.85,2.0)),3.5,4.35,n=7)
    # Porte-cochere: open west bay on square masonry columns, own low tile roof
    for v in (2.35,6.25):
        s.box(-9.0,-8.55,v-0.22,v+0.22,0,3.15,mat='wall')
        s.box(-6.95,-6.6,v-0.18,v+0.18,0,3.15,mat='wall')
    s.box(-9.05,-6.55,2.1,2.5,3.15,3.35,mat='wall'); s.box(-9.05,-6.55,6.1,6.5,3.15,3.35,mat='wall')
    s.roof_shed_v(-9.05,-6.55,2.0,6.6,3.75,3.35,over=0.1)
    for cu in (-5.9,5.35):  # large chimneys with proper bell-shaped caps
        s.box(cu-0.45,cu+0.45,4.0,4.85,2.6,6.75,mat='wall')
        s.box(cu-0.58,cu+0.58,3.9,4.95,6.75,7.02,mat='wall')   # bell flare
        s.box(cu-0.42,cu+0.42,4.02,4.83,7.02,7.3,mat='wall')   # bell neck
        s.box(cu-0.52,cu+0.52,3.95,4.9,7.3,7.5,mat='trim')     # cap slab
    s.win(((-6.5,-4.5),(-6.5,2.0)),0.5,0.7,6.55,7.1)
    s.win(((3.5,2.0),(3.5,-4.5)),0.5,0.7,6.55,7.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.5m from nomination form, photo proportion and Overture height 5.142787933349609.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
