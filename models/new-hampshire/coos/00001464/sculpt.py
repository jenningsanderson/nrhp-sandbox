#!/usr/bin/env python3
"""Weeks, William Dennis, Memorial Library (00001464), 128 Main St., Lancaster.
Evidence: 1906 Beaux Arts, single story on raised basement, rectangular 60x40ft original with projecting central entry pavilion, 3 bays x 2 deep, buff brick stone trim, hip asphalt roof, interior brick chimneys at rear side slopes, stone quoins, pedimented pavilion parapet with acroteria, large mullioned windows flanking entry, bow window each side elevation, 1998 rear/west addition brick hip-with-deck slightly lower, connector and 40ft-square component. Photos 1-2 viewed (front, side/addition).
MATCH: confident: score 37.4 margin over 17.1, dist 2.6m, 617.2m2 merged original+addition footprint consistent with nomination dimensions. GERS e108e5b6-1918-4ee4-bd8f-2dba44fc26f0 v2 score 37.4 dist 2.6m area 617.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="00001464"; NAME='Weeks, William Dennis, Memorial Library'; GERS="e108e5b6-1918-4ee4-bd8f-2dba44fc26f0"
ANG=5; EAVE=6.2; TOTAL=8.8
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-71.5707315,44.4910295)
FOOTPRINTS=[{'gersId': 'e108e5b6-1918-4ee4-bd8f-2dba44fc26f0', 'version': 2, 'outline': [[-71.5706573, 44.4909781], [-71.5706255, 44.4909859], [-71.5706091, 44.490952], [-71.5704847, 44.4909826], [-71.570506, 44.4910266], [-71.5704777, 44.4910335], [-71.5705034, 44.4910865], [-71.5705316, 44.4910796], [-71.5705533, 44.4911246], [-71.5706778, 44.491094], [-71.5706639, 44.4910653], [-71.5706957, 44.4910575], [-71.5706866, 44.4910387], [-71.5707203, 44.4910624], [-71.5707398, 44.4910726], [-71.5707686, 44.491075], [-71.570787, 44.4911132], [-71.5709346, 44.4910769], [-71.5709287, 44.4910645], [-71.5709965, 44.4910478], [-71.570987, 44.4910282], [-71.5710422, 44.4910146], [-71.5709977, 44.4909224], [-71.5709062, 44.4909449], [-71.5708952, 44.4909222], [-71.570716, 44.4909663], [-71.5706584, 44.4909804], [-71.5706573, 44.4909781]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001c000000502e32a685e451c0af46d15ed83e4640e030d12085e451c008a63fa0d83e464033d307dc84e451c0f1f3df83d73e4640935742d282e451c0d9f39084d83e4640fe0a992b83e451c0a83baaf5d93e46403a26e6b482e451c0c6de8b2fda3e46407050b12083e451c0e98024ecdb3e464069d5f89683e451c0cbdd42b2db3e4640fe07fdf183e451c06ba1bf2bdd3e464068e32dfc85e451c083a10e2bdc3e464080e0e0c185e451c0a8d94d3adb3e4640f1dd414786e451c04e7adff8da3e4640fdd0162186e451c001c92a5bda3e464074ea6fae86e451c0cb25fa21db3e4640a3e1390087e451c0197b8a77db3e46405ba5057987e451c00d71ac8bdb3e4640d87e32c687e451c024511eccdc3e4640e9c946318ae451c019a99c9bdb3e464042b687188ae451c001dd9733db3e46405a68e7348be451c0e9e280a7da3e46403cdc0e0d8be451c0f6341603da3e4640b26895f48be451c0e46d0091d93e4640d7e5ef398be451c0da6f928bd63e46405a8528ba89e451c0aad15048d73e4640605c058c89e451c0b0f0e489d63e464074d3669c86e451c014f8d4fbd73e4640034ccfaa85e451c00e7d1c72d83e4640502e32a685e451c0af46d15ed83e4640",-71.5707315,44.4910295)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: bow windows on side elevations, true triangular
    # pediment (not pyramid), stone quoins + acroteria, hip-with-deck
    # addition roofs, fewer/larger addition windows.
    def P3(p,h):
        x,y=s.T(*p); return [x,h,-y]
    s.walls(5,19,-7,7,0,6.2); s.roof_hip(5,19,-7,7,6.2,8.8,5)
    s.walls(9,15,-8.6,-7,0,7.0)  # central entry pavilion
    s.walls(-14,5,-9,6,0,5.6); s.roof_hip(-14,5,-9,6,5.6,7.6,6)  # 1998 addition/connector
    s.box(-10,1,-5.5,2.5,7.35,7.6,mat='roof')  # flat deck in addition hip
    s.walls(-22,-14,-9,3,0,5.6); s.roof_hip(-22,-14,-9,3,5.6,7.4,4)
    s.box(-20.5,-15.5,-6.5,-0.5,7.15,7.4,mat='roof')  # deck, 40ft-square component
    F=((5,-7),(19,-7))
    s.win(F,0.5,1.6,1.2,4.6,'door')
    for t in (0.18,0.82): s.win(F,t,2.2,2.0,5.2)
    # side elevations: two-deep bays, bow window one bay each side.
    # East bow fully exposed; west bow partly absorbed by the 1998
    # connector, modelled at the exposed north end of the west wall.
    for t in (0.22,0.78): s.win(((5,7),(19,7)),t,1.1,2.0,5.0)  # rear, 2 bays
    s.win(((19,-7),(19,7)),0.18,1.1,2.0,5.0)  # east flat bay
    s.cyl(19,2.6,2.4,1.0,5.6,seg=8)  # east bow window
    s.cyl(19,2.6,2.65,5.6,5.95,mat='trim',seg=8)  # bow cornice cap
    s.cyl(19,2.6,2.55,0.55,1.0,mat='trim',seg=8)  # bow base
    s.win(((21.4,1.4),(21.4,3.8)),0.5,1.3,2.0,5.0)  # bow east sash
    s.win(((20.9,4.6),(19.6,5.6)),0.5,0.95,2.0,5.0)  # bow NE sash
    s.win(((19.6,-0.4),(20.9,0.6)),0.5,0.95,2.0,5.0)  # bow SE sash
    s.cyl(5,4.6,2.2,1.0,5.6,seg=8)  # west bow (partly in connector)
    s.cyl(5,4.6,2.45,5.6,5.95,mat='trim',seg=8)
    s.win(((3.6,6.5),(5.2,7.2)),0.5,0.95,2.0,5.0)  # west bow NW sash
    s.win(((5,-7),(5,7)),0.16,1.1,2.0,5.0)  # west flat bay (in connector)
    for t in (0.25,0.55,0.85):  # addition: fewer, larger mullioned windows
        s.win(((-22,-9),(5,-9)),t,1.9,1.8,4.6)
    for u in (7,12,17): s.win(((u-1,-7),(u+1,-7)),0.5,1.4,0.3,1.1)  # basement lights
    s.band(5,19,-7,7,0,1.2,mat='trim',off=0.08); s.band(5,19,-7,7,5.7,6.2,mat='trim',off=0.1)
    # stone quoins: alternating long/short trim blocks at original corners
    for cu,cv in ((5,-7),(19,-7),(19,7),(5,7)):
        for i in range(6):
            z=1.3+i*0.78; w=0.85 if i%2==0 else 0.55
            s.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,z,z+0.62,mat='trim')
    s.box(8.6,15.4,-8.9,-6.8,7.0,7.5,mat='trim')  # pavilion parapet/entablature
    # true pediment: triangular tympanum front+back, sloping raking caps
    for vv in (-8.9,-6.9):
        s.B.g.triangle('trim',P3((8.6,vv),7.5),P3((15.4,vv),7.5),P3((12,vv),8.75))
    s.B.roof_quad('trim',(s.T(8.6,-8.9),7.5),(s.T(12,-8.9),8.75),(s.T(12,-6.9),8.75),(s.T(8.6,-6.9),7.5))
    s.B.roof_quad('trim',(s.T(12,-8.9),8.75),(s.T(15.4,-8.9),7.5),(s.T(15.4,-6.9),7.5),(s.T(12,-6.9),8.75))
    # acroteria at pediment corners and apex
    for u,z in ((8.8,7.5),(15.2,7.5),(12,8.75)):
        s.box(u-0.22,u+0.22,-9.05,-8.6,z,z+0.42,mat='trim')
        s.cone(u,-8.82,0.3,z+0.42,z+0.85,mat='trim',seg=8)
    for u in (8.8,15.2): s.column(u,-8.7,1.2,6.6,0.22)
    s.chimney(7,5,7.0,9.4,0.9); s.chimney(17,5,7.0,9.4,0.9)
    s.steps(((9,-8.6),(15,-8.6)),0.5,w=3.0,top=1.2,n=5)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
