#!/usr/bin/env python3
"""Lewes Presbyterian Church (100 Kings Highway, Lewes).
Evidence: NPS Text Section 7 (pp.3-4) + Photos pp.1-10 viewed (exterior from
northwest p.1; p.3 is demolished 1728 brick church, NOT modelled; interiors pp.5,7,9).
1832 frame meeting house 45x37 ft, shingled walls, front door with fanlight,
three tall sash windows south and north walls, pitched roof pedimented east/west
with double sash in pediments. 1869 Italianate/Gothic: full-height corner
pilasters, elaborate brackets under eaves, pointed-arch tops to side windows,
small recessed chancel east with Gothic windows. 1886-87 square tower/vestibule
against west wall, pent eave, louvered triple lancets, open belfry double pointed
lancets, broach spire. 1931 vestibule widened 8 ft each side, neo-Georgian door.
1947 closed belfry, wide louvered pointed arches, simple pediments, short
octagonal steeple. Faces Kings Highway in churchyard.
MATCH: chosen 4b89de75 named 'Lewes Presbyterian Church' score 58.5 dist 6.5m
area 1210.9m2 - identity CONFIDENT by name, but footprint is MERGED with the
large Sunday-school/fellowship block extending SE; historic church modelled
only at NW end of footprint, addition flagged not modelled. Frame u=-38deg
(SE along church axis, tower NW to chancel SE), v=NE. Anchor=ring vertex-mean."""
import math, sys
from pathlib import Path
REF="77000394"; NAME="Lewes Presbyterian Church"; GERS="4b89de75-7377-4876-bcd7-4177474dcb80"
ANG=-38; EAVE=5.5; TOTAL=15.8
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.13899644166666, 38.77222804583334)
FOOTPRINTS=[
 {'gersId': '4b89de75-7377-4876-bcd7-4177474dcb80', 'version': 2, 'outline': [[-75.1392392, 38.772371], [-75.1392998, 38.7723101], [-75.139268, 38.7722908], [-75.1392805, 38.7722783], [-75.1391536, 38.7722014], [-75.1391808, 38.7721741], [-75.1391404, 38.7721496], [-75.1391479, 38.7721421], [-75.1387974, 38.7719293], [-75.1386167, 38.7721102], [-75.1386868, 38.7721528], [-75.1386702, 38.7721694], [-75.1387359, 38.7722092], [-75.1387499, 38.7721952], [-75.1387967, 38.7722236], [-75.1388212, 38.772199], [-75.1388774, 38.7722331], [-75.1388879, 38.7722226], [-75.1389945, 38.7722872], [-75.1390079, 38.7722737], [-75.1390781, 38.7723163], [-75.1390853, 38.7723091], [-75.1391895, 38.7723723], [-75.139209, 38.7723527], [-75.1392392, 38.772371]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000008f94884be9c852c07db08c0ddd624340b855b549eac852c06cefae0edb624340475854c4e9c852c03780c86cda6243401d1ec2f8e9c852c08bf4ec03da624340b94780e4e7c852c07476d77ed7624340cb0e9656e8c852c0bc28d599d66243405ae322ade7c852c04bcf4fccd5624340a7f397cce7c852c0b1ae658dd562434045717d0ee2c852c07e294d94ce6243407c4b9418dfc852c03af4cc81d4624340c398993ee0c852c0e6c127e7d5624340827bf9f8dfc852c069fc6772d6624340fe518a0ce1c852c0cdd545c0d7624340b0b44247e1c852c06810d54ad7624340bcd28d0be2c852c085991139d8624340747f5072e2c852c08080b56ad7624340d3c9085ee3c852c0c1b1c288d8624340d913138ae3c852c0b51dae30d8624340baf42f49e5c852c0498f954eda624340ae186481e5c852c0cc8756ddd9624340c0c5d4a7e6c852c07855b142db624340aeb607c6e6c852c09c734b06db624340959c137be8c852c00c6b7418dd624340c493ddcce8c852c018bd0974dc6243408f94884be9c852c07db08c0ddd624340",-75.13899644166666,38.77222804583334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-20,-6,-10.5,1.0,0,5.5); s.roof_gable(-20,-6,-10.5,1.0,5.5,8.6,axis="u",over=0.45)  # 1832 sanctuary 45x37ft
    s.walls(-26,-20,-7.5,-2.0,0,8.5)  # square tower/vestibule west
    s.walls(-26,-20,-10.5,-7.5,0,3.4); s.walls(-26,-20,-2.0,1.0,0,3.4)  # 1931 vestibule widening
    s.roof_shed_u(-26,-20,-10.5,-7.5,4.1,3.4); s.roof_shed_u(-26,-20,-2.0,1.0,4.1,3.4)
    s.walls(-6,-2.5,-8.0,-1.5,0,4.6); s.roof_gable(-6,-2.5,-8.0,-1.5,4.6,6.8,axis="u",over=0.35)  # recessed chancel east
    s.walls(-25.0,-21.0,-6.75,-2.75,8.5,11.3)  # 1947 closed belfry (stage 5: narrowed 5.2x4.7 -> 4.0x4.0, Photo p.1 slender)
    s.band(-25.0,-21.0,-6.75,-2.75,11.02,11.3,mat='trim',off=0.12)  # belfry pediment/cornice band
    s.pyramid(-23,-4.75,2.15,2.15,11.3,11.85,mat='roof'); s.cone(-23,-4.75,1.18,11.7,15.8,mat='roof',seg=8)  # slimmer octagonal steeple
    s.box(-23.09,-22.91,-4.84,-4.66,15.8,16.5,mat='accent')  # finial
    W(((-20,1.0),(-6,1.0)),[0.22,0.5,0.78],1.15,1.2,4.7,'gothic')  # three tall pointed windows NE wall
    W(((-6,-10.5),(-20,-10.5)),[0.22,0.5,0.78],1.15,1.2,4.7,'gothic')  # three SW wall
    W(((-26,-7.5),(-26,-2.0)),[0.5],1.5,0.15,2.9,'door'); W(((-26,-7.5),(-26,-2.0)),[0.5],1.1,4.6,7.4,'gothic')  # west door + lancet stage
    W(((-25.0,-6.75),(-25.0,-2.75)),[0.5],1.5,8.85,10.85,'gothic'); W(((-21.0,-2.75),(-21.0,-6.75)),[0.5],1.5,8.85,10.85,'gothic')
    W(((-25.0,-2.75),(-21.0,-2.75)),[0.5],1.5,8.85,10.85,'gothic'); W(((-21.0,-6.75),(-25.0,-6.75)),[0.5],1.5,8.85,10.85,'gothic')  # narrow louvered belfry arches
    W(((-6,-10.5),(-6,1.0)),[0.42,0.58],0.7,6.0,7.3); W(((-20,1.0),(-20,-10.5)),[0.42,0.58],0.7,6.0,7.3)  # double sash in pediments (Section 7)
    W(((-2.5,-8.0),(-2.5,-1.5)),[0.5],1.3,1.1,4.1,'gothic'); W(((-6,-1.5),(-2.5,-1.5)),[0.5],1.0,1.1,3.9,'gothic'); W(((-2.5,-8.0),(-6,-8.0)),[0.5],1.0,1.1,3.9,'gothic')  # chancel Gothic windows
    W(((-26,1.0),(-26,-2.0)),[0.5],0.95,0.9,2.6,'gothic'); W(((-26,-10.5),(-26,-7.5)),[0.5],0.95,0.9,2.6,'gothic')
    s.chimney(-9,-8.8,6.4,9.3,0.7,mat='accent')  # flue visible Photo p.1
    for u,v in ((-20,1.0),(-20,-10.5),(-6,1.0),(-6,-10.5)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,5.5,mat='trim')  # full-height corner pilasters
    s.band(-20,-6,-10.5,1.0,5.15,5.5,mat='trim',off=0.12); s.band(-26,-20,-7.5,-2.0,5.2,5.55,mat='trim',off=0.14)  # eave/pent-eave bands
    s.brackets(((-20,1.05),(-6,1.05)),5.15,n=12); s.brackets(((-6,-10.55),(-20,-10.55)),5.15,n=12)  # elaborate eave brackets
    s.band(-20,-6,-10.5,1.0,0,0.4,mat='trim',off=0.05)
    # Balcony/railing over the widened vestibule + neo-Georgian door pediment (Photo p.1)
    s.box(-26.35,-25.95,-10.6,1.1,4.18,4.34,mat='trim')
    s.rail(((-26.3,-10.6),(-26.3,1.1)),4.34,5.24,n=24)
    s.rail(((-26.3,-10.6),(-20.2,-10.6)),4.34,5.24,n=12); s.rail(((-20.2,1.1),(-26.3,1.1)),4.34,5.24,n=12)
    s.box(-26.38,-26.0,-6.25,-3.25,2.95,3.12,mat='trim')
    s.roof_gable(-26.4,-25.95,-6.35,-3.15,3.12,3.62,axis='u',over=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Sanctuary eave 5.5/ridge 8.6m, steeple total 15.8m from Photo p.1 proportion vs 45x37ft sanctuary; Overture height 5.62m is merged-block height, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
