#!/usr/bin/env python3
"""U.S. Inspection Station--North Troy, Vermont (14000610), Troy, Orleans County, VT.
Evidence: Rectangular 1.5-story steep side-gabled Colonial Revival station, American-bond brick, 5-bay symmetrical front, centred paired doors, 12/12 sash with gauged jack arches/marble keystones and sills.
Evidence: Flat-roofed metal porte-cochere centred in front; shed dormer 3 bays 8/8 in front roof, larger 4-bay shed dormer rear, brick chimney behind ridge.
Evidence: 1-story 4-bay garage wings flank both ends: aluminum clapboard, eaveless hipped roofs, garage doors with transom panels. Photos show white wings, brick centre, canopy.
Match: Chosen 360cf45b score106.4 point-in-footprint name-sim 0.66, 39.9m N-S complex = station + flanking garage wings; rejected f586a1a3 (1.1m rectangle) as fragment/neighbour and 3aa83772 (100.9m, current station) as later building north.
Footprint problem: merged complex: footprint merges brick station, both 1-story garage wings and porte-cochere, with oversize south tail; modelled as documented complex, tail not built as mass
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 22 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix
(after independent stage-3 judge, HELD): white clapboard garage wings,
symmetrical 4-bay wings, true shed dormers front/rear, square-beam canopy."""
import sys
from pathlib import Path
REF="14000610"; NAME='U.S. Inspection Station--North Troy, Vermont'; GERS="360cf45b-1085-4f98-a6cd-5d27babfc572"
ANG=22; EAVE=4.8; TOTAL=8.2
WALL=[0.56, 0.29, 0.21]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.88, 0.87, 0.82]; TEXTURE="brick"
ANCHOR=(-72.41535768, 45.00566251)
FOOTPRINTS=[
 {'gersId': '360cf45b-1085-4f98-a6cd-5d27babfc572', 'version': 1, 'outline': [[-72.415375, 45.005806], [-72.415456, 45.0057826], [-72.415427, 45.0057324], [-72.4154681, 45.0057206], [-72.4154314, 45.005657], [-72.4153878, 45.0056695], [-72.4152608, 45.0054491], [-72.4151823, 45.0054717], [-72.4152468, 45.0055857], [-72.4153416, 45.0057505], [-72.415375, 45.005806]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000dd240681951a52c06f0f4240be804640543bc3d4961a52c064f1f67bbd80464006b8205b961a52c08843dbd6bb80464000828307971a52c0edf4de73bb804640d12e956d961a52c02aff5a5eb9804640130ab6b6951a52c0d78a36c7b9804640e4d308a2931a52c075255d8eb28046403218c858921a52c0da46f24bb380464032715067931a52c0a2693f08b7804640c62aeff4941a52c0c3b7b06ebc804640dd240681951a52c06f0f4240be804640",-72.41535768,45.00566251)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-4.5,3.5,-3,7,0,4.8); s.roof_gable(-4.5,3.5,-3,7,4.8,8.2,axis="v")
    # symmetrical white aluminum-clapboard garage wings (trim, not brick wall),
    # 9 m each flank (was asymmetric 8 m / 13 m brick-textured)
    s.walls(-3.5,4.5,7,16,0,3.6,mat="trim"); s.roof_hip(-3.5,4.5,7,16,3.6,5.2,inset=3.2)
    s.walls(-3.5,4.5,-12,-3,0,3.6,mat="trim"); s.roof_hip(-3.5,4.5,-12,-3,3.6,5.2,inset=3.2)
    s.box(-8.2,-4.5,-1,5,3.85,4.25,mat="roof")  # flat metal porte-cochere canopy
    s.box(-8.25,-7.95,-1.05,5.05,3.55,3.9,mat="trim")  # canopy front beam/fascia
    for v in (-0.6,4.6):  # square metal beams, not round columns
        s.box(-8.05,-7.7,v-0.18,v+0.18,0,3.85,mat="trim")
    s.win(((-4.5,-3),(-4.5,7)),0.5,1.8,0.2,3.1,"door")
    for t in (0.12,0.3,0.7,0.88): W(((-4.5,-3),(-4.5,7)),(t,),1.05,1.2,3.2)
    for t in (0.15,0.38,0.62,0.85):
        W(((3.5,-3),(3.5,7)),(t,),1.0,1.2,3.2)
    # four garage bays per wing, doors with transom panels
    for vc in (8.3,10.45,12.6,14.75,-10.7,-8.55,-6.4,-4.25):
        s.box(-3.66,-3.44,vc-0.85,vc+0.85,0.15,2.7,mat="accent")
        s.box(-3.7,-3.42,vc-0.85,vc+0.85,2.78,3.22,mat="roof")  # transom panel
    W(((-3.5,16),(4.5,16)),(0.35,0.65),0.95,1.2,2.8)
    W(((-3.5,-12),(4.5,-12)),(0.35,0.65),0.95,1.2,2.8)
    # true aluminum-clapboard shed dormers: 3-bay 8/8 front, 4-bay rear,
    # shed roofs dying into the main slopes below the ridge
    s.walls(-4.2,-1.7,-0.1,4.1,4.95,6.55,mat="trim",sides="NSW")
    s.roof_shed_u(-4.35,-1.55,-0.25,4.25,6.5,7.35,over=0.08)
    for v in (0.65,2.0,3.35): W(((-4.2,-0.1),(-4.2,4.1)),((v+0.1)/4.2,),0.8,5.25,6.35)
    s.walls(0.7,3.2,-0.6,4.6,4.95,6.55,mat="trim",sides="NSE")
    s.roof_shed_u(0.55,3.35,-0.75,4.75,7.35,6.5,over=0.08)
    for v in (0.05,1.35,2.65,3.95): W(((3.2,-0.6),(3.2,4.6)),((v+0.6)/5.2,),0.8,5.25,6.35)
    s.chimney(1.8,2,7.0,9.0,w=0.9,mat="wall")
    s.band(-4.5,3.5,-3,7,4.45,4.8,mat="trim",off=0.1)
    s.box(-8.3,-8.05,-0.8,4.8,4.25,4.75,mat="accent")  # canopy sign band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/ridge 8.2m from 1.5-story station photos; Overture height 6.3m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
