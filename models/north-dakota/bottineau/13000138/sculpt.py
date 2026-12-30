#!/usr/bin/env python3
"""Swedish Zion Lutheran Church (1914), Souris vicinity. Section 7 read (Photos not digitized): Late Gothic Revival granite stone church, 29ft wide, length + steeple height just under 50ft, nave ~23ft sq + 12x23ft chancel, small entrance foyer appended serving as steeple foundation (west, entrance view to Turtle Mtns), buttresses, Gothic/lancet arched windows (10) + doorway, cedar shingle gable roof, concrete sills, multi-coloured rough-hewn granite walls. Match: certain reassignment: nomination lat/lon 48-59-10.10N 100-37-17.46W converts onto this footprint 212m S of census point; size 13x9.3m vs 48x29ft church. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="13000138"; NAME='Swedish Zion Lutheran Church'; GERS="5eb09cc8-6d0d-4eee-b98f-6858349386f9"
ANG=0; EAVE=4.6; TOTAL=15.0
WALL=[0.52, 0.5, 0.47, 1]; ROOF=[0.4, 0.32, 0.24, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-100.62181596,48.98617034)
FOOTPRINTS=[
 {"gersId": "5eb09cc8-6d0d-4eee-b98f-6858349386f9", "version": 4, "outline": [[-100.6218872, 48.9861375], [-100.6217118, 48.9861351], [-100.6217091, 48.9862196], [-100.6218845, 48.986222], [-100.6218872, 48.9861375]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004473f8ffcc2759c0faedebc0397e484063224a20ca2759c006f8c9ac397e48400a08f714ca2759c04c56a0713c7e4840ea58a5f4cc2759c0404cc2853c7e48404473f8ffcc2759c0faedebc0397e4840",-100.62181596,48.98617034)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-3.6,6.6,-4.4,4.4,0,4.6)             # nave+chancel stone rectangle
    s.walls(-6.6,-3.6,-2.2,2.2,0,7.2)            # west foyer/steeple base
    s.roof_gable(-3.6,6.6,-4.4,4.4,4.6,7.8,axis="u",over=0.35)
    s.walls(-5.9,-4.3,-1.5,1.5,7.2,10.6)         # steeple stage
    s.pyramid(-5.1,0,1.9,1.9,10.6,15.0)          # spire
def identity(s):
    s.win(((-6.6,-2.2),(-6.6,2.2)),0.5,1.5,0.15,3.2,"gothic")  # west door
    for u in (-1.5,1.0,3.5,5.6):
        s.win(((-3.6,-4.4),(6.6,-4.4)),(u+3.6)/10.2,0.95,1.7,4.1,"gothic")
        s.win(((6.6,4.4),(-3.6,4.4)),(6.6-u)/10.2,0.95,1.7,4.1,"gothic")
    s.win(((6.6,-4.4),(6.6,4.4)),0.5,1.1,1.7,4.1,"gothic")     # chancel east
    s.win(((-5.9,-1.5),(-5.9,1.5)),0.5,0.8,8.2,10.0,"gothic")  # belfry
def finish(s):
    for u in (-3.6,-0.2,3.2,6.6):
        s.box(u-0.4,u+0.4,-5.05,-4.35,0,3.6,mat="wall")         # buttresses S
        s.box(u-0.4,u+0.4,4.35,5.05,0,3.6,mat="wall")
    s.band(-3.6,6.6,-4.4,4.4,0,0.7,mat="trim",off=0.08)         # thicker base tier
    s.box(-5.25,-4.95,-0.12,0.12,15.0,15.9,mat="trim")          # cross
    s.box(-5.5,-4.7,-0.12,0.12,15.45,15.68,mat="trim")
    s.steps(((-6.6,-2.2),(-6.6,2.2)),0.5,w=2.0,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/steeple 15.0m (just under 50ft per nomination).',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
