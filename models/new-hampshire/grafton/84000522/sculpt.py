#!/usr/bin/env python3
"""St. Mark's Episcopal Church (84000522), 6--8 Highland St., Ashland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1859 Gothic Revival half-timber brick-infill church, granite foundation, nave west gable to street, narrower lower chancel east with semicircular apse half-conical roof, south entry porch and tall SE tower/belfry spire, north vestry/organ shed additions, cinquefoil stained windows, flaring eaves brackets, crosses. Parish house downhill south not in chosen footprint. Photo 1 viewed.
MATCH: REJECTED top 96803702 unnamed 218m2 at duplicated Town Hall point and 419972c3 Town Hall. Reassigned 8f2c548a v2 score23.1 dist49.6m area150.8 name Saint Marks Episcopal Church - name/identity convergence, point error explained. Identity: confident by name: Saint Marks Episcopal Church; NRHP point duplicates Town Hall point. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 25.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="84000522"; NAME="St. Mark's Episcopal Church"; GERS="8f2c548a-a55d-416a-8279-b1bca4bef74f"
ANG=25.0; EAVE=5.2; TOTAL=15.2
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.24, 0.2, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-71.6317666, 43.69645023333334)
FOOTPRINTS=[
 {'gersId': '8f2c548a-a55d-416a-8279-b1bca4bef74f', 'version': 2, 'outline': [[-71.6319086, 43.6964545], [-71.6318548, 43.6963787], [-71.6317109, 43.6964321], [-71.6317225, 43.6964484], [-71.6316803, 43.6964641], [-71.6317225, 43.6965236], [-71.6319086, 43.6964545]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000eac3c43071e851c07653ca6b25d9454085741d4f70e851c0c410efef22d94540b6018ef36de851c03bb1e2af24d945406e6935246ee851c0ffac9e3825d94540c28135736de851c0462b52bc25d945406e6935246ee851c0337271af27d94540eac3c43071e851c07653ca6b25d94540",-71.6317666,43.69645023333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11,4,-4,4,0,5.2); s.roof_gable(-11,4,-4,4,5.2,9.4,axis='u',over=.55)
    s.walls(4,8,-2.6,2.6,0,4.4); s.roof_gable(4,8,-2.6,2.6,4.4,7.6,axis='u',over=.45); s.cyl(8,0,2.6,0,4.4,mat='wall',seg=12); s.cone(8,0,3.0,4.4,7.4,seg=12)
    s.walls(2,5,-7,-4,0,9.2); s.pyramid(3.5,-5.5,1.9,1.9,9.2,10.0); s.cone(3.5,-5.5,1.65,9.8,15.2,seg=8)
    s.walls(-6.5,-3.5,-6.8,-4,0,3.4); s.roof_gable(-6.5,-3.5,-6.8,-4,3.4,5.4,axis='v',over=.35)
    s.walls(-1,3.5,4,6,0,3.2); s.roof_shed_v(-1,3.5,4,6,4.1,3.2)
    s.chimney(-.5,4.3,3.5,8.2,.8,mat='wall')

    F=((-11,-4),(-11,4))
    for v in (-2.1,2.1): s.win(F,(v+4)/8,1.0,1.8,4.9,'gothic')
    s.win(F,.5,1.7,5.9,7.7,'disc')
    for sd in (-4,4):
     seg=((-11,sd),(4,sd))
     for t in (.14,.32,.5,.68,.86): s.win(seg,t,1.25,1.7,4.5,'gothic')
    s.win(((-6.5,-6.8),(-3.5,-6.8)),.5,1.5,.3,3.1,'door')
    for t in (.3,.7): s.win(((4,-2.6),(8,-2.6)),t,.95,1.6,4.0,'gothic'); s.win(((4,2.6),(8,2.6)),t,.95,1.6,4.0,'gothic')
    s.win(((2,-7),(5,-7)),.5,1.25,7.2,9.0,'gothic'); s.win(((5,-7),(5,-4)),.5,1.25,7.2,9.0,'gothic')

    s.band(-11,4,-4,4,0,.95,mat='accent',off=.08)
    for u in (-10.8,-7.8,-4.8,-1.8,1.2,3.8):
     for v in (-4.08,4.08): s.box(u-.16,u+.16,v-.07,v+.07,.9,5.2,mat='accent')
    for v in (-3.8,-1.2,1.2,3.8): s.box(-11.12,-10.95,v-.16,v+.16,.9,7.8,mat='accent')
    s.brackets(((-11,-4.55),(4,-4.55)),5.15,n=12); s.brackets(((-11,4.55),(4,4.55)),5.15,n=12)
    for u,v,h in ((-11,0,9.9),(-5,-6.8,5.8),(3.5,-5.5,15.5),(8,0,7.7)): s.box(u-.07,u+.07,v-.07,v+.07,h-.55,h,mat='accent'); s.box(u-.32,u+.32,v-.32,v+.32,h-.38,h-.24,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 15.2m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
