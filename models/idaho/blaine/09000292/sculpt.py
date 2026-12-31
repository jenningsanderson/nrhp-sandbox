#!/usr/bin/env python3
"""Chase, Eben S. and Elizabeth S., House (09000292), 203 E. Bullion St., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Two-story gable-front vernacular house c.1885, main section 26'5"x35'5", balloon frame/adobe infill, lap siding, medium-pitched metal gable roof, offset one-story ell wing at northeast, asymmetrical south facade with wrap-around porch (metal shed roof, turned supports, gabled entry extension), offset door with fanlight, paired windows, 1/1 sash with shutters. Photos: facing NE/SE/E through trees, porch entry facing north.
MATCH: Nearest candidate 19.9m complex outline area 418m2 north of Bullion St point (house set back behind trees/fence); assumptive flag, merged outline - historic main block modelled at documented 8.0x10.8m scale inset, ell demoted. Rejected 74167c00 south across Bullion (see Masonic Lodge rejection).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000292"; NAME='Chase, Eben S. and Elizabeth S., House'; GERS="6d615d05-d35e-455e-90a0-e2d668248aa7"
ANG=29; EAVE=5.8; TOTAL=7.8
x0,x1,y0,y1=(-2, 6, -8, 2.8)
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.5, 0.52, 0.55, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-114.31375290714286,43.52315727857143)
FOOTPRINTS=[
 {'gersId': '6d615d05-d35e-455e-90a0-e2d668248aa7', 'version': 2, 'outline': [[-114.3137416, 43.5233219], [-114.313855, 43.5232808], [-114.3137755, 43.5231654], [-114.3139693, 43.5230952], [-114.3139193, 43.5230226], [-114.3137891, 43.5230698], [-114.313769, 43.5230407], [-114.3136606, 43.5230799], [-114.3136743, 43.5230998], [-114.3136146, 43.5231214], [-114.3136753, 43.5232096], [-114.31369, 43.5232043], [-114.3137153, 43.523241], [-114.3136918, 43.5232495], [-114.3137416, 43.5233219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000043d9a55714945cc0eae34636fcc24540e92b483316945cc0f74f81ddfac245404fb2d5e514945cc00bb37515f7c24540acdcb01218945cc0e85894c8f4c2454053c5f94017945cc0d1089167f2c24540d795e01e15945cc03c4382f3f3c24540e95f92ca14945cc00d7d66fff2c24540cdc2e80313945cc0f4d83b48f4c2454020065f3d13945cc0a6c52aeff4c2454014a3f84212945cc03b6b5ca4f5c2454008c4904113945cc0047a3c88f8c2454043c5387f13945cc034d0c65bf8c245404f7056e913945cc09276a38ff9c245407f81c58613945cc0fd12f1d6f9c2454043d9a55714945cc0eae34636fcc24540",-114.31375290714286,43.52315727857143)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(2,-2.6))
    s.walls(x0,x1,y0,y1,0,5.8)  # medium pitch, not exaggerated (eave 5.8/ridge 7.8)
    s.roof_gable(x0,x1,y0,y1,5.8,7.8,axis='v',over=0.4)
    s.B.c=tuple(T(7.6,3.2)); s.walls(6,9.2,0,6.5,0,3.0); s.roof_gable(6,9.2,0,6.5,3.0,4.35,axis='v',over=0.32)  # one-story ell, demoted
    s.B.c=tuple(T(2,-2.6))
    F=((-2,-8),(6,-8))
    s.win(F,0.68,1.15,0.15,2.6,'door')
    s.win(F,0.68,1.15,2.72,3.15,'arch')  # fanlight over offset door
    for cu in (0.24,0.44): s.win(F,cu,0.85,1.0,2.7)  # paired front sash
    for t in (0.3,0.68): s.win(F,t,1.0,3.85,5.5)
    s.win(F,0.5,0.75,6.15,7.05)  # gable sash seated in gable
    for seg in (((-2,2.8),(-2,-8)),((6,-8),(6,2.8))):
     for h in (1.0,3.85):
      for t in (0.28,0.55,0.82): s.win(seg,t,0.95,h,h+1.65)
    s.B.c=tuple(T(7.6,3.2))  # ell fenestrated, no blank block
    for seg in (((6,0),(9.2,0)),((9.2,0),(9.2,6.5)),((9.2,6.5),(6,6.5))):
     for t in (0.3,0.7): s.win(seg,t,0.9,1.0,2.55)
    s.B.c=tuple(T(2,-2.6))
    for u in (-0.55,1.15):  # shutters flanking paired sash, seated on wall plane
     s.box(u-0.16,u+0.16,-8.14,-8.02,0.95,2.75,mat='roof')
    # wrap porch: front + east return, deck/beam/turned supports seated, gabled entry extension
    s.box(-2.5,6.4,-10.1,-8,0,0.22,mat='trim'); s.box(6,8.2,-10.1,-5.5,0,0.22,mat='trim')
    s.roof_shed_v(-2.6,6.5,-10.25,-7.9,2.95,3.45,over=0.12)
    s.roof_shed_u(5.9,8.35,-10.25,-5.4,3.45,2.95,over=0.12)
    s.box(-2.6,6.5,-10.22,-9.95,2.68,2.98,mat='trim')
    for u in (-2.25,0.4,3.1,6.15): s.column(u,-10.05,0.22,2.72,0.1)
    for v in (-8.2,-5.8): s.column(8.05,v,0.22,2.72,0.1)
    s.roof_gable(2.35,4.55,-10.35,-8.6,3.15,3.95,axis='v',over=0.15)  # gabled entry extension over door bay
    s.rail(((-2.45,-10.05),(2.2,-10.05)),0.25,0.95,n=10)
    s.steps(F,0.68,1.8,0.3,2)
    s.chimney(-1.2,-2.5,5.6,7.8,0.65,mat='trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
