#!/usr/bin/env python3
"""Carpenter, Frank Pierce, House (94000168), 1800 Elm St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1891 Queen Anne 2.5-story modified square plan, SE 3-story sandstone turret conical slate roof copper finial, SW angular gabled bay, broad rear hipped extension, 1st story sandstone, 2nd stucco/half-timber, steep half-hip slate roof dormers east+south, boxed modillion cornice, 3 brick chimneys, east hip-roof porch sandstone parapet grouped Doric columns, north porte-cochere, carriage house behind is second contributing building not in footprint.
MATCH: assumptive: nearest <=25m (12.9m, score 27.1), office class, turret-arc outline matches SE turret, others >250m; identity_held. GERS 78283fc3-5ad5-4c8a-84e0-6fe36e67d177 v2 score 27.1 dist 12.9m area 287.7m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 7deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="94000168"; NAME="Carpenter, Frank Pierce, House"; GERS="78283fc3-5ad5-4c8a-84e0-6fe36e67d177"
ANG=7; EAVE=7.8; TOTAL=12.6
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.52, 0.4, 0.32, 1]; TEXTURE="ashlar"
ANCHOR=(-71.465561671,43.004794304)
FOOTPRINTS=[
 {'gersId': '78283fc3-5ad5-4c8a-84e0-6fe36e67d177', 'version': 2, 'outline': [[-71.4657362, 43.0047681], [-71.4656913, 43.0047722], [-71.4656864, 43.0047431], [-71.4655532, 43.0047553], [-71.4655461, 43.0047494], [-71.4655367, 43.0047456], [-71.4655262, 43.0047443], [-71.4655157, 43.0047456], [-71.4655064, 43.0047495], [-71.4654993, 43.0047554], [-71.4654954, 43.0047627], [-71.4654951, 43.0047705], [-71.4654983, 43.0047779], [-71.4655048, 43.0047842], [-71.4655129, 43.0047882], [-71.4655175, 43.0047892], [-71.4655194, 43.0048006], [-71.4654872, 43.0048035], [-71.4654965, 43.0048589], [-71.4655294, 43.0048559], [-71.4655371, 43.0049021], [-71.4656686, 43.0048902], [-71.4656667, 43.0048794], [-71.4657537, 43.0048715], [-71.4657362, 43.0047681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000000de4349fcedd51c033c8b83d9c80454008e2e1e2cddd51c009771d609c804540498c54cecddd51c0dab0016c9b8045401523a69fcbdd51c0c8fd58d29b804540f191de81cbdd51c07bd6daa09b8045409e65715acbdd51c06366fa809b804540981b672ecbdd51c0d4ab12769b80454092d15c02cbdd51c06366fa809b80454009055bdbcadd51c01096b1a19b804540e67393bdcadd51c05dbd2fd39b8045400fdc37adcadd51c0ce5e6c109c804540b0bcf5abcadd51c027beda519c804540fdb561b9cadd51c02d1fee8f9c8045406308a5d4cadd51c0ce44c7c49c8045406e579ef6cadd51c00f3455e69c804540ce8de909cbdd51c0dfafb8ee9c804540d4a9e111cbdd51c027005a4e9d804540392dd38acadd51c003b4ad669d804540c2f9d4b1cadd51c01a4c68379f804540e514d33bcbdd51c0a9d83d1e9f804540c8e41e5ccbdd51c04397cba1a08045408bf1ab83cddd51c01389f83da080454085d5b37bcddd51c049b65fe39f8045406c5f9be8cedd51c05b971aa19f8045400de4349fcedd51c033c8b83d9c804540",-71.465561671,43.004794304)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,3.5,-4.4,11.4,0,7.8)  # main block
    s.roof_hip(-7.5,3.5,-4.4,11.4,7.8,11.0,3.4,over=0.4)
    s.walls(-14.5,-7.5,-1,10.4,0,7.2)  # broad rear extension
    s.roof_hip(-14.5,-7.5,-1,10.4,7.2,10.2,3.0,over=0.35)
    s.cyl(3.0,-3.2,2.45,0,9.0,mat='accent',seg=14)  # SE turret
    s.cone(3.0,-3.2,2.75,9.0,12.6,seg=14)
    s.cone(3.0,-3.2,0.16,12.6,13.5,mat='accent',seg=8)  # stage 5: copper finial
    s.cyl(3.0,-3.2,0.07,13.4,13.85,mat='accent',seg=6)
    # stage 5: SW angular gabled bay projecting from the south front
    s.prism([(-7.3,-4.4),(-6.7,-6.05),(-4.5,-6.35),(-3.7,-4.4)],0,7.0,mat='wall')
    s.roof_gable(-7.0,-4.0,-6.35,-4.2,7.0,8.7,axis='v',over=0.18)
    s.walls(3.5,6.1,0.5,6.2,0,3.6,sides='E')  # east porch outer edge massing

    Ef=((3.5,11.4),(3.5,-4.4)); Sf=((3.5,-4.4),(-14.5,-4.4)); Nf=((-14.5,10.4),(3.5,11.4)); Wf=((-14.5,-1),(-14.5,10.4))
    s.win(Ef,0.42,1.25,0.1,3.1,'door')
    for t in (0.18,0.62,0.82):
        s.win(Ef,t,1.15,1.0,3.3); s.win(Ef,t,1.15,4.3,6.9)
    # stage 5: south windows on the actual wall planes (main v=-4.4 east of
    # the angular bay; rear extension south wall at v=-1), not one long row
    for u in (-2.2,0.4):
        t=(3.5-u)/18.0; s.win(Sf,t,1.05,1.0,3.3); s.win(Sf,t,1.05,4.3,6.9)
    RSf=((-7.5,-1.0),(-14.5,-1.0))
    for t in (0.3,0.62):
        s.win(RSf,t,1.05,1.0,3.3); s.win(RSf,t,1.05,4.3,6.9)
    for seg in (((-6.7,-6.05),(-4.5,-6.35)),((-7.3,-4.4),(-6.7,-6.05)),((-4.5,-6.35),(-3.7,-4.4))):
        s.win(seg,0.5,0.85,1.0,3.3); s.win(seg,0.5,0.85,4.3,6.6)  # angular bay sash
    for t in (0.2,0.42,0.64,0.86):
        s.win(Nf,t,1.05,1.0,3.3); s.win(Nf,t,1.05,4.3,6.9)
    for t in (0.3,0.55,0.8):
        s.win(Wf,t,1.0,1.0,3.3); s.win(Wf,t,1.0,4.3,6.9)
    for a in (-0.9,-0.45,0,0.45,0.9):
        import math as _m
        u=3.0+2.5*_m.cos(a); v=-3.2+2.5*_m.sin(a)
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,7.15,8.55,mat='trim')  # turret diamond-pane band
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,4.2,6.6,mat='accent')

    s.band(-7.5,3.5,-4.4,11.4,0,3.6,mat='accent',off=0.05)  # sandstone first story
    s.band(-14.5,-7.5,-1,10.4,0,3.6,mat='accent',off=0.05)
    # stage 5: stucco + half-timber second story (light stucco band under the
    # sash plane, dark timber uprights/rail on south + east fronts)
    s.band(-7.5,3.5,-4.4,11.4,3.6,7.35,mat='trim',off=0.03)
    s.band(-14.5,-7.5,-1,10.4,3.6,7.2,mat='trim',off=0.03)
    for u in (-7.2,-5.6,-3.4,-1.2,1.2,3.2):
        s.box(u-0.08,u+0.08,-4.52,-4.4,3.6,7.35,mat='roof')
    s.box(-7.5,3.5,-4.52,-4.4,5.35,5.55,mat='roof')
    for v in (-3.5,-0.5,2.5,5.5,8.5,11.1):
        s.box(3.5,3.62,v-0.08,v+0.08,3.6,7.35,mat='roof')
    s.box(3.5,3.62,-4.4,11.4,5.35,5.55,mat='roof')
    s.band(-7.5,3.5,-4.4,11.4,7.35,7.8,mat='trim',off=0.12)
    s.box(3.5,6.3,0.3,6.4,3.6,3.85,mat='trim')
    s.roof_hip(3.5,6.3,0.3,6.4,3.85,5.0,1.1,over=0.2)
    for v in (0.8,3.3,5.9):  # grouped Doric columns (triples, stage 5)
        for dv in (-0.32,0,0.32): s.column(6.0,v+dv,0.7,3.6,0.11)
    s.box(5.85,6.25,0.3,6.4,0,0.7,mat='accent')  # porch parapet
    s.dormer(2.6,2.0,'E',8.2,w=1.25,h=1.6,depth=1.7)
    s.dormer(2.6,7.5,'E',8.2,w=1.25,h=1.6,depth=1.7)
    s.dormer(-3.5,-3.5,'S',8.2,w=1.25,h=1.6,depth=1.7)
    s.chimney(-5.5,-2.5,8.6,11.6,w=0.9,mat='accent')
    s.chimney(-1.0,-2.5,8.6,11.6,w=0.9,mat='accent')
    s.chimney(-11,4.7,9.2,12.0,w=1.05,mat='accent')
    s.box(-3.5,1.5,11.4,13.6,3.7,3.95,mat='trim')  # north porte-cochere roof
    s.column(-3.2,13.3,0,3.7,0.14); s.column(1.2,13.3,0,3.7,0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8/total 12.6m turret cone: 2.5-story + 3-story turret photo proportion; Overture height 7.5m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
