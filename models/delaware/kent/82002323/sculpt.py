#!/usr/bin/env python3
"""Gov. William T. Watson Mansion (600 N. Walnut St., Milford).
Evidence: NPS Text K-1693 + Photos viewed (mansion front/side, carriage house excluded). Brick Neo-Classical mansion 1906, 2-story 5-bay center-hall, raised foundation, full front porch with wings each side, slight-pitch porch roof on massive round Doric columns, square balusters, hip-roof porch wings with extended overhangs, main hip roof pierced by four dormers, chimney past ridge, entrance pilasters/sidelights/transom, Palladian window center second floor. Carriage house/stable/laundry outbuildings NOT modelled.
MATCH: top candidate bb82d7c5 (62.9m2, 10.5x6.4m) REJECTED as outbuilding, far too small for 5-bay mansion; reassigned to fb23bc1f score 36.8 dist 3.2m area 391.4m2, main block+porch/wings outline. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002323"; NAME="Gov. William T. Watson Mansion"; GERS="fb23bc1f-bbc3-4f3c-99b5-3806cd4c14ca"
ANG=0; EAVE=7.0; TOTAL=11.4
WALL=[0.6, 0.36, 0.29, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.16, 0.18, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-75.42915550909092, 38.92008536363637)
FOOTPRINTS=[
 {'gersId': 'fb23bc1f-bbc3-4f3c-99b5-3806cd4c14ca', 'version': 4, 'outline': [[-75.4291287, 38.9201983], [-75.4291272, 38.9201587], [-75.4292906, 38.9201548], [-75.4292866, 38.9200506], [-75.4292142, 38.9200523], [-75.429212, 38.919996], [-75.4291182, 38.9199982], [-75.4291169, 38.9199649], [-75.4290392, 38.9199667], [-75.4290483, 38.9202002], [-75.4291287, 38.9201983]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000009a1139d876db52c0db2ad20ec9754340bd74eed176db52c0a0d0a1c2c7754340bcde477f79db52c0f3a0eaa1c77543401be7806e79db52c025d5d237c4754340a5fed53e78db52c0078e1546c475434040c39b3578db52c0b439ce6dc275434094c72eac76db52c07fb04280c27543404ceabaa676db52c0e47beb68c1754340ee2cd56075db52c05cf40478c1754340e239008775db52c0e662c21ec97543409a1139d876db52c0db2ad20ec9754340",-75.42915550909092,38.92008536363637)
T,_th=uv_transform(ANG)
def massing(s):
    s.box(-4.4,9.4,-8.8,8.8,0,1.25,mat='trim')  # raised foundation
    s.walls(-4.2,9.2,-8.6,8.6,0,7.0)  # main block, facade west
    s.roof_hip(-4.2,9.2,-8.6,8.6,7.0,10.5,inset=4.2,over=0.55)  # hip roof, extended overhang
    s.box(-8.6,-4.2,-10.2,10.2,0,1.15,mat='trim')  # full front porch deck + side wings
    s.roof_hip(-8.8,-4.0,-10.4,10.4,5.7,6.55,inset=2.2,over=0.3)  # slight-pitch porch/wing hip roofs

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-4.2,-8.6),(-4.2,8.6),[0.12,0.31,0.69,0.88],1.05,1.7,3.9); W((-4.2,-8.6),(-4.2,8.6),[0.12,0.31,0.69,0.88],1.05,4.6,6.6)  # 5-bay facade
    W((-4.2,-8.6),(-4.2,8.6),[0.5],1.5,1.25,3.95,"door")  # entrance, sidelights/transom
    W((-4.2,-8.6),(-4.2,8.6),[0.44,0.5,0.56],0.62,4.6,6.6)  # Palladian window, center upper
    W((-4.2,-8.6),(9.2,-8.6),[0.25,0.55,0.85],1.0,1.7,3.9); W((-4.2,-8.6),(9.2,-8.6),[0.25,0.55,0.85],1.0,4.6,6.6)  # south side
    W((9.2,8.6),(-4.2,8.6),[0.25,0.55,0.85],1.0,1.7,3.9); W((9.2,8.6),(-4.2,8.6),[0.25,0.55,0.85],1.0,4.6,6.6)  # north side
    W((9.2,-8.6),(9.2,8.6),[0.3,0.5,0.7],1.0,1.7,3.9); W((9.2,-8.6),(9.2,8.6),[0.3,0.5,0.7],1.0,4.6,6.6)  # rear inferred
    s.dormer(-3.4,-4.2,"W",7.25,w=1.15,h=1.45,depth=1.5); s.dormer(-3.4,4.2,"W",7.25,w=1.15,h=1.45,depth=1.5)  # front dormers
    s.dormer(2.5,-7.8,"S",7.25,w=1.15,h=1.45,depth=1.5); s.dormer(2.5,7.8,"N",7.25,w=1.15,h=1.45,depth=1.5)  # four dormers total

def refine(s):
    s.band(-4.2,9.2,-8.6,8.6,6.7,7.0,mat='trim',off=0.14)  # cornice
    for v in (-9.6,-6.4,-3.2,0.0,3.2,6.4,9.6): s.column(-8.35,v,1.15,5.7,0.27)  # massive round Doric columns
    for u in (-6.4,-4.6):
        s.column(u,-9.95,1.15,5.7,0.27); s.column(u,9.95,1.15,5.7,0.27)  # porch wing columns
    s.rail(((-8.35,-9.6),(-8.35,-1.6)),1.15,2.05,n=16); s.rail(((-8.35,1.6),(-8.35,9.6)),1.15,2.05,n=16)  # square balusters
    s.steps(((-8.6,-10.2),(-8.6,10.2)),0.5,w=3.2,top=1.15,n=5)  # front porch stair
    s.box(-4.42,-4.2,-1.55,-1.15,1.25,4.1,mat='trim'); s.box(-4.42,-4.2,1.15,1.55,1.25,4.1,mat='trim')  # entrance pilasters
    s.chimney(1.8,0.0,9.2,11.4,w=0.95,mat='wall')  # chimney past ridge (photo)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m, hip ridge 10.5 m, chimney 11.4 m from Photos (raised foundation + 2 tall stories); Overture height 5.68 m is below eave, unused.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
