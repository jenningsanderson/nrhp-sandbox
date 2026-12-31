#!/usr/bin/env python3
"""US Post Office and Courthouse--Littleton Main (86002251), 165 Main St., Littleton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). 1933 three-story variegated brick (English bond) post office/courthouse, white marble base/portico/columns/window trim/quoins/string course/frieze/cornice/cupola; broad granite steps to slate terrace, recessed arched entrance fanlight flanked by arched casements, two-story Ionic portico four columns with large double-hung windows panelled below, marble feature panels, smaller third-floor windows, pediment elliptical window, roof balustrade, marble cupola; two-story wing behind main block with arched first-floor windows. Photo front elevation viewed.
MATCH: Assumptive identity_held REASSIGNED: top 8976a003 score34 6.0m 117.8m2 irregular north fragment rejected as rear two-story wing; chosen d3c6d7b7 16.8m score23.2, 182.3m2, 18.6m front x 9.8m deep rectangle on Main St (south) side fits 3-story main block frontage in photo. Wing in adjacent footprint not modelled; identity held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -27.0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002251"; NAME="US Post Office and Courthouse--Littleton Main"; GERS="d3c6d7b7-34fc-4604-b39c-e8c260de61df"
ANG=-27.0; EAVE=11.0; TOTAL=15.6
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.16, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-71.78065315,44.307126925)
FOOTPRINTS=[
 {'gersId': 'd3c6d7b7-34fc-4604-b39c-e8c260de61df', 'version': 2, 'outline': [[-71.780785, 44.3071263], [-71.7805776, 44.3070496], [-71.7805213, 44.3071275], [-71.7807287, 44.3072043], [-71.780785, 44.3071263]]},
]
W=18.6; D=9.8
F=((-9.3,-4.9),(9.3,-4.9)); Bk=((9.3,4.9),(-9.3,4.9)); Lf=((-9.3,4.9),(-9.3,-4.9)); Rt=((9.3,-4.9),(9.3,4.9))
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000450da661f8f151c0e91e23ea4f2746405fffbffbf4f151c0fc1fbb664d27464036559c0ff4f151c0e31934f44f2746401c638275f7f151c065d8727852274640450da661f8f151c0e91e23ea4f274640",-71.78065315,44.307126925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.3,9.3,-4.9,4.9,0,EAVE)
    s.walls(-7.5,7.5,4.9,12.7,0,7.4)  # two-story rear wing (was excluded; 15x7.8=117m2 = adjacent fragment area)
    s.box(-7.8,7.8,4.7,13.0,7.4,7.85,mat='trim'); s.box(-7.3,7.3,5.1,12.5,7.85,8.15,mat='roof')
    s.band(-7.5,7.5,4.9,12.7,0,0.9,mat='trim',off=0.09); s.band(-7.5,7.5,4.9,12.7,3.9,4.25,mat='trim',off=0.09)
    s.box(-9.6,9.6,-5.2,5.2,EAVE,EAVE+0.55,mat='trim')
    s.box(-8.9,8.9,-4.5,4.5,EAVE+0.55,EAVE+0.85,mat='roof')
    s.walls(-3.6,3.6,-6.5,-4.9,0,3.6,mat='trim')
    s.box(-3.9,3.9,-6.8,-4.7,9.9,10.35,mat='trim')
    s.roof_gable(-3.9,3.9,-6.8,-4.7,10.35,11.9,axis='v',over=0.15,gable='trim')
    s.win(((-3.6,-6.5),(3.6,-6.5)),0.5,1.7,0.3,3.3,'arch')
    for t in (0.16,0.84): s.win(((-3.6,-6.5),(3.6,-6.5)),t,1.15,0.7,3.2,'arch')
    for u in (-7.4,-5.4,5.4,7.4):
        s.win(F,(u+9.3)/18.6,1.15,0.8,3.3,'arch')
        s.win(F,(u+9.3)/18.6,1.1,4.6,7.6)
        s.win(F,(u+9.3)/18.6,1.0,8.6,10.3)
    for u in (-2.4,-0.8,0.8,2.4):
        s.win(F,(u+9.3)/18.6,1.05,4.6,7.8)
        s.win(F,(u+9.3)/18.6,0.9,8.7,10.3)
    for seg in (Lf,Rt):
        for t in (0.28,0.55,0.82):
            s.win(seg,t,1.05,0.8,3.2,'arch'); s.win(seg,t,1.05,4.6,7.5); s.win(seg,t,0.95,8.6,10.2)
    for u in (-6,-3,0,3,6): s.win(Bk,(9.3-u)/18.6,1.05,1.0,3.4,'arch')
    for u in (-5.6,-2.8,0,2.8,5.6):
        s.win(((-7.5,12.7),(7.5,12.7)),(u+7.5)/15,1.1,0.85,3.35,'arch')  # wing arched first-floor windows, regular
        s.win(((-7.5,12.7),(7.5,12.7)),(u+7.5)/15,1.05,4.6,6.9)
    for seg in (((-7.5,12.7),(-7.5,4.9)),((7.5,4.9),(7.5,12.7))):
        for t in (0.3,0.62):
            s.win(seg,t,1.05,0.85,3.35,'arch'); s.win(seg,t,1.0,4.6,6.9)
    s.band(-9.3,9.3,-4.9,4.9,0,0.9,mat='trim',off=0.09)
    s.band(-9.3,9.3,-4.9,4.9,3.9,4.25,mat='trim',off=0.09)
    s.band(-9.3,9.3,-4.9,4.9,8.15,8.45,mat='trim',off=0.09)
    for u in (-3.15,-1.05,1.05,3.15): s.column(u,-6.35,3.6,9.9,0.34)
    s.box(-3.9,3.9,-6.8,-4.7,3.45,3.75,mat='trim')
    # Stage 6: roof balustrade carried round sides/back (was front only)
    s.rail(((-8.9,-4.55),(8.9,-4.55)),EAVE+0.85,EAVE+1.55,n=24); s.rail(((8.9,4.55),(-8.9,4.55)),EAVE+0.85,EAVE+1.55,n=24)
    s.rail(((-8.9,4.55),(-8.9,-4.55)),EAVE+0.85,EAVE+1.55,n=12); s.rail(((8.9,-4.55),(8.9,4.55)),EAVE+0.85,EAVE+1.55,n=12)
    # Stage 6: marble feature panels panelled below portico + side windows, regular
    for u in (-2.4,-0.8,0.8,2.4): s.box(u-.5,u+.5,-5.06,-4.9,3.8,4.55,mat='trim')
    for u in (-7.4,-5.4,5.4,7.4): s.box(u-.5,u+.5,-5.06,-4.9,3.8,4.55,mat='trim'); s.box(u-.62,u+.62,-5.06,-4.9,7.62,7.85,mat='trim')  # marble sills
    # Stage 6: dentil frieze under main cornice, front + sides, even rhythm
    for i in range(19): u=-8.1+i*0.9; s.box(u-.18,u+.18,-5.14,-4.92,10.5,10.92,mat='trim')
    for i in range(10): v=-4.05+i*0.9; s.box(-9.44,-9.22,v-.18,v+.18,10.5,10.92,mat='trim'); s.box(9.22,9.44,v-.18,v+.18,10.5,10.92,mat='trim')
    s.win(((-3.6,-6.82),(3.6,-6.82)),0.5,1.5,10.55,11.35,'disc')  # pediment elliptical window
    s.box(-2.05,2.05,-2.05,2.05,EAVE+0.8,EAVE+1.35,mat='trim')  # enlarged marble cupola (was tiny cone)
    s.cyl(0,0,1.72,EAVE+1.35,14.35,mat='trim',seg=10)
    for k in range(8):
        a=math.radians(45*k); s.column(1.88*math.cos(a),1.88*math.sin(a),EAVE+1.35,14.35,0.13)
    for seg in (((-1.8,1.78),(1.8,1.78)),((1.8,-1.78),(-1.8,-1.78)),((1.78,-1.8),(1.78,1.8)),((-1.78,1.8),(-1.78,-1.8))):
        s.win(seg,.5,1.05,12.75,14.05,'arch')
    s.cyl(0,0,2.0,14.35,14.65,mat='trim',seg=10); s.cone(0,0,2.15,14.65,TOTAL,mat='trim',seg=10)
    s.cyl(0,0,.09,TOTAL,TOTAL+.45,mat='accent',seg=8)
    for sg in (-1,1):  # marble quoins, front + rear corners (stage6: rear added)
        for i in range(6):
            s.box(sg*9.3-.45,sg*9.3+.1,-5.12,-4.78,1.0+i*1.55,1.75+i*1.55,mat='trim')
            s.box(sg*9.3-.45,sg*9.3+.1,4.78,5.12,1.0+i*1.55,1.75+i*1.55,mat='trim')
    s.steps(((-3.6,-6.5),(3.6,-6.5)),0.5,w=4.6,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m three stories / total 15.6m incl marble cupola, photo proportion; Overture height 4.3m rejected as fragment height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
