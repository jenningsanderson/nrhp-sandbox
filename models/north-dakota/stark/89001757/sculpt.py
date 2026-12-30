#!/usr/bin/env python3
"""US Post Office Dickinson (1917, 1965-66 east addition), 15 E First St. Section 7 + photos viewed: Renaissance/Classical Revival 2-story grey pressed Hebron brick American bond, Ohio sandstone trim, main entrance south/East First facing NP station, 3 first-floor centre windows round-arch transoms/sidelights, dentilled cornice, high brick parapet limestone coping, setback 10ft, 1-story east addition 53ft along First x 80ft deep harmonious brick. Modelled original block + low east addition within footprint. Match: assumptive: nearest 0.7m score 39.3 but Overture name Lily Pad Apartments (converted historic PO inferred); named Dickinson Post Office 28.8m E rejected as current PO, held. Anchor=footprint ring vertex-mean. Frame u at -6deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="89001757"; NAME='US Post Office--Dickinson'; GERS="0c08039f-e628-42ee-9b48-efbe4f91f4d5"
ANG=-6; EAVE=9.6; TOTAL=11.0
WALL=[0.58, 0.55, 0.5, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-102.78431648,46.88006154)
FOOTPRINTS=[
 {"gersId": "0c08039f-e628-42ee-9b48-efbe4f91f4d5", "version": 2, "outline": [[-102.7841684, 46.8800022], [-102.7841483, 46.8801193], [-102.7845386, 46.8801506], [-102.7845587, 46.8800334], [-102.7841684, 46.8800022]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a023a8d02fb259c03bb47ee9a3704740b2ed597c2fb259c0090acdbfa7704740c75c63e135b259c003475dc6a8704740b592b13536b259c0a03138efa4704740a023a8d02fb259c03bb47ee9a3704740",-102.78431648,46.88006154)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(-4.0),v+(0.7)),_th)  # stage-5: centred on footprint extent


def massing(s):
    s.walls(-11,7,-8,8,0,9.6)
    s.walls(-11,7,-8,8,9.6,11.0)                 # high parapet
    s.box(-10.4,6.4,-7.4,7.4,10.2,10.65,mat="roof")
    s.walls(7,15,-8,8,0,5.2)                     # 1965 east addition, flat harmonious block
    s.walls(7,15,-8,8,5.2,5.95)                  # addition parapet (not a shed roof)
    s.box(7.5,14.5,-7.5,7.5,5.45,5.8,mat="roof")
def identity(s):
    for u in (-7.5,-2,3.5):                       # three round-arch centre windows, south front
        s.win(((-11,-8),(7,-8)),(u+11)/18,2.3,1.6,5.1,"arch")
        for du in (-1.55,1.55): s.win(((-11,-8),(7,-8)),(u+du+11)/18,0.55,1.6,4.4)  # sidelights
        s.win(((-11,-8),(7,-8)),(u+11)/18,1.5,6.1,8.9)
    s.win(((-11,-8),(7,-8)),0.5,2.2,0.2,1.7,"door")  # main entrance below centre arch/transom
    for u in (-9.5,5.5): s.win(((-11,-8),(7,-8)),(u+11)/18,1.3,6.1,8.9)
    for u in (-8,-4,0,4):
        s.win(((7,8),(-11,8)),(7-u)/18,1.5,6.1,8.9)
        s.win(((7,8),(-11,8)),(7-u)/18,1.5,1.6,4.6)
    for v in (-4.5,0,4.5): s.win(((15,-8),(15,8)),(v+8)/16,1.6,1.5,4.2)
    for u in (9.5,12.5):
        s.win(((7,-8),(15,-8)),(u-7)/8,1.8,1.5,4.2)
        s.win(((15,8),(7,8)),(15-u)/8,1.8,1.5,4.2)
def finish(s):
    s.band(-11,7,-8,8,9.1,9.6,mat="trim",off=0.18)       # dentilled cornice
    s.brackets(((-11,-8.35),(7,-8.35)),9.1,n=22)
    s.brackets(((7.35,-8),(7.35,8)),9.1,n=18)
    s.band(-11,7,-8,8,10.72,11.05,mat="trim",off=0.12)   # limestone coping
    s.band(-11,7,-8,8,5.45,5.8,mat="trim",off=0.09)      # sandstone string course
    s.band(-11,7,-8,8,0,1.0,mat="roof",off=0.09)
    s.band(7,15,-8,8,5.55,5.95,mat="trim",off=0.1)       # addition coping, harmonious trim
    for u in (-10.6,6.6): s.box(u-0.4,u+0.4,-8.3,-7.9,0,9.6,mat="trim")  # corner pilasters
    s.steps(((-11,-8),(7,-8)),0.5,w=3.4,top=0.45,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m/parapet 11m 2-story form; Overture height 6.63m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
