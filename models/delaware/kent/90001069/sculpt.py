#!/usr/bin/env python3
"""Coursey, Thomas B., House (Co. Rd. 388 N of Coursey Pond, Felton).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed. 1867 three-story five-bay low hip-roofed center-hall single-pile rectangular frame house, Italianate brackets/box cornice, original two-story shed-roofed south wing, recent one-story east/rear kitchen wing (not in footprint, not modelled), Gothic-detailed hip-roofed front porch with drop pendants/jigsawn brackets/balustrade, interior brick chimneys at north/south main endwalls and south wing, 2/2 sash all floors with moulded surrounds, panelled/louvered shutters, weatherboard on brick foundation. MATCH: top candidate dist 3.7m, 19.7x10.8m rectangle = main block (u-8.5..5.5) + south wing (u5.5..12.7), facade v-3.7. Main/wing split inferred from five bays + Photos. Anchor unverified.
Frame u at -26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001069"; NAME='Coursey, Thomas B., House'; GERS="80ec815f-2adf-481b-adb2-5a13ef4f5c8f"
ANG=-26; EAVE=9.0; TOTAL=11.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.51122146, 38.99103678)
FOOTPRINTS=[
 {'gersId': '80ec815f-2adf-481b-adb2-5a13ef4f5c8f', 'version': 4, 'outline': [[-75.5113283, 38.9910393], [-75.5111068, 38.990958], [-75.5110612, 38.991033], [-75.5112827, 38.9911143], [-75.5113283, 38.9910393]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003c81559ab9e052c07e463360da7e4340d8b04bf9b5e052c0d3da34b6d77e43404a10093ab5e052c0de205a2bda7e4340ade012dbb8e052c0898c58d5dc7e43403c81559ab9e052c07e463360da7e4340",-75.51122146,38.99103678)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.6,12.8,-3.8,5.7,0,0.4,mat='trim')
    s.walls(-8.5,5.5,-3.7,5.6,0,9.0)  # three-story five-bay main block
    s.roof_hip(-8.5,5.5,-3.7,5.6,9.0,10.6,inset=3.4,over=0.45)
    s.walls(5.5,12.7,-3.7,5.6,0,6.2)  # two-story south wing
    s.roof_shed_v(5.5,12.7,-3.7,5.6,6.2,7.0,over=0.35)
    s.box(-4.6,1.8,-5.7,-3.7,0,0.45,mat='trim')  # Gothic front porch
    s.roof_hip(-4.6,1.8,-5.8,-3.6,3.7,4.6,inset=1.1,over=0.25)
def openings(s):
    bays=[-6.8,-4.0,-1.2,1.6,4.2]
    for u in bays:
        for h0,h1 in ((0.9,3.0),(3.9,6.0),(6.8,8.5)):
            s.win(((u-0.5,-3.7),(u+0.5,-3.7)),0.5,1.0,h0,h1)
            s.box(u-0.85,u-0.58,-3.82,-3.68,h0,h1,mat='accent'); s.box(u+0.58,u+0.85,-3.82,-3.68,h0,h1,mat='accent')  # shutters
    s.win(((-1.8,-3.7),(-0.6,-3.7)),0.5,1.2,0.45,3.0,"door")
    for u in (7.5,10.0,12.0):
        s.win(((u-0.45,-3.7),(u+0.45,-3.7)),0.5,0.9,0.9,2.8); s.win(((u-0.45,-3.7),(u+0.45,-3.7)),0.5,0.9,3.8,5.7)
    for u in (-6.0,-2.5,1.0,4.2,8.0,11.5):  # rear
        s.win(((u+0.45,5.6),(u-0.45,5.6)),0.5,0.9,1.0,2.9); s.win(((u+0.45,5.6),(u-0.45,5.6)),0.5,0.9,4.0,5.9)
    for v in (-1.5,1.0,3.8):
        s.win(((-8.5,v+0.45),(-8.5,v-0.45)),0.5,0.9,1.0,2.9); s.win(((-8.5,v+0.45),(-8.5,v-0.45)),0.5,0.9,4.0,5.9); s.win(((-8.5,v+0.45),(-8.5,v-0.45)),0.5,0.9,6.9,8.5)
        s.win(((12.7,v-0.45),(12.7,v+0.45)),0.5,0.9,1.0,2.9); s.win(((12.7,v-0.45),(12.7,v+0.45)),0.5,0.9,4.0,5.7)
def refine(s):
    s.chimney(-8.2,1.0,8.0,11.0,w=0.9); s.chimney(5.2,1.0,8.0,11.0,w=0.9); s.chimney(12.3,1.0,5.5,7.9,w=0.85)
    for u in (-4.3,-2.2,0.0,1.5): s.column(u,-5.5,0.45,3.7,0.11)
    s.rail(((-4.6,-5.6),(-2.0,-5.6)),0.45,1.3,n=8); s.rail(((-0.4,-5.6),(1.8,-5.6)),0.45,1.3,n=7)
    s.brackets(((-4.6,-5.65),(1.8,-5.65)),3.7,n=12)  # jigsawn porch brackets/pendants
    s.steps(((-2.0,-5.7),(-0.4,-5.7)),0.5,w=1.6,top=0.45,n=3)
    s.band(-8.5,5.5,-3.7,5.6,8.72,9.0,mat='trim',off=0.1)  # box cornice
    s.brackets(((-8.5,-3.78),(5.5,-3.78)),8.72,n=20)  # Italianate eave brackets, facade
    s.band(5.5,12.7,-3.7,5.6,5.95,6.2,mat='trim',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 9.0/hip ridge 10.6m (three story, Photos), south wing eave 6.2 shed to 7.0m, chimneys 11.0m; Overture height 5.76m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
