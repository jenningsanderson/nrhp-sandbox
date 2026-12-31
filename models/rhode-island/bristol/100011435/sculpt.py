#!/usr/bin/env python3
"""Allin, General Thomas, House (100011435), Barrington, Bristol County, RI.
Evidence: 2.5-story timber-frame south-facing main block ca.1769-1774, 40x32ft, center-chimney plan, flank-gable roof, nearly symmetrical five-bay facade, pedimented center entry, 6/6 sash.
Evidence: 2-story balloon-frame ell off west elevation 1857; small 1-story additions north and east late-19th/early-20th c.; clapboard facade, cedar shingle secondary elevations, granite foundation, brick chimney with bluestone cap.
Evidence: NPS Text/Photos not digitized (placeholder PNG returned); substitute RIHPHC final nomination PDF read (Section 7) and Photo 1 (south facades) viewed: white clapboard, red center door, main block right, lower west ell left.
Match: Chosen f983f600 score 90.0 point-in-footprint dist 0 area 197m2; outline decomposes into main block + west ell + north addition as documented. Rejected b8d1f8c5 (14.5m) and others as neighbours/garage. Identity: confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="100011435"; NAME="Allin, General Thomas, House"; GERS="f983f600-9ea4-4d80-9379-7b508b1cef38"
ANG=0; EAVE=6.4; TOTAL=9.0
WALL=[0.93, 0.91, 0.86]; ROOF=[0.36, 0.37, 0.38]; ACCENT=[0.14, 0.14, 0.16]; TEXTURE="clapboard"
ANCHOR=(-71.33939038999999, 41.74733436)
FOOTPRINTS=[
 {'gersId': 'f983f600-9ea4-4d80-9379-7b508b1cef38', 'version': 2, 'outline': [[-71.339428, 41.747318], [-71.339491, 41.7473189], [-71.339491, 41.7472572], [-71.3392701, 41.7472563], [-71.3392701, 41.7473539], [-71.339349, 41.7473557], [-71.339349, 41.7473907], [-71.3394145, 41.7473907], [-71.3394132, 41.7473511], [-71.339428, 41.7473511], [-71.339428, 41.747318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000030d63730b9d551c027dbc01da8df444053927538bad551c063974d25a8df444053927538bad551c0abd9b91fa6df4440ae00f099b6d551c06f1d2d18a6df4440ae00f099b6d551c0df84e74aa9df44408a3bdee4b7d551c056fd005aa9df44408a3bdee4b7d551c0d2ea9a7faadf4440725298f7b8d551c0d2ea9a7faadf44402a7524f2b8d551c098906a33a9df444030d63730b9d551c098906a33a9df444030d63730b9d551c027dbc01da8df4440",-71.33939038999999,41.74733436)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-3.1,10.0,-8.6,2.2,0,6.4); s.roof_gable(-3.1,10.0,-8.6,2.2,6.4,9.0,axis="u")
    s.walls(-8.36,-3.1,-8.5,-1.7,0,5.5); s.roof_gable(-8.36,-3.1,-8.5,-1.7,5.5,7.7,axis="u")
    s.walls(-2.0,3.44,1.85,6.23,0,3.1); s.roof_gable(-2.0,3.44,1.85,6.23,3.1,4.6,axis="u")
    s.walls(8.2,10.0,-3.5,2.2,0,3.0); s.roof_shed_v(8.2,10.0,-3.5,2.2,3.0,3.7)
    # stage-2 identity/openings
    for u in (-1.2,1.2,5.9,8.3):
        s.win(((-3.1,-8.6),(10.0,-8.6)),(u+3.1)/13.1,0.95,1.15,3.05); s.win(((-3.1,-8.6),(10.0,-8.6)),(u+3.1)/13.1,0.95,4.15,5.95)
    s.win(((-3.1,-8.6),(10.0,-8.6)),(3.55+3.1)/13.1,0.9,4.15,5.95)
    s.win(((-3.1,-8.6),(10.0,-8.6)),(3.55+3.1)/13.1,1.15,0.1,2.75,"door")
    for u in (-6.9,-4.6):
        s.win(((-8.36,-8.5),(-3.1,-8.5)),(u+8.36)/5.26,0.9,1.1,2.9); s.win(((-8.36,-8.5),(-3.1,-8.5)),(u+8.36)/5.26,0.9,3.8,5.25)
    s.chimney(3.55,-3.2,8.2,10.1,w=1.5,mat="accent"); s.chimney(-6.2,-3.4,6.8,8.6,w=0.8,mat="accent")
    for v in (-6.2,-3.2,0.2): s.win(((10.0,-8.6),(10.0,2.2)),(v+8.6)/10.8,0.9,1.2,3.0)
    for v in (-6.0,-3.4): s.win(((-8.36,-8.5),(-8.36,-1.7)),(v+8.5)/6.8,0.85,1.2,2.9)
    for u in (-0.8,1.8): s.win(((-2.0,6.23),(3.44,6.23)),(u+2.0)/5.44,0.85,1.0,2.5)
    s.steps(((-3.1,-8.6),(10.0,-8.6)),(3.55+3.1)/13.1,w=1.7,top=0.35,n=2)
    # stage-3 materials/refinement
    s.band(-3.1,10.0,-8.6,2.2,0,0.5,mat="accent",off=0.06); s.band(-8.36,-3.1,-8.5,-1.7,0,0.45,mat="accent",off=0.06)
    s.box(2.75,4.35,-8.95,-8.55,2.75,3.05,mat="trim")
    s.pyramid(3.55,-8.75,0.85,0.3,3.05,3.55,mat="trim")
    s.box(2.9,4.2,-8.72,-8.58,0.1,2.75,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.0m from 2.5 stories and Photo 1 proportions; Overture height 5.73m under-reads ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
