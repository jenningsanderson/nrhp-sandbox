#!/usr/bin/env python3
"""Williams, James, House (DE 42, Kenton).
Evidence: Text K-1372: brick 2-story 5-bay center-hall, built 1848, Greek Revival details, seven-course common bond, 6/6 windows, original shutters, panelled double door with 3-light transom, 1880s 3-bay porch chamfered posts/sawn brackets, pair of dormers with round-arch windows/classical pilasters, box cornice partial returns, interior gable-end chimneys with pots, rear wing same date corbelled cornice, 1880s projecting bays east gable/rear, exterior bathroom attached second floor east gable/rear wing on chamfered posts/trellis, concave pyramidal roof. Photos: 5-bay facade, dormers, porch; rear view wing, white bathroom tower, bay window.
MATCH: REASSIGNED: top candidate f8312d14 (score 64.5, dist 5.5 m, 164.4 m2, height 15.0 m) is a farm outbuilding/granary complex SE in the nominated polygon, rejected by form/height/name; second candidate bac331a9 named 'James Williams House' (score 47.5, dist 59.5 m, 241.9 m2, polygon-overlap 1.00) chosen. Barn candidate de64e150 also in polygon, not modelled. Identity high (exact name+5-bay form).
Footprint problem: complex named outline includes main+rear wing+bays; splits inferred; bathroom tower position from rear photo. Anchor = primary footprint ring vertex-mean, unverified, never the NRHP point.
Frame u at 10 deg from east, v 90 deg CCW. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001382"; NAME='Williams, James, House'; GERS="bac331a9-f4f1-4a57-9a29-b101608bc880"
ANG=10; EAVE=6.4; TOTAL=9.7
WALL=[0.54, 0.32, 0.27, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"  # dark sash/door glass, so white shutters read
ANCHOR=(-75.64668906, 39.22000600666667)
FOOTPRINTS=[
 {'gersId': 'bac331a9-f4f1-4a57-9a29-b101608bc880', 'version': 2, 'outline': [[-75.6467718, 39.2200834], [-75.6468033, 39.2200198], [-75.6467154, 39.219992], [-75.646762, 39.2198717], [-75.6466913, 39.2198507], [-75.6466511, 39.2199566], [-75.6466171, 39.2199465], [-75.6466011, 39.2199776], [-75.6466359, 39.2199922], [-75.6466135, 39.2200356], [-75.6466359, 39.2200462], [-75.6466205, 39.2200674], [-75.6467154, 39.2200959], [-75.6467298, 39.2200711], [-75.6467718, 39.2200834]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000673e8cb564e952c03db25eb12b9c4340791cab3965e952c07abcda9b299c43407434fdc863e952c0d9b0a6b2289c4340ea92718c64e952c0706880c1249c4340e506e86363e952c059405711249c4340099b4bbb62e952c00ac5b189279c43403362b02c62e952c0512ff834279c4340b08394e961e952c021edda39289c4340daba8a7b62e952c0033054b4289c4340bce9961d62e952c056fa64202a9c4340daba8a7b62e952c0f64d50792a9c4340151bf33a62e952c037f5262b2b9c43407434fdc863e952c0e93d3a1a2c9c43405016630564e952c0baa5304a2b9c4340673e8cb564e952c03db25eb12b9c4340',-75.64668906,39.22000600666667)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.6,6.6,2.4,9.9,0,0.35,mat='trim'); s.box(-8.6,0.6,-16.3,2.6,0,0.35,mat='trim')
    s.walls(-8.5,6.5,2.5,9.8,0,6.4)  # main 5-bay block, facade north (+v)
    s.roof_gable(-8.5,6.5,2.5,9.8,6.4,9.7,axis="u",over=0.4)
    s.walls(-8.5,0.5,-16.2,2.5,0,5.8)  # rear wing, same date
    s.roof_gable(-8.5,0.5,-16.2,2.5,5.8,6.7,axis="v",over=0.35)  # low shallow rear-wing roof (east photo), clear of bathroom tower
    s.walls(0.8,3.8,-4.6,-1.2,2.9,6.1,mat='trim')  # exterior bathroom, second floor, WHITE frame (photo)
    s.pyramid(2.3,-2.9,1.85,2.05,6.1,8.3)  # concave pyramidal roof (approx.)
    s.walls(6.5,7.3,-0.6,2.0,0.35,3.1,mat='trim')  # 1880s projecting bay, east gable, white-framed (photo)
    s.roof_shed_u(6.5,7.3,-0.6,2.0,3.45,3.1,over=0.12)  # bay cap roof
def openings(s):
    for t in (0.12,0.31,0.5,0.69,0.88):  # 5-bay facade, original WHITE shutters flanking each sash (photo/text)
        if t!=0.5: s.win(((-8.5,9.8),(6.5,9.8)),t,1.05,0.9,2.9)
        s.win(((-8.5,9.8),(6.5,9.8)),t,1.05,3.9,5.9)
        for d in (-0.052,0.052):
            if t!=0.5: s.win(((-8.5,9.8),(6.5,9.8)),t+d,0.42,0.9,2.9,mat='trim')
            s.win(((-8.5,9.8),(6.5,9.8)),t+d,0.42,3.9,5.9,mat='trim')
    s.win(((-8.5,9.8),(6.5,9.8)),0.5,1.5,0.15,2.85,"door")  # panelled double door
    for v in (4.2,7.4): s.win(((6.5,v),(6.5,v+0.9)),0.5,0.9,3.9,5.9)
    s.win(((7.3,-0.6),(7.3,2.0)),0.5,1.5,0.9,2.8); s.win(((6.5,-0.6),(7.3,-0.6)),0.5,0.55,0.9,2.8)  # bay windows east+south
    for t in (0.35,0.65): s.win(((6.5,3.5),(6.5,8.5)),t,0.55,7.0,7.65)  # small attic pair, east gable (photo)
    for v in (-13.5,-9.5,-5.5):  # rear wing west side
        s.win(((-8.5,v),(-8.5,v+1.4)),0.5,1.3,0.9,2.8); s.win(((-8.5,v),(-8.5,v+1.4)),0.5,1.3,3.7,5.5)
    s.win(((0.5,-9.0),(0.5,-6.0)),0.5,1.4,0.6,2.9)  # rear bay / French window (photo)
    s.win(((3.8,-4.6),(3.8,-1.2)),0.5,1.1,3.8,5.6)  # bathroom window
    for t in (0.27,0.73): s.win(((3.8,-4.6),(3.8,-1.2)),t,0.35,3.8,5.6,mat='roof')  # dark bathroom shutters (photo)
    s.win(((-8.5,-16.2),(0.5,-16.2)),0.5,0.95,0.15,2.5,"door")
def refine(s):
    # 1880s 3-bay porch: deck, chamfered posts, brackets, low hip-ish roof
    s.box(-5.6,3.6,9.8,12.1,0,0.45,mat='trim')
    for u in (-5.3,-2.3,0.7,3.3): s.column(u,11.85,0.45,3.15,0.09)
    s.roof_hip(-5.8,3.8,9.7,12.3,3.15,3.75,1.2,over=0.1)
    s.brackets(((-5.6,11.9),(3.6,11.9)),2.95,n=7)
    s.dormer(-4.6,9.0,"N",6.9,w=1.15,h=1.7,depth=1.6)  # round-arch dormers (form approx.)
    s.dormer(2.6,9.0,"N",6.9,w=1.15,h=1.7,depth=1.6)
    s.chimney(-7.9,6.1,7.6,10.5,w=0.9); s.chimney(5.9,6.1,7.6,10.5,w=0.9)  # gable-end chimneys + pots
    s.chimney(-4.0,-12.0,6.2,8.8,w=0.85)
    for u,v in ((1.0,-4.3),(3.6,-4.3),(1.0,-1.5),(3.6,-1.5)): s.column(u,v,0,2.9,0.08)  # bathroom trellis posts
    s.cone(2.3,-2.9,0.13,8.25,8.65)  # bathroom roof finial (photo)
    s.band(-8.5,6.5,2.5,9.8,6.05,6.4,mat='trim',off=0.1)  # box cornice

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.7 m, chimney pots to 10.6 m, from 2-story+dormer photos; Overture height 4.01 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
