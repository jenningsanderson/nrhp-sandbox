#!/usr/bin/env python3
"""St. Paul's Episcopal Church (E. Pine St., Georgetown). Evidence: NPS Text Sec.7 + Photos 1-6 exterior viewed. Three-bay rectangular brick church, gable roof flared eaves, tall Gothic steeple/spire with pent eaves + cross gables from centre front bay, stepped buttresses, lancets with quatrefoil tracery (front flanking + 3/side), apse rear with lean-to wings, massive rose window over altar (rear), modern vestibule/arch portal. MATCH: top candidate exact name score 55.8 dist 9.2 area 699.8; footprint merges church NW + 1940s addition/hall SE - church only modelled. Anchor unverified.
Frame u at -41 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000649"; NAME="St. Paul's Episcopal Church"; GERS="c352b033-5d58-426f-a986-061609760fe9"
ANG=-41; EAVE=5.2; TOTAL=19.0
WALL=[0.56, 0.3, 0.23, 1]; ROOF=[0.28, 0.29, 0.32, 1]; ACCENT=[0.16, 0.22, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-75.38253207307693, 38.690521838461535)
FOOTPRINTS=[
 {'gersId': 'c352b033-5d58-426f-a986-061609760fe9', 'version': 2, 'outline': [[-75.3827811, 38.6907023], [-75.3828275, 38.6906639], [-75.3827956, 38.6906405], [-75.382819, 38.6906212], [-75.3826537, 38.6904993], [-75.3825839, 38.690557], [-75.3825363, 38.6905219], [-75.382578, 38.6904874], [-75.3825013, 38.690431], [-75.3825114, 38.6904227], [-75.3824339, 38.6903657], [-75.3824199, 38.6903773], [-75.3823581, 38.6903319], [-75.3823175, 38.6903656], [-75.3822988, 38.6903519], [-75.3822764, 38.6903706], [-75.3823544, 38.6904278], [-75.3822912, 38.6904803], [-75.382429, 38.6905813], [-75.3824448, 38.6905681], [-75.3824805, 38.6905943], [-75.3824998, 38.6905782], [-75.3825706, 38.6906302], [-75.3825945, 38.6906104], [-75.3827238, 38.6907055], [-75.3827529, 38.6906815], [-75.3827811, 38.6907023]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001b000000b9814c7c7fd852c0d0e2d6ee685843409b20ea3e80d852c08f83b7ac675843405fc31db97fd852c084656ce8665843406552431b80d852c04ff685466658434061ccf1657dd852c098b4f34762584340799e2e417cd852c00e83f92b645843401a8288797bd852c0fdd5880563584340d28a6f287cd852c069a620e4615843405c8bbbe67ad852c08192020b60584340385618117bd852c0407562c55f5843406e5809cc79d852c0dce33be75d584340bcf5509179d852c04db38a485e58434016b71b8e78d852c059f1b2cb5c58434010ccd1e377d852c0472465e65d58434034d3629577d852c0a19d78735d58434016026f3777d852c0598f56105e584340d4de967e78d852c0e79f2af05f5843401c63827577d852c0218491a861584340b0027cb779d852c0555dd1f7645843409e21c1f979d852c09794168964584340e5b67d8f7ad852c0eaa6de646558434080ee70e07ad852c04f2ad0dd645843404fda65097cd852c0a2500592665843404948a46d7cd852c08423edeb65584340a719f78b7ed852c06bd5ae0969584340bffc04067fd852c0e2395b4068584340b9814c7c7fd852c0d0e2d6ee68584340",-75.38253207307693,38.690521838461535)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(-30,-2,-7.6,5.6,0,0.4,mat='trim')
    s.walls(-26,-8,-7,5,0,5.2)  # nave, front NW (u-), apse SE (u+)
    s.roof_gable(-26,-8,-7,5,5.2,9.2,axis="u",over=0.55)  # flared eaves
    s.walls(-29.5,-25,-3,1.5,0,10.2)  # centre-front steeple tower
    s.walls(-29.05,-25.45,-2.55,1.05,10.2,12.3)  # inset belfry stage (Photos 1/5)
    s.pyramid(-27.25,-0.75,1.6,1.6,12.3,18.6,mat='roof')  # tall slender spire, inset from tower
    # cross-gablets at spire base on all four faces (pent eaves/cross gables, Sec.7)
    s.roof_gable(-29.45,-26.9,-2.35,0.85,12.3,13.9,axis="u",over=0.12)
    s.roof_gable(-27.6,-25.05,-2.35,0.85,12.3,13.9,axis="u",over=0.12)
    s.roof_gable(-28.85,-25.65,-2.95,-0.55,12.3,13.9,axis="v",over=0.12)
    s.roof_gable(-28.85,-25.65,-0.95,1.45,12.3,13.9,axis="v",over=0.12)
    s.walls(-8,-2.5,-5,3,0,4.6)  # apse
    s.roof_gable(-8,-2.5,-5,3,4.6,7.8,axis="u",over=0.45)
    s.walls(-8,-3,-7,-5,0,3.0); s.walls(-8,-3,3,5,0,3.0)  # lean-to apse wings
    s.roof_shed_v(-8,-3,-7,-5,2.7,3.4); s.roof_shed_v(-8,-3,3,5,3.4,2.7)
    s.walls(-30.3,-29.5,-2.2,0.7,0,3.4)  # modern vestibule at front
    s.roof_gable(-30.3,-29.5,-2.2,0.7,3.4,4.6,axis="u",over=0.2)
def openings(s):
    s.win(((-30.35,-1.6),(-30.35,0.1)),0.5,1.35,0.2,2.9,"gothic")  # arched main portal
    for v in (-5.2,3.4): s.win(((-26.05,v-0.8),(-26.05,v+0.8)),0.5,1.0,1.3,4.4,"gothic")  # front flanking lancets
    for v in (-1.55,0.05): s.win(((-29.55,v-0.4),(-29.55,v+0.4)),0.5,0.65,5.6,8.2,"gothic")  # paired tower lancets
    for v in (-1.6,0.1): s.win(((-29.1,v-0.38),(-29.1,v+0.38)),0.5,0.6,10.45,12.05,"gothic")  # paired belfry lancets, front
    for u in (-28.0,-26.5):  # paired belfry lancets, both sides
        s.win(((u-0.38,-2.6),(u+0.38,-2.6)),0.5,0.6,10.45,12.05,"gothic")
        s.win(((u-0.38,1.1),(u+0.38,1.1)),0.5,0.6,10.45,12.05,"gothic")
    for v,sgn in ((-7,1),(5,-1)):  # three lancets each nave side
        for u in (-22,-17,-12): s.win(((u-0.75,v),(u+0.75,v)),0.5,0.95,1.3,4.4,"gothic")
    s.win(((-2.4,2.0),(-2.4,-4.0)),0.5,2.9,3.85,6.75,"disc")  # massive rose window over altar, rear gable
    s.win(((-2.4,0.2),(-2.4,-1.8)),0.5,1.5,1.1,3.95,"gothic")  # tall lancet below rose (Photo 6)
    for v in (-6,4):  # paired small lancets, lean-to wings
        for u in (-6.2,-4.8): s.win(((u-0.4,v),(u+0.4,v)),0.5,0.5,1.2,2.6,"gothic")
def refine(s):
    for v in (-3.35,1.85):  # stepped buttresses at tower front corners
        s.box(-30.1,-29.3,v-0.45,v+0.45,0,3.2,mat='wall'); s.box(-29.9,-29.3,v-0.38,v+0.38,3.2,6.2,mat='wall')
        s.box(-29.7,-29.3,v-0.3,v+0.3,6.2,8.6,mat='wall')
    for u,v in ((-26,-7.3),(-26,5.3),(-8,-7.3),(-8,5.3)):
        s.box(u-0.4,u+0.4,v-0.35,v+0.35,0,3.4,mat='wall')
    s.band(-29.5,-25,-3,1.5,8.45,8.75,mat='trim',off=0.1)
    s.band(-29.5,-25,-3,1.5,10.0,10.3,mat='trim',off=0.16)  # pent eave below belfry
    s.band(-29.05,-25.45,-2.55,1.05,12.05,12.32,mat='trim',off=0.12)  # belfry cornice
    s.band(-26,-8,-7,5,4.9,5.2,mat='trim',off=0.09)
    s.box(-27.38,-27.12,-0.88,-0.62,18.6,19.45,mat='trim')  # spire cross
    s.box(-27.65,-26.85,-0.85,-0.65,19.05,19.22,mat='trim')
    s.steps(((-30.3,-2.2),(-30.3,0.7)),0.5,w=2.0,top=0.4,n=2)

def build():
    s=_sculptor(); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 5.2/ridge 9.2 m, tower to belfry 11.0 m, spire to 18.6 m + cross 19.0 m, from Photo 1 proportions vs ~12 m nave width. Overture height 4.83 m approx eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
