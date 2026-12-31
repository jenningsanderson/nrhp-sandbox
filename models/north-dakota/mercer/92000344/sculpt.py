#!/usr/bin/env python3
"""Fred Krause House, 321 W Main St, Hazen. Section 7 + photos viewed: 2-story frame American Foursquare, roughly square, hipped roof deep soffit (2ft overhang) asphalt shingles, symmetrical massing, intact siding, 2-story front (north) porch+balcony spanning facade on 6 square columns, central entry flanked broad plate-glass windows with beveled/leaded transoms, shutters, central brick chimney, rear laundry/garage additions elongating plan south, poured concrete foundation. Match: certain: point-in-footprint score 90. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="92000344"; NAME='Krause, Fred, House'; GERS="db54ef92-3ba1-400a-8478-a7d107afccde"
ANG=0; EAVE=7.0; TOTAL=9.8
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-101.62909901333333,47.294194653333335)
FOOTPRINTS=[
 {"gersId": "db54ef92-3ba1-400a-8478-a7d107afccde", "version": 2, "outline": [[-101.6291524, 47.2942556], [-101.6291524, 47.294171], [-101.6292134, 47.294171], [-101.6292134, 47.2941114], [-101.6291041, 47.2941114], [-101.6291041, 47.2940964], [-101.6289955, 47.2940964], [-101.6289955, 47.294171], [-101.6290243, 47.294171], [-101.6290243, 47.2942556], [-101.6290344, 47.2942556], [-101.6290344, 47.2942711], [-101.6291423, 47.2942711], [-101.6291423, 47.2942556], [-101.6291524, 47.2942556]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000cb8c6d08446859c01a55e12aaaa54740cb8c6d08446859c03f373465a7a547401ecd4708456859c03f373465a7a547401ecd4708456859c0bd303e71a5a54740e4d1d73d436859c0bd303e71a5a54740e4d1d73d436859c088ef69f3a4a5474032755776416859c088ef69f3a4a5474032755776416859c03f373465a7a54740ea3823ef416859c03f373465a7a54740ea3823ef416859c01a55e12aaaa54740c6038019426859c01a55e12aaaa54740c6038019426859c03854e7acaaa54740efc110de436859c03854e7acaaa54740efc110de436859c01a55e12aaaa54740cb8c6d08446859c01a55e12aaaa54740",-101.62909901333333,47.294194653333335)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(0),v+(-0.9)),_th)  # stage-5: centred on footprint extent



def massing(s):
    s.walls(-5.4,5.4,-3.5,5.5,0,7.0)
    s.roof_hip(-5.4,5.4,-3.5,5.5,7.0,9.8,3.4,over=0.6)
    s.walls(-3.6,3.6,-8.6,-3.5,0,3.4)
    s.roof_hip(-3.6,3.6,-8.6,-3.5,3.4,4.8,2.4,over=0.35)
    s.box(-5.55,5.55,5.5,8.05,0.25,0.5,mat="trim")   # porch deck
    s.box(-5.4,5.4,5.5,8.0,3.35,3.6,mat="roof")
    s.box(-5.4,5.4,5.5,8.0,6.7,6.95,mat="roof")
def identity(s):
    s.win(((-5.4,5.5),(5.4,5.5)),0.5,1.5,0.2,3.0,"door")
    for u in (-3.4,3.4):
        s.win(((-5.4,5.5),(5.4,5.5)),(u+5.4)/10.8,2.0,0.9,3.1)  # plate glass
        s.box(u-1.05,u+1.05,5.52,5.68,3.12,3.34,mat="trim")      # leaded transom band
    for u in (-3.6,0,3.6):
        s.win(((-5.4,5.5),(5.4,5.5)),(u+5.4)/10.8,1.2,4.1,6.4)
        for du in (-0.85,0.85): s.box(u+du-0.22,u+du+0.22,5.52,5.66,4.1,6.4,mat="roof")  # shutters
    for v in (-1.5,1.5,4.0):
        for h0,h1 in ((1.1,3.1),(4.1,6.4)):
            s.win(((5.4,-3.5),(5.4,5.5)),(v+3.5)/9,1.1,h0,h1)
            s.win(((-5.4,5.5),(-5.4,-3.5)),(5.5-v)/9,1.1,h0,h1)
    for u in (-2.2,2.2): s.win(((-3.6,-8.6),(3.6,-8.6)),(u+3.6)/7.2,1.1,1.2,2.8)  # rear addition
    s.win(((-3.6,-8.6),(3.6,-8.6)),0.5,1.1,0.15,2.6,"door")
    for v in (-7.2,-5.2):
        s.win(((3.6,-8.6),(3.6,-3.5)),(v+8.6)/5.1,1.0,1.2,2.8)
        s.win(((-3.6,-3.5),(-3.6,-8.6)),(-3.5-v)/5.1,1.0,1.2,2.8)
def finish(s):
    for u in (-5.0,-3.0,-1.0,1.0,3.0,5.0):
        s.column(u,7.78,0.5,6.7,0.2,mat="trim")              # six square porch columns, readable
        s.box(u-0.3,u+0.3,7.5,8.06,3.6,3.85,mat="trim")      # balcony-level capitals/bases
    s.rail(((-5.4,7.95),(5.4,7.95)),3.6,4.6,n=30)           # balcony railing
    s.rail(((-5.4,7.95),(5.4,7.95)),0.5,1.45,n=30)          # lower porch railing
    for x in (-5.35,5.35):
        s.rail(((x,5.6),(x,7.95)),3.6,4.6,n=7); s.rail(((x,5.6),(x,7.95)),0.5,1.45,n=7)
    s.chimney(0,1.0,8.2,10.4,0.85,mat="wall")
    s.band(-5.4,5.4,-3.5,5.5,0,0.7,mat="roof",off=0.07)
    s.steps(((-5.4,8.05),(5.4,8.05)),0.5,w=2.2,top=0.5,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 9.8m from 2-story Foursquare form.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
