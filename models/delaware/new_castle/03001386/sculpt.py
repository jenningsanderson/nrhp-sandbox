#!/usr/bin/env python3
"""Liston Range Front Lighthouse (1600 Belts Rd., Bay View Beach).
Evidence: NPS Text Sec.7 pp.1-2 + Photos viewed (aerial river side, land side with oil house). 'two-story Colonial Revival frame dwelling surmounted by a two story frame tower'; main block 'virtually square, 36'long x 33'wide', weatherboard, corner boards, 1/1 sash with shutters regular, hipped roof; oversized central dormer at ridge incorporated into tower, triple windows E/W; smaller light tower above, pyramidal roof, widow's walk balustrade, brick chimneys N/S flanking. E/W primary: full-width porches, Tuscan columns, hipped porch roofs, central pedimented entry; N/S two windows/floor, projecting 1st-floor windows on brackets. Outbuildings (garage/oil house/shed) NOT modelled.
MATCH: REASSIGNED. Matches-file top candidate 67ecd7ec (score 90) is in Wilmington beside Delaware Academy of Medicine - NRHP point displaced ~31 km, rejected. Chosen exact-name Overture footprint 'Liston Range Front Light' a4870325 at Bayview Beach (39.48274,-75.59185), 13.6x13.2 m rectangle = house 11.0x10.1 m + full-width porches both primary sides. Frame u SE, v NE (river porch +v).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03001386"; NAME="Liston Range Front Lighthouse"; GERS="a4870325-8a51-40c5-bda0-e15d4e568729"
ANG=-49.5; EAVE=6.4; TOTAL=15.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-75.591847325, 39.48274035)
FOOTPRINTS=[
 {'gersId': 'a4870325-8a51-40c5-bda0-e15d4e568729', 'version': 2, 'outline': [[-75.5918403, 39.4828257], [-75.5919577, 39.4827479], [-75.5918543, 39.482655], [-75.591737, 39.4827328], [-75.5918403, 39.4828257]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000001c3d23b6e0e552c08b95873bcdbd434062878ca2e2e552c0395be5aecabd4340ce9fdbf0e0e552c01d2098a3c7bd434052b5dd04dfe552c06f5a3a30cabd43401c3d23b6e0e552c08b95873bcdbd4340",-75.591847325,39.48274035)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-5.5,5.5,-5.0,5.0,0,6.4)                    # 36x33 ft dwelling
    s.roof_hip(-5.5,5.5,-5.0,5.0,6.4,9.0,inset=3.2,over=0.45)
    s.box(-5.5,5.5,5.0,6.8,0,0.35,mat="trim"); s.box(-5.5,5.5,-6.8,-5.0,0,0.35,mat="trim")  # porch decks
    s.roof_shed_v(-5.5,5.5,5.0,6.9,4.15,3.35,over=0.15) # porch roofs
    s.roof_shed_v(-5.5,5.5,-6.9,-5.0,3.35,4.15,over=0.15)
    s.walls(-2.6,2.6,-2.6,2.6,8.2,11.2)                 # oversized dormer/tower storey
    s.box(-3.25,3.25,-3.25,3.25,11.2,11.42,mat="roof")  # widow's-walk platform
    s.walls(-1.6,1.6,-1.6,1.6,11.42,13.6)               # light tower
    s.pyramid(0,0,1.95,1.95,13.6,15.0)                  # pyramidal cap
    s.chimney(-3.6,0,7.4,11.6,w=0.85,mat="wall"); s.chimney(3.6,0,7.4,11.6,w=0.85,mat="wall")

def openings(s):
    for sgn in (1,-1):  # primary E/W elevations (v=+-5): centre door, flanking windows
        seg=((-5.5,5.0*sgn),(5.5,5.0*sgn))
        s.win(seg,0.5,1.25,0.35,2.9,"door")
        for t in (0.2,0.8):
            s.win(seg,t,1.05,1.0,2.9); s.win(seg,t,1.05,4.0,5.9)
        s.win(seg,0.5,1.05,4.0,5.9)
        for u in (-5.2,-2.6,2.6,5.2):  # Tuscan porch columns
            s.column(u,6.55*sgn,0.35,3.35,r=0.13)
        s.column(-1.15,6.55*sgn,0.35,3.35,r=0.13); s.column(1.15,6.55*sgn,0.35,3.35,r=0.13)
        s.rail(((-5.5,6.55*sgn),(-1.3,6.55*sgn)),0.5,1.25,n=7)
        s.rail(((1.3,6.55*sgn),(5.5,6.55*sgn)),0.5,1.25,n=7)
        s.steps(((-5.5,6.8*sgn),(5.5,6.8*sgn)),0.5,w=2.0,top=0.4,n=3)
    for sgn in (1,-1):  # N/S sides: two windows/floor + projecting 1st-floor window
        seg=((5.5*sgn,-5.0),(5.5*sgn,5.0))
        for t in (0.28,0.72):
            s.win(seg,t,1.05,4.0,5.9)
        s.win(seg,0.28,1.05,1.0,2.9)
        s.box(5.5*sgn-0.35,5.5*sgn+0.35,1.6,3.4,0.85,3.05,mat="trim")  # bracketed projection
        s.win(seg,0.72,1.3,1.05,2.85)
    for sgn in (1,-1):  # dormer triple windows + tower light windows
        seg=((-2.6,2.6*sgn),(2.6,2.6*sgn))
        for t in (0.3,0.5,0.7):
            s.win(seg,t,0.72,9.3,10.8)
        s.win(((-1.6,1.6*sgn),(1.6,1.6*sgn)),0.5,1.15,12.15,13.35)
        s.win(((1.6*sgn,-1.6),(1.6*sgn,1.6)),0.5,1.15,12.15,13.35)

def refine(s):
    s.band(-5.5,5.5,-5.0,5.0,6.05,6.4,mat="trim",off=0.1)  # eave entablature
    for a,b in [((-3.25,3.25),(3.25,3.25)),((3.25,-3.25),(-3.25,-3.25)),
                ((-3.25,-3.25),(-3.25,3.25)),((3.25,3.25),(3.25,-3.25))]:
        s.rail((a,b),11.42,12.25,n=11)  # widow's-walk balustrade
    s.roof_gable(-1.5,1.5,5.0,7.0,3.55,4.45,axis="v",over=0.12)   # pedimented porch entries
    s.roof_gable(-1.5,1.5,-7.0,-5.0,3.55,4.45,axis="v",over=0.12)

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"2-storey dwelling eave 6.4 m, hip ridge 9.0 m, oversized dormer/tower storey to 11.2 m, widow's walk, light tower + pyramidal cap 15.0 m (Sec.7 storeys + Photos); Overture height 4.28 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
