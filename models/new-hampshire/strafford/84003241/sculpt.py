#!/usr/bin/env python3
"""St. Thomas Episcopal Church (84003241), 5 Hale St. Dover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Stone church, rectangular body, elaborated NW tower: nave gable slate roof, lower lean-to aisle roofs no clerestory; fieldstone walls granite trim/buttresses; tower walls 51ft, circular turret 70ft conical slated cap wrought-iron cross, battlemented tower top, belfry 4 pointed arches wood tracery/louvers, stepped angle/diagonal buttresses; north vestry projection dormered windows+chimney, south organ chamber half-timbered upper gable; side paired sash mullioned rectangular, end walls 3 lancets, chancel lancets; west cloister shed roof bank of windows. Interior 45x67ft +20x26 chancel.
MATCH: REJECTED top 29b5b455 William Hale House 200m2 (named house) and nearer fragments 9b370844/5e309eb6/c3c8e2c9. Chosen 9d87a691 named Saint Thomas Episcopal Church 968m2 dist45m (25-50m with name convergence), merged church+parish complex; identity confident by name, footprint merged identity_held. Church modelled at west end, parish block east as context mass.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 19.7deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84003241'; NAME='St. Thomas Episcopal Church'; GERS='9d87a691-339d-48b2-bece-dbcb2873d570'
ANG=19.7; EAVE=7.0; TOTAL=22.0
WALL=[0.48, 0.44, 0.4, 1]; ROOF=[0.32, 0.34, 0.37, 1]; ACCENT=[0.68, 0.66, 0.6, 1]; TEXTURE='stone'
ANCHOR=(-70.874995825, 43.193140166666666)
FOOTPRINTS=[
 {'gersId': '9d87a691-339d-48b2-bece-dbcb2873d570', 'version': 1, 'outline': [[-70.8747949, 43.193035], [-70.8745435, 43.1931011], [-70.8746156, 43.1932467], [-70.874778, 43.193204], [-70.8747672, 43.1931821], [-70.8748433, 43.1931621], [-70.8748825, 43.1932412], [-70.8749082, 43.1932344], [-70.8749342, 43.1932869], [-70.8750384, 43.1932594], [-70.8750244, 43.1932311], [-70.8752341, 43.193176], [-70.8752449, 43.1931977], [-70.8753289, 43.1931756], [-70.8752954, 43.1931078], [-70.8752461, 43.1931208], [-70.8752076, 43.1930432], [-70.8751741, 43.193052], [-70.8751586, 43.1930206], [-70.8751256, 43.1930293], [-70.8751375, 43.1930533], [-70.8749235, 43.1931096], [-70.8748872, 43.1930364], [-70.8748061, 43.1930577], [-70.8747949, 43.193035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000019000000498dbfa3fcb751c0dffdf15eb59845407bdb4c85f8b751c02ba96e89b798454092a4b5b3f9b751c0ac47d04ebc984540a950dd5cfcb751c06bba9ee8ba98454043e7902ffcb751c018d6e830ba984540fba7c06efdb751c0d1292389b9984540ef552b13feb751c0b21ead20bc9845402480f67efeb751c0293ba2e7bb984540b9c903ecfeb751c0631f09a0bd984540a0af0fa100b851c0825259b9bc984540ee4c576600b851c0f988f3cbbb98454004f6e2d503b851c0a12fbdfdb9984540695f2f0304b851c0ca94c5b3ba98454098af816305b851c04d3162fab9984540b655ffd604b851c01fcda2c1b7984540e6dc370804b851c0b416b02eb89845407bcdbc6603b851c08b5bbba3b598454099733ada02b851c0b5368dedb59845400b74379902b851c0263a26e6b49845401df9cd0e02b851c0bb55212fb59845403480b74002b851c044f174f8b59845401ec022bffeb751c09645bcd0b798454019ece126feb751c00278b06ab5984540d875b9d2fcb751c0d8de5d1db6984540498dbfa3fcb751c0dffdf15eb5984540',-70.874995825,43.193140166666666)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD, merged footprint): invented parish/context
    # block east REMOVED -- only the documented church is modelled, at
    # the west end of the merged church+parish footprint. Aisle windows
    # changed from Gothic to documented paired mullioned rectangular
    # sash; cloister bank rectangular; lancets kept on end/chancel walls.
    s=UVSculptor(PTS,T,_th)
    s.walls(-22,0,-7,7,0,7.0); s.roof_gable(-22,0,-4.2,4.2,8.6,11.4,axis='u',over=0.35)
    s.roof_shed_v(-22,0,-7,-4.2,6.2,8.6,over=0.25); s.roof_shed_v(-22,0,4.2,7,8.6,6.2,over=0.25)
    s.walls(-22,-15.6,3.4,9.6,0,15.5); s.cyl(-22,9.6,1.7,0,19.6,mat='wall',seg=14); s.cone(-22,9.6,1.95,19.6,21.3,mat='roof',seg=14)
    s.walls(-5,-0.5,7,9.6,0,5.6); s.roof_gable(-5,-0.5,7,9.6,5.6,7.4,axis='v',over=0.25)   # north vestry
    s.walls(-5,-0.5,-9.6,-7,0,6.4); s.roof_gable(-5,-0.5,-9.6,-7,6.4,8.8,axis='v',over=0.25)  # south organ chamber
    # paired mullioned rectangular sash on both aisles (5 regular bays)
    for t in (0.14,0.32,0.5,0.68,0.86):
        for dt in (-0.02,0.02):
            s.win(((-22,-7),(0,-7)),t+dt,0.55,1.7,5.2)
            s.win(((0,7),(-22,7)),t+dt,0.55,1.7,5.2)
    for t in (0.3,0.5,0.7):  # end walls: 3 lancets each
        s.win(((-22,7),(-22,-7)),t,1.05,2.2,6.4,'gothic'); s.win(((0,-7),(0,7)),t,1.05,2.2,6.4,'gothic')
    s.win(((-22,9.6),(-15.6,9.6)),0.5,1.3,11.8,14.6,'gothic'); s.win(((-15.6,9.6),(-15.6,3.4)),0.5,1.3,11.8,14.6,'gothic')
    s.win(((-22,9.6),(-15.6,9.6)),0.5,0.55,5.5,8.2,'gothic')
    # vestry dormered windows + organ chamber half-timbered upper gable
    for uu in (-4.0,-1.5):
        s.box(uu-0.45,uu+0.45,9.35,9.85,4.6,6.1,mat='wall')
        s.win(((uu-0.45,9.85),(uu+0.45,9.85)),0.5,0.55,4.85,5.9)
        s.roof_gable(uu-0.45,uu+0.45,9.35,9.85,6.1,6.6,axis='v',over=0.1)
    for uu in (-4.6,-3.6,-2.75,-1.9,-0.9):
        s.box(uu-0.09,uu+0.09,-9.72,-9.58,4.4,6.4,mat='accent')
    s.box(-5.0,-0.5,-9.72,-9.58,4.4,4.58,mat='accent'); s.box(-5.0,-0.5,-9.72,-9.58,6.22,6.4,mat='accent')
    s.win(((-5,-9.6),(-0.5,-9.6)),0.5,0.9,1.8,4.2,'gothic')  # organ/chancel lancet
    for uu in (-16,-11,-6):  # stepped buttresses, both aisles
        s.box(uu-0.45,uu+0.45,-7.75,-6.9,0,5.4,mat='accent'); s.box(uu-0.45,uu+0.45,6.9,7.75,0,5.4,mat='accent')
    for uu in (-21.6,-16.0):
        for vv in (3.8,9.2): s.box(uu-0.5,uu+0.5,vv-0.5,vv+0.5,0,9.0,mat='accent')
    for i in range(6):  # battlemented tower top
        u=-21.7+i*1.15; s.box(u,u+0.62,9.25,9.75,15.5,16.25,mat='wall'); s.box(u,u+0.62,3.25,3.75,15.5,16.25,mat='wall')
    s.box(-22.06,-21.94,9.54,9.66,21.25,22.0,mat='accent'); s.box(-22.38,-21.62,9.55,9.65,21.6,21.77,mat='accent')  # turret cross
    s.chimney(-2.7,7.6,6.6,9.3,0.75,mat='accent')  # vestry chimney
    s.walls(-23.6,-22,-6,3.4,0,3.4); s.roof_shed_u(-23.6,-22,-6,3.4,3.1,4.3,over=0.15)  # west cloister
    for t in (0.2,0.45,0.7,0.9): s.win(((-23.6,3.4),(-23.6,-6)),t,1.15,1.15,3.0)  # cloister window bank (rectangular)
    s.band(-22,0,-7,7,0,0.6,mat='accent',off=0.05)  # granite foundation/trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/turret cap 21.3m, total 22.0m incl. cross; from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
