#!/usr/bin/env python3
"""Mount Lebanon Methodist Episcopal Church (850 Mount Lebanon Rd., Wilmington).
Evidence: NPS Text Section 7 + Photos viewed. 1834 stone (Brandywine Granite) one-story 40x60 ft centre-aisle church, gable roof, stuccoed 1873 when pitch raised 6:12 to 9:12, frame German-siding vestibule with pointed-arch doors/lancets, 1934 stained lancets + square bell enclosure with pyramidal roof on ridge above entrance; three bays across facade, five along length, all windows pointed lancets; 1952 two-story frame/stucco fellowship hall behind, joined by one-story connector (Photos 1-3).
MATCH: Top candidate 'Mount Lebanon United Methodist Church', score 80.9, dist 3.6 m; footprint 595 m2 includes church+connector+fellowship hall, modelled as such. Anchor = footprint ring vertex-mean, unverified.
Frame u at -68.4 deg from east, v 90 deg CCW. No procedural generator;
explicit dimensions from evidence above. Uncertainties: Hall plan regularised from footprint/Photo 2; stucco colour pale per photos; cemetery not modelled."""
import math, sys
from pathlib import Path
REF="84000845"; NAME='Mount Lebanon Methodist Episcopal Church'; GERS="9e340532-b6ef-43fa-b68b-3a54697e4578"
ANG=-68.4; EAVE=4.6; TOTAL=11.2
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-75.56786104, 39.79855665)
FOOTPRINTS=[
 {'gersId': '9e340532-b6ef-43fa-b68b-3a54697e4578', 'version': 2, 'outline': [[-75.567983, 39.7985535], [-75.5678991, 39.798453], [-75.5678755, 39.7984676], [-75.5678477, 39.7984343], [-75.5677472, 39.7984788], [-75.5677613, 39.7984967], [-75.567688, 39.7985367], [-75.567887, 39.7988088], [-75.56802, 39.7987446], [-75.5679016, 39.7985925], [-75.567983, 39.7985535]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000c66b5ed559e452c09c4d470037e64340627b777558e452c0513239b533e64340c72c7b1258e452c03375b22f34e64340f726e19d57e452c098405b1833e6434051195af855e452c05046a68d34e64340cedb7d3356e452c0623bce2335e643403a950c0055e452c0f093597336e64340b534b74258e452c0e6e0e35d3fe6434055de8e705ae452c0a56d57433de6434026d6f37f58e452c05a2a6f4738e64340c66b5ed559e452c09c4d470037e64340",-75.56786104,39.79855665)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-24,-5.7,-6.1,6.1,0,4.6); s.roof_gable(-24,-5.7,-6.1,6.1,4.6,9.2,axis="u",over=0.35)
    s.walls(-26.7,-24,-2.1,2.1,0,3.3,mat="accent"); s.roof_gable(-26.7,-24,-2.1,2.1,3.3,5.0,axis="u",over=0.25,mat="roof",gable="accent")
    s.walls(-5.7,-2,-1,4,0,3.0); s.roof_shed_u(-5.7,-2,-1,4,3.4,3.0)  # connector
    # stage-5: hall subordinate to 40x60ft church (Photo 2: narrower, eave near
    # church eave, ridge well below church ridge); not an 18m-wide barn block.
    s.walls(-1,11.5,-4.5,6.5,0,5.6); s.roof_gable(-1,11.5,-4.5,6.5,5.6,7.4,axis="u",over=0.3)  # 1952 fellowship hall
    s.box(-23.2,-21.8,-0.7,0.7,9.0,10.2,mat="trim"); s.pyramid(-22.5,0,0.95,0.95,10.2,11.2,mat="roof")  # bell enclosure
def openings(s):
    s.win(((-26.7,-2.1),(-26.7,2.1)),0.5,1.6,0.15,2.9,"gothic")
    for v in (-2.1,2.1): s.win(((-26,-1),(-25,1)) if False else ((-26.2,v),(-24.2,v)),0.5,0.8,0.9,2.9,"gothic")
    for v in (-4.2,4.2): s.win(((-24,v-1),(-24,v+1)),0.5,0.95,1.1,3.8,"gothic")  # facade side bays
    for v in (-6.1,6.1):
        for u in (-21,-17.5,-14,-10.5,-7.5): s.win(((u-1,v),(u+1,v)),0.5,0.95,1.1,3.8,"gothic")
    s.win(((-5.7,-3),(-5.7,3)),0.5,1.1,1.1,3.8,"gothic")  # rear window
    # hall fenestration sparse/small as photographed (Photo 2), not a generic grid
    for u in (2.5,6.5,10): s.win(((u-0.8,6.5),(u+0.8,6.5)),0.5,0.8,3.6,5.0)
    for u in (3.5,8.5): s.win(((u-0.8,6.5),(u+0.8,6.5)),0.5,0.8,1.1,2.5)
    for u in (3,8): s.win(((u-0.8,-4.5),(u+0.8,-4.5)),0.5,0.8,3.6,5.0)
    s.win(((11.5,0.2),(11.5,1.8)),0.5,0.8,3.6,5.0)  # hall far-end upper
    s.win(((11.5,-1.6),(11.5,0)),0.5,0.9,0.15,2.4,"door")
def refine(s):
    s.chimney(-13,6.3,3.5,8.6,w=0.8)  # side chimney, Photo 2
    s.band(-24,-5.7,-6.1,6.1,4.35,4.6,mat="trim",off=0.07)
    s.steps(((-26.7,-2.1),(-26.7,2.1)),0.5,w=2.0,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Church eave 4.6 m; 9:12 roof (1873, raised from 6:12) over 12.2 m width gives ridge ~9.2 m; bell enclosure to 11.2 m. Fellowship hall eave 5.6/ridge 7.4 m, 11 m wide, subordinate (stage-5, Photo 2).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
