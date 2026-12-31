#!/usr/bin/env python3
"""Rollinsford Grade School (15000670), 487 Locust St., Rollinsford.
Evidence read/viewed: NPS nomination Section 7 + photos. 1936 Colonial Revival, T-shaped two-story gabled brick school facing east, symmetrical windows (12/12), classical center entrance with fluted pilasters/entablature/arch, square cupola with copper domed roof + weathervane, north/south gable-end entrances with pedimented surrounds, two-story gabled gymnasium/auditorium extending west from rear (4 large 9/9 windows each side, tall square chimney at valley), 1965 one-story flat-roof annex extending north beyond main block with window bands, 1998 one-story kindergarten further north. Photos in Text PDF viewed (1937 front/rear); Photos PDF not digitized.
MATCH: Top candidate score 115.0, dist 0.0 m, name-sim 1.00 'Rollinsford Grade School', area 1899.5 m2; footprint decomposes as main block east (u17..37,v-30..5), gym west, annex north, kindergarten NW - entrance/gym centerlines align at v=-12.2. Confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23.2 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000670"; NAME="Rollinsford Grade School"; GERS="6edec7a0-5ec9-45fe-a2d1-8e1a99e362f2"
ANG=23.2; EAVE=7.6; TOTAL=13.2
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-70.82397618333333,43.231869083333336)
FOOTPRINTS=[
 {'gersId': '6edec7a0-5ec9-45fe-a2d1-8e1a99e362f2', 'version': 2, 'outline': [[-70.8242271, 43.2321219], [-70.8243708, 43.2320767], [-70.8242972, 43.2319524], [-70.8242736, 43.2319598], [-70.8241665, 43.2317792], [-70.8241193, 43.2317941], [-70.8240383, 43.2316574], [-70.8239041, 43.2316996], [-70.8238947, 43.2316837], [-70.8236769, 43.2317523], [-70.8236365, 43.2316841], [-70.823412, 43.2317547], [-70.8235837, 43.2320444], [-70.8239168, 43.2319397], [-70.8238748, 43.2318688], [-70.8239563, 43.2318431], [-70.8240668, 43.2320298], [-70.8241559, 43.2320018], [-70.8242271, 43.2321219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000086be0523c0b451c0bb97a02bb69d4540c071be7dc2b451c0f15476b0b49d4540cd0b0b49c1b451c0461dc29db09d454032bd0ee6c0b451c04c7ed5dbb09d45405dfdd824bfb451c04ff2d9f0aa9d45402860e05ebeb451c0f073d76dab9d4540b149230bbdb451c02e701ef3a69d4540942243d8bab451c0863f1e55a89d454041f6d5b0bab451c01542bdcfa79d45401ffe501fb7b451c0eaa2320faa9d4540afd2dd75b6b451c0694018d3a79d454093c83ec8b2b451c0df985423aa9d454032416898b5b451c0279c82a1b39d454000a8870dbbb451c070123933b09d4540e87f5e5dbab451c03c7b78e0ad9d4540537534b3bbb451c0d126e208ad9d45400aeeac82bdb451c045590927b39d45408c5363f8beb451c07bce273cb29d454086be0523c0b451c0bb97a02bb69d4540",-70.82397618333333,43.231869083333336)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(17.2,37.1,-29.6,5.3,0,7.6)  # main block, east facade at u=37.1
    s.roof_gable(17.2,37.1,-29.6,5.3,7.6,10.8,axis='v',over=0.4)
    s.walls(-13.8,17.2,-21.4,-3.0,0,8.0)  # gymnasium/auditorium west of rear
    s.roof_gable(-13.8,17.2,-21.4,-3.0,8.0,11.0,axis='u',over=0.4)
    s.walls(-18.1,7.5,-3.0,19.2,0,3.8)  # 1965 annex, extends north
    s.box(-18.3,7.7,-3.2,19.4,3.8,4.1,mat='roof')
    s.walls(-20.4,-7.6,19.2,33.7,0,3.6)  # 1998 kindergarten
    s.box(-20.6,-7.4,19.0,33.9,3.6,3.9,mat='roof')
    s.box(25.2,29.2,-14.2,-10.2,10.2,11.8,mat='trim')  # cupola base
    s.pyramid(27.2,-12.2,2.2,2.2,11.8,13.2,mat='accent')  # copper domed cupola roof (approx.)

    E=((37.1,-29.6),(37.1,5.3))
    for i in range(12):
        if i in (5,6): continue
        for y in (1.2,4.6): s.win(E,(i+0.5)/12,1.4,y,y+2.0)
    s.win(E,0.5,1.8,0,3.0,'door')  # classical center entrance
    s.win(E,0.5,1.4,4.6,6.6)
    for seg in (((17.2,5.3),(37.1,5.3)),((37.1,-29.6),(17.2,-29.6))):  # N/S gable ends
        s.win(seg,0.5,1.6,0,2.8,'door'); s.win(seg,0.5,1.2,8.2,9.6)
        for t in (0.2,0.8):
            s.win(seg,t,1.3,1.2,3.2); s.win(seg,t,1.3,4.6,6.6)
    GN=((-13.8,-3.0),(17.2,-3.0)); GS=((17.2,-21.4),(-13.8,-21.4))
    for seg in (GN,GS):
        for i in range(4): s.win(seg,(i+0.5)/4,3.0,2.5,6.5)  # four large gym windows/side
    AW=((-18.1,19.2),(-18.1,-3.0)); AE=((7.5,-3.0),(7.5,19.2))
    for i in range(6): s.win(AW,(i+0.5)/6,2.4,1.4,3.0)  # annex window bands
    for i in range(5): s.win(AE,(i+0.5)/5,2.4,1.4,3.0)
    KW=((-20.4,33.7),(-20.4,19.2)); KN=((-20.4,33.7),(-7.6,33.7))
    for t in (0.3,0.7): s.win(KW,t,2.0,1.2,2.8)
    s.win(KN,0.5,1.4,0,2.6,'door')

    s.box(37.1,38.0,-14.7,-9.7,3.4,3.9,mat='trim')  # entrance entablature/portico roof
    s.column(37.8,-14.4,0,3.4,0.14); s.column(37.8,-10.0,0,3.4,0.14)
    s.steps(E,0.5,w=2.6,top=0.6,n=3)
    s.band(17.2,37.1,-29.6,5.3,7.2,7.6,mat='trim',off=0.08)  # wood cornice
    s.chimney(10.0,-4.5,8.0,13.0,1.2)  # tall square gym chimney at valley
    s.cone(27.2,-12.2,0.12,13.2,13.9,mat='trim',seg=8)  # weathervane finial
    s.band(-18.1,7.5,-3.0,19.2,3.55,3.8,mat='trim',off=0.06)  # annex metal fascia
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.6/ridge 10.8 two stories; gym eave 8.0/ridge 11.0; annex/kindergarten 3.8/3.6 flat; total 13.2 cupola.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
